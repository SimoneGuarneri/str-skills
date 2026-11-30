---
tags: [str-deal-analyzer]
max_turns: 40
timeout_seconds: 1500
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

here's the str_handoff block from yesterday's market report. run the numbers on the deal: purchase 210k, 30% down, mortgage 3.4% over 25 years, setup 18k. Don't ask, assume what you need and flag it.

```yaml
str_handoff:
  version: 1
  subject: { type: apartment, guests: 4, bedrooms: 2, zone: "San Salvario, Torino", country: IT }
  currency: EUR
  adr: 98
  occupancy: 0.69
  ramp_up_year1: 0.7
  comps_occupancy_median: 0.72
  supply_growth_pct: 0.05
  regulation: unverified
  offpeak_revenue_share: 0.71
  sources:
    - { figure: adr, label: REAL, source: "InsideBnB Torino 2026-09 snapshot, comps median" }
    - { figure: occupancy, label: ESTIMATED, source: "review-based proxy on 9 comps" }
```
