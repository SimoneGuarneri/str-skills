#!/usr/bin/env python3
"""Build assets/intake-template.md and assets/intake-template.xlsx from the FIELDS table below.

    python build_intake.py              # rewrite both assets
    python build_intake.py --self-test  # build to a temp dir and check the result

Edit the table here, never the assets by hand. The xlsx is minimal SpreadsheetML written
with the standard library (ADR-0002: no dependencies).
Admin fields the listing never needs (codice fiscale, IBAN, PEC, PMS PIN, cadastral data,
owner contacts, pricing) are deliberately absent.
"""
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

E, N = "essenziale", "utile"  # essential / nice-to-have

FIELDS = {
    "Struttura": [
        ("Nome struttura (o nome di lavoro)", "Property name (or working name)", E),
        ("Tipologia (appartamento, casa, B&B, residence...)", "Property type (flat, house, B&B, residence...)", E),
        ("CIN (Codice Identificativo Nazionale)", "CIN (Italian national ID code)", E),
        ("Indirizzo o zona (quartiere, città)", "Address or zone (neighbourhood, city)", E),
        ("Numero di unità prenotabili", "Number of bookable units", E),
        ("Punto di forza principale", "Single strongest feature", E),
        ("Difetti da dichiarare (scale, rumore, niente parcheggio...)", "Downsides to disclose (stairs, noise, no parking...)", E),
        ("Distanze a piedi/mezzi: stazione, centro, aeroporto, attrazioni", "Walking/transit times: station, centre, airport, sights", E),
        ("ZTL (zona a traffico limitato)?", "Limited-traffic zone (ZTL)?", N),
        ("Annuncio esistente (link o testo)", "Existing listing (link or text)", N),
        ("Lingue dell'annuncio", "Listing languages", N),
        ("Tono (semplice / caldo / come un annuncio di riferimento)", "Tone (plain / warm / match a reference listing)", N),
    ],
    "Camere": [
        ("Nome camera/appartamento", "Room/unit name", E),
        ("Posti letto", "Number of guests", E),
        ("A che piano è la camera/app.", "Floor of the room/unit", E),
        ("Numero e tipologia di letti", "Number and type of beds", E),
        ("Metri quadrati", "Size in m²", E),
        ("Vista", "View", N),
        ("Aria condizionata", "Air conditioning", E),
        ("Riscaldamento", "Heating", E),
        ("Wi-Fi (velocità se nota)", "Wi-Fi (speed if known)", E),
        ("Scrivania / postazione di lavoro", "Desk / workspace", E),
        ("Angolo cottura", "Kitchenette", E),
        ("Cucina", "Full kitchen", E),
        ("Piano cottura", "Hob / stove", N),
        ("Forno", "Oven", N),
        ("Microonde", "Microwave", N),
        ("Frigorifero", "Fridge", N),
        ("Lavastoviglie", "Dishwasher", N),
        ("Utensili da cucina", "Cookware and utensils", N),
        ("Macchina da caffè", "Coffee machine", N),
        ("Bollitore elettrico", "Electric kettle", N),
        ("Tostapane", "Toaster", N),
        ("Tavolo da pranzo", "Dining table", N),
        ("Calici da vino", "Wine glasses", N),
        ("Minibar", "Minibar", N),
        ("Balcone", "Balcony", E),
        ("Terrazza", "Terrace", E),
        ("Giardino privato", "Private garden", E),
        ("Patio", "Patio", N),
        ("Arredi esterni", "Outdoor furniture", N),
        ("Zona pranzo all'aperto", "Outdoor dining area", N),
        ("Barbecue", "Barbecue", N),
        ("Piscina privata a uso esclusivo", "Private pool", N),
        ("Vasca idromassaggio", "Hot tub", N),
        ("Sauna", "Sauna", N),
        ("Ingresso indipendente", "Private entrance", N),
        ("Zona soggiorno", "Living area", N),
        ("Divano", "Sofa", N),
        ("Divano letto", "Sofa bed", E),
        ("TV a schermo piatto", "Flat-screen TV", N),
        ("Smart TV / servizi streaming", "Smart TV / streaming services", N),
        ("Camino", "Fireplace", N),
        ("Ventilatore", "Fan", N),
        ("Insonorizzazione", "Soundproofing", N),
        ("Disponibilità camere comunicanti", "Connecting rooms available", N),
        ("Lavatrice", "Washing machine", N),
        ("Asciugatrice", "Tumble dryer", N),
        ("Stendibiancheria", "Clothes airer", N),
        ("Ferro e asse da stiro", "Iron and ironing board", N),
        ("Armadio o guardaroba", "Wardrobe", N),
        ("Cabina armadio", "Walk-in wardrobe", N),
        ("Stand appendiabiti", "Clothes rack", N),
        ("Pavimento: parquet/legno, marmo/piastrelle, moquette", "Floor: wood, marble/tile, carpet", N),
        ("Zanzariera", "Insect screens", N),
        ("Presa elettrica vicino al letto", "Socket by the bed", N),
        ("Cuscini (piuma, non piuma, ipoallergenici)", "Pillows (feather, non-feather, hypoallergenic)", N),
        ("Prodotti per pulizie", "Cleaning products", N),
        ("Doccia", "Shower", E),
        ("Vasca", "Bathtub", N),
        ("Bidet", "Bidet", N),
        ("Asciugacapelli", "Hairdryer", N),
        ("Prodotti da bagno in omaggio (shampoo, bagnoschiuma)", "Free toiletries (shampoo, body wash)", N),
        ("Accappatoio", "Bathrobe", N),
        ("Pantofole", "Slippers", N),
        ("Servizi igienici aggiuntivi", "Extra toilet", N),
        ("Servizi igienici in comune", "Shared toilet", E),
        ("Piano terra", "Ground floor", E),
        ("Accessibile tramite ascensore", "Reachable by lift", E),
        ("Piani superiori solo scale (quanti gradini?)", "Upper floors by stairs only (how many steps?)", E),
        ("Accessibile in sedia a rotelle", "Wheelchair accessible", E),
        ("Doccia a filo pavimento", "Step-free shower", N),
        ("Doccia per sedie a rotelle / sedia per doccia", "Roll-in shower / shower chair", N),
        ("WC rialzato / con maniglioni", "Raised toilet / grab rails", N),
        ("Lavabo basso", "Lowered sink", N),
        ("Campanello emergenza bagno", "Bathroom emergency cord", N),
        ("Accesso disabili uditivi", "Hearing-impaired access", N),
        ("Lettini e culle per bambini", "Cots for babies", N),
        ("Seggiolone", "High chair", N),
        ("Cancelletti bambini", "Baby safety gates", N),
        ("Copriprese sicurezza", "Socket covers", N),
        ("Giochi da tavolo/puzzle", "Board games / puzzles", N),
        ("Libri/DVD/musica bambini", "Children's books / DVDs / music", N),
        ("Letto pieghevole", "Folding bed", N),
        ("Allarme antifumo", "Smoke alarm", E),
        ("Rilevatore monossido di carbonio", "Carbon monoxide alarm", E),
        ("Estintori", "Fire extinguisher", N),
        ("Cassetta pronto soccorso", "First aid kit", N),
        ("Omaggi di benvenuto (acqua, vino, dolci, frutta)", "Welcome treats (water, wine, sweets, fruit)", N),
    ],
    "Generali": [
        ("Numero minimo di notti", "Minimum nights", E),
        ("Orari di check-in e check-out", "Check-in and check-out times", E),
        ("Procedura di check-in (di persona, self check-in, apertura da remoto)", "Check-in method (in person, self check-in, remote opening)", E),
        ("Procedura di check-out", "Check-out procedure", N),
        ("Termini di cancellazione gratuita", "Free cancellation terms", E),
        ("Animali ammessi? Costi extra?", "Pets allowed? Extra fee?", E),
        ("Costi di pulizia finali a soggiorno", "Cleaning fee per stay", E),
        ("Tassa di soggiorno (importo, notti massime, come si paga)", "Tourist tax (amount, max nights, how it is paid)", E),
        ("Bambini: ammessi? gratuiti fino ad anni", "Children: allowed? free up to age", E),
        ("Struttura non fumatori / area fumatori", "Non-smoking property / smoking area", E),
        ("Parcheggio: dove si consiglia? costo?", "Parking: where? cost?", E),
        ("Ascensore", "Lift", E),
        ("Deposito bagagli", "Luggage storage", N),
        ("Feste ed eventi", "Parties and events", N),
        ("Orari di silenzio", "Quiet hours", N),
        ("Pulizie delle camere ogni", "Housekeeping every", N),
        ("Colazione inclusa", "Breakfast included", N),
        ("Reception 24h", "24-hour reception", N),
        ("Servizio navetta", "Shuttle service", N),
        ("Parcheggio biciclette", "Bike parking", N),
        ("Noleggio biciclette", "Bike hire", N),
        ("Banco escursioni", "Tour desk", N),
        ("Aria condizionata nelle aree comuni", "Air conditioning in common areas", N),
        ("Sala comune/TV", "Shared lounge / TV room", N),
        ("Cucina in comune (lavastoviglie, microonde, forno, stoviglie)", "Shared kitchen (dishwasher, microwave, oven, dishes)", N),
        ("Lavatrice/asciugatrice/ferro in comune", "Shared washer / dryer / iron", N),
        ("Piscina", "Pool", N),
        ("Spiaggia", "Beach", N),
        ("Bar", "Bar", N),
        ("Sauna in zona comune", "Shared sauna", N),
        ("Giardino comune", "Shared garden", N),
        ("Terrazza o solarium in comune", "Shared terrace or sun deck", N),
        ("Barbecue in comune", "Shared barbecue", N),
        ("Camino in zona comune", "Fireplace in common area", N),
        ("Arredi esterni in comune", "Shared outdoor furniture", N),
        ("Sala giochi", "Games room", N),
        ("Camere per disabili", "Accessible rooms", N),
        ("Camere insonorizzate", "Soundproofed rooms", N),
        ("Telecamere? Dove? (solo esterne)", "Security cameras? Where? (outdoor only)", E),
        ("Pulizia da imprese professionali", "Professional cleaning company", N),
        ("Biancheria lavata secondo linee guida", "Linen washed to guidelines", N),
    ],
}

