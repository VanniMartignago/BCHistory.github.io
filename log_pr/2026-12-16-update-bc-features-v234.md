# Feature research V234 — 2026-12-16

Baseline V233, result V234. Added 1: Use ReadCommitted isolation for query data reads (BC 29.0). Modified 0.

The Microsoft ReadState reference documents the value from runtime 18.0; Microsoft's runtime mapping associates runtime 18 with BC 29. This query-specific setting is distinct from the existing BC 22 record-level ReadIsolation entry. Exact minor and availability dates were not independently established; 29.0 follows the major-version convention. Cloud and on-premises default to Yes under project rules, rather than being separately verified. Reviewed URLs: [batch ledger](reviews-200-night-dec16.txt).
