# Crypto Twitter Lead Gen

A lead-generation system for finding crypto community admins on X
(Twitter) who sell paid Discord / Telegram access and still handle
payments manually.

Built as the outreach engine for a paid-community automation agent:
invoice -> on-chain payment check -> role unlock -> reminders -> expiry.

> This public repo contains the method, scoring model, templates and a
> working lead scorer with **sample data only**. Real prospect lists,
> contact details and client information are kept private and are never
> committed here.

## Who it targets

- 500-30k followers (sweet spot 1k-15k), active in the last 7 days
- Sells premium access: signals, alpha, lowcap, futures, memecoin
- Manual-payment signs: "DM me to join", "send screenshot after payment",
  "spots open", manual renewal posts
- No checkout system installed yet
- A public contact channel (for example a Telegram handle in the bio)

Best fit: a Discord community with a Telegram contact channel.
Telegram-only communities are tracked separately.

## Three sourcing methods

1. **Keyword-intent search** (fast): rotate searches such as
   "DM me for premium", "premium Discord join", "VIP Telegram signals",
   "spots open DM me". Verify each profile by hand.
2. **Seed-graph mining** (deep): start from 10-15 seed accounts
   (community tools, large premium communities, known quality admins)
   and review their followers, following, replies and likes, depending
   on seed size. Engagers on DM-keyword posts are niche-qualified.
3. **Following-list mining**: review who quality admins and community
   tools follow. Smaller admins hide in those lists.

Detail: [docs/method.md](docs/method.md)

## Lead scorer

`lead_scorer.py` takes a CSV of manually researched prospects, removes
duplicates, scores each lead, assigns Tier A / B / C, and writes a
sorted CSV ready for a CRM.

```bash
python3 lead_scorer.py examples/sample_leads.csv scored_leads.csv
```

Scoring rewards a clear paid offer, recent activity, manual-payment
pain, a public contact channel and open DMs. It penalizes accounts that
already have a checkout system, are inactive, or are far outside the
target follower range. Rules: [docs/scoring.md](docs/scoring.md)

## Outreach principles

- Research uses public information only. Respect platform rules.
- No bots and no automated DMs. A human writes and sends every message.
- Personalize the first line. Never send identical copy to everyone.
- Follow up a few times, then stop.
- Ask about member count and payment method before quoting a price.

Generic templates: [outreach/templates.md](outreach/templates.md)

## Funnel model

1000 raw names -> 300 real admins -> 100 Tier A/B prospects ->
30-40 replies -> 8-12 conversations -> first founding clients.

Quality beats raw volume: a smaller list of active admins with real
manual-payment pain outperforms a huge scraped list.