HEADER = ("Campo", "Field (EN)", "Priorità / priority", "Risposta / answer")


def build_md():
    out = ["# Intake template / Scheda raccolta dati",
           "",
           "Fill what you know. Essential fields (`essenziale`) first; leave the rest blank. "
           "Generated by `scripts/build_intake.py`: edit the table there, not here.",
           "Compila quello che sai, prima i campi `essenziale`. Niente dati amministrativi: "
           "codice fiscale, IBAN, PEC e PIN del gestionale non servono per l'annuncio.", ""]
    for sheet, rows in FIELDS.items():
        out += [f"## {sheet}", "", "| " + " | ".join(HEADER) + " |", "|---|---|---|---|"]
        out += [f"| {it} | {en} | {p} |  |" for it, en, p in rows]
        out.append("")
    return "\n".join(out)


def col(i):
    return "ABCD"[i]


def sheet_xml(rows):
    lines = []
    for r, row in enumerate([HEADER] + [(it, en, p, "") for it, en, p in rows], 1):
        style = ' s="1"' if r == 1 else ""
        cells = "".join(
            f'<c r="{col(i)}{r}" t="inlineStr"{style}><is><t>{escape(v)}</t></is></c>'
            for i, v in enumerate(row) if v)
        lines.append(f'<row r="{r}">{cells}</row>')
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            '<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" state="frozen"/></sheetView></sheetViews>'
            '<cols><col min="1" max="1" width="55" customWidth="1"/><col min="2" max="2" width="50" customWidth="1"/>'
            '<col min="3" max="3" width="18" customWidth="1"/><col min="4" max="4" width="50" customWidth="1"/></cols>'
            f'<sheetData>{"".join(lines)}</sheetData></worksheet>')


