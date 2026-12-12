# Two tries, one booking

[Illustrated first pass](question.png)

How do retries repeat a job without repeating its effects? The agent can run its booking job twice. It saves a unique key for the intended reservation before the first attempt and reuses it when the reply goes missing. In the fictional ferry office, the service records the key, request and seat assignment together. When the same caller sends the same request again, the service checks the existing entry and returns seat 12. The missing confirmation never meant the first booking had failed.

## Primary sources

- Malcolm Featonby, [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/), The Amazon Builders’ Library. The timeout example explains why the outcome can be unknown. The sections on client request identifiers and equivalent replies support the single locked ledger row, which stands for an all-or-nothing, durable transaction at the service.
- Stripe, [Idempotent requests](https://docs.stripe.com/api/idempotent_requests). The API v1 example supports matching the original parameters, replaying a stored response and the warning that a reused key can count as new after its record expires.

## Scope and limits

K7 is a short visual stand-in for a unique identifier. Two intentional bookings need distinct keys even if their details match. A real service must also coordinate simultaneous attempts so both cannot claim the same key. A separate local log in the agent cannot by itself protect an external booking. Each independent effect in a longer job needs its own protection. The pictured case assumes a successful first transaction followed by a lost reply. Other failures and concurrent requests may produce errors, and a retry cannot guarantee eventual success.

## Artwork and inspection

Both originals below were inspected and supplied together for one whole-page generation. SHA-256 identifies the exact reference bytes.

- Workshop, `design/places/workshop.png` — `82eea45a26d2b2b69c23ac5d187dafd996d9e5f0837dccba3210106040fa6879`
- Anatomy of an Agent, `design/references/anatomy-of-an-agent.webp` — `07d25ab1ffd0e4a197b15cb07910f7bef5fd88415624501e40a59872da977cbc`

The 1122 × 1402 export retains the blue-capped agent, empty apron pockets, green desk, shelf owl and watercolor treatment. At reading size both request tickets carry K7, the magnified row agrees with the main ledger and the blue confirmation shows seat 12. Both source credits are legible. The lettering is rasterized. Independent reading is a separate review step.

Use the clasp across the ledger row when a reader needs to see which pieces of a change must be saved together.
