# Scoring Model

| Signal | Points |
|---|---:|
| Clear paid offer | +3 |
| Manual-payment signs | +5 |
| Active in last 3 days | +2 |
| Active in last 7 days | +1 |
| Monthly access sold | +2 |
| Public Telegram contact found | +2 |
| DMs open | +2 |
| Discord community (best fit) | +2 |
| Estimated 30+ paid members | +3 |
| Checkout system already installed | -6 |
| Inactive over 30 days | -6 |
| Followers outside 500-30k | -3 |

## Tiers

- **Tier A (12+):** contact first. Active, manual pain, reachable.
- **Tier B (8-11):** contact second.
- **Tier C (under 8):** keep for later or drop.

The scorer in `lead_scorer.py` implements exactly these rules and
deduplicates by handle before scoring.
