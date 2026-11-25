# Zero required API keys

Every skill works with web search, open data (InsideBnB) and data the user pastes or attaches. Paid exports (AirDNA, AirROI, Beyond) are optional inputs, read if given and never required.

Skills may soft-depend on other skills: "if `anti-ai-slop-writing` is installed, use it; otherwise follow `shared/style-rules.md`". Never a hard dependency.

Why: a required key cuts adoption to almost nobody. Live data at scale is CasaData's job, not this repo's.