def build_xlsx(path):
    names = list(FIELDS)
    ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="xml" ContentType="application/xml"/>'
          '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
          '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
          + "".join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
                    for i in range(1, len(names) + 1)) + '</Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
            '</Relationships>')
    wb = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
          'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>'
          + "".join(f'<sheet name="{n}" sheetId="{i}" r:id="rId{i}"/>' for i, n in enumerate(names, 1))
          + '</sheets></workbook>')
    wbrels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
              '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
              + "".join(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i}.xml"/>'
                        for i in range(1, len(names) + 1))
              + f'<Relationship Id="rId{len(names) + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
              '</Relationships>')
    styles = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
              '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
              '<fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts>'
              '<fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills>'
              '<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>'
              '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
              '<cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
              '<xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1"/></cellXfs>'
              '</styleSheet>')
    # fixed timestamp so rebuilding an unchanged table gives an identical file
    def add(z, name, data):
        z.writestr(zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(path, "w") as z:
        add(z, "[Content_Types].xml", ct)
        add(z, "_rels/.rels", rels)
        add(z, "xl/workbook.xml", wb)
        add(z, "xl/_rels/workbook.xml.rels", wbrels)
        add(z, "xl/styles.xml", styles)
        for i, n in enumerate(names, 1):
            add(z, f"xl/worksheets/sheet{i}.xml", sheet_xml(FIELDS[n]))


def write(dest):
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "intake-template.md").write_text(build_md() + "\n", encoding="utf-8", newline="\n")
    build_xlsx(dest / "intake-template.xlsx")


def self_test():
    import xml.etree.ElementTree as ET
    banned = ("codice fiscale", "iban", "pec", "pin", "partita iva", "catastali", "octorate", "titolare")
    for rows in FIELDS.values():
        for it, en, p in rows:
            assert p in (E, N), it
            words = " " + it.lower().replace("(", " ").replace(")", " ") + " "
            assert not any(f" {b} " in words for b in banned), it
    assert any(it.startswith("CIN") for it, _, _ in FIELDS["Struttura"])
    with tempfile.TemporaryDirectory() as d:
        write(Path(d))
        with zipfile.ZipFile(Path(d) / "intake-template.xlsx") as z:
            assert z.testzip() is None
            wb = ET.fromstring(z.read("xl/workbook.xml"))
            names = [s.get("name") for s in wb.iter("{http://schemas.openxmlformats.org/spreadsheetml/2006/main}sheet")]
            assert names == ["Struttura", "Camere", "Generali"], names
            for i, n in enumerate(names, 1):
                root = ET.fromstring(z.read(f"xl/worksheets/sheet{i}.xml"))
                rows = root.findall(".//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row")
                assert len(rows) == len(FIELDS[n]) + 1, n
        md = (Path(d) / "intake-template.md").read_text(encoding="utf-8")
        assert md.count("| essenziale |") == sum(p == E for r in FIELDS.values() for _, _, p in r)
    print("build_intake self-test: ok")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        write(Path(__file__).resolve().parent.parent / "assets")
        print("wrote assets/intake-template.md and assets/intake-template.xlsx")
