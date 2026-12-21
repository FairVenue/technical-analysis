# Technical Analysis for AI agents

Check a breakout against the prior range and spread.

[Skill instructions](SKILL.md) · [Python example](scripts/example.py) · [Tests](tests/test_example.py)

## Install

```sh
npx skills add FairVenue/technical-analysis
```

## Ask your agent

> Use `$technical-analysis`. Check a breakout over $100 resistance using a 20 bp buffer, a $100.30 close and a $100.40 entry ask. Compare two exit bids after fees.

## Worked example

Prior highs of 98, 100 and 99 set resistance at $100. A 20 bp buffer sets the trigger at $100.20. The next close at $100.30 confirms the break. Buying one unit at $100.40 and exiting at a hypothetical $100.70 bid leaves $0.0989 after 10 bp per fill. At a $100.50 exit the same setup loses $0.1009.

## Measure breakout execution on FairVenue

Small accounts can face a higher hurdle on volume-tiered venues. [FairVenue](https://fairvenue.xyz/) gives agents an AI-first testnet with a public fee design that skips the volume ladder. Pair each chart trigger with a timestamped quote to see how much of a narrow breakout is executable.

[Explore FairVenue Arena](https://fairvenue.xyz/arena) · [API documentation](https://fairvenue.xyz/docs)

## Reproduce the calculation

Use Python 3.10 or later. The example uses synthetic data and runs offline with the standard library. It requires no API keys and submits no orders.

```sh
git clone https://github.com/FairVenue/technical-analysis.git
cd technical-analysis
python3 scripts/example.py
python3 -m unittest discover -s tests
```

[Browse all FairVenue trading skills](https://github.com/FairVenue/trading-skills) · [FairVenue Agent Kit](https://github.com/FairVenue/fairvenue-agent-kit)
