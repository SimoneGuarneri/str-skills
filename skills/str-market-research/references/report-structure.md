# Report structure

One structure for both formats. The Markdown report and the PDF carry the same sections in the same order; the PDF puts them on fixed A4 pages.

**Length: 3 pages, plus a 4th only when the gross-revenue gap between the blind estimate and the base scenario exceeds 10%, or the user still disagrees with the result after the second interview.** Otherwise the comparison closes in one line at the end of page 3. Whoever decides reads page 1; the rest supports it. In Markdown, mark each page boundary with a line `<!-- pagebreak -->`.

## Page 1: score, numbers, verdict

- Disclaimer (`shared/disclaimer.md`, in the user's language)
- Subject, Zone, city, deal type, date
- **Potential score** with its five parts, each with its points and one line on why
- **The number**: steady-state gross revenue, base scenario, with the conservative-optimistic range and year 1 shown separately
- KPIs: ADR, occupancy, RevPAR, operating margin before tax, each labelled
- Verdict in one or two sentences, naming the weakest part, and **the lever** that moves the score, quantified
- Label legend: REAL = from a named source, dated. ESTIMATED = assumption, reason given. "The score summarises stated assumptions; it does not measure the market."

No methodology on this page.

## Page 2: market and comps

- Sources named, with dates and the period covered
- Comps table: ID or short name, zone, guests, bedrooms, ADR, occupancy, reviews (12 months), source label; median row at the bottom
- Excluded comps and why
- Contaminations found and how each was handled
- Monthly profile table: month, ADR, occupancy, revenue, and the source of the shape

## Page 3: economics, alternatives, risks

- The three scenarios with the assumptions changed in each
- Gross to net, line by line, each labelled; tourist tax excluded with one line saying so
- Break-even occupancy against expected occupancy, setup cost, payback
- 3x3 sensitivity on operating margin
- STR / MTR / LTR comparison, with the 25-30% rule applied in words
- Risks: demand, new supply, regulation (always named, even when clear), operations
- Limits of the analysis: what is missing and what would narrow the estimate
- If the gap is within 10%, or there was no blind estimate: one line saying so. The report ends here, before the handoff block.

## Page 4: only when the gap exceeds 10% or the user disagrees

- Blind estimate and analysis side by side, gap in value and %
- Why they diverge, as concrete points
- Corrections from the second interview, each with its effect on the numbers and the score ("31 -> 36")
- Final position: revised or kept, with the argument. If disagreement remains, both readings.

## After the last page

The `str_handoff` YAML block in a ```yaml fence, then the one-line offer to continue in `str-deal-analyzer`. It closes the last page in both formats; if it would overflow that page, leave it out of the PDF and give it in chat.

## Tone

Plain and direct. Short sentences. No superlatives: if a zone is good, the numbers show it. The report must hold up when the answer is "no", and a report that sells is not credible when it advises against.

- Weak: "An exceptional location in one of the most sought-after areas, with very interesting yield potential."
- Strong: "Comparable units in the zone run at a median 71% occupancy. A sustainable ADR is EUR 118, above the city median of EUR 96, because the station is a 4-minute walk."

Keep ADR, occupancy and RevPAR as terms. For a reader who is not an investor, add a one-line glossary instead of simplifying them.

The reader changes the emphasis, never the numbers:
- **Own decision**: risks and the conditions on the verdict
- **Property owner** being pitched by an operator: the STR vs LTR comparison and what the operator does to reach the numbers
- **Investor or lender**: payback, break-even, sensitivity

## PDF

`python scripts/build_pdf.py report.md report.html [report.pdf]` converts the Markdown (headings, paragraphs, lists, tables, bold, inline code, `<!-- pagebreak -->`) into `assets/report_template.html`, one `.page` per page. `[REAL]` and `[ESTIMATED]` become coloured chips. With Playwright installed it also writes the PDF, warns when a page overflows A4 (the excess would be cut silently) and when there are more than 4 pages: cut prose first, never the data tables. Without Playwright, open the HTML in a browser and print to PDF.
