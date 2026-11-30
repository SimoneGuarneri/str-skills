# Global fallback

Country layer for a Subject outside Italy (ADR-0001). It holds no rates and no rules: it lists what to look up, so the user or their accountant can supply each figure. Until they do, the report stops before tax and says so.

Accept only official sources (tax authority, national or city government) with the date read, or a figure from the user's accountant. A rate nobody can source stays out.

## Tax: ask or look up

1. **Income tax on rental income** for a private individual: the rate the user pays (often their marginal rate) and the base, gross receipts or net of costs (and which costs: platform fees, cleaning, mortgage interest, depreciation). Pass it as `"tax": {"regime": "other", "rate": r, "base": "gross" | "margin"}` with its source in `src.tax`.
2. **Business threshold**: the units, nights, services or turnover at which short lets become a business (registration, VAT, social contributions, business tax).
3. **VAT** on accommodation, when the host is a business or crosses a turnover threshold.
4. **Withholding or platform reporting** (DAC7 in the EU): affects timing and visibility, not the amount.
5. **Non-resident owners**: filing duties in the property's country and at home, any double-tax treaty.
6. **Property tax**, and any second-home or vacancy surcharge: a fixed cost line with the bill or the accountant's figure.
7. **Tourist or occupancy tax**: who collects it (often the platform). Keep it out of revenue and costs.

## Rental modes

- Local contract types for medium and long lets: furnished monthly lets, student lets, standard tenancies, with their minimum terms and notice rules.
- Rent control or tenant protections that change the LTR risk: rent caps, eviction timelines.
- Rent references: the national statistics office or housing agency rent index for the area, plus 3–5 current ads for similar units, labelled REAL with the date.
- Whether long lets are taxed differently from short lets: often they are, so ask before comparing after tax.

## Financing

The mortgage math is the same everywhere (the script's annuity formula). Take the bank's offer: rate, fixed or variable, term, loan-to-value, fees. Purchase taxes and notary or lawyer fees come from a quote, never from a rate.
