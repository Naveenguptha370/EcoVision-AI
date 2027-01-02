# Configuring Regional Recycling Rules

EcoVision AI ships with a conservative **Global Default** ruleset in `recycling_rules`.

To add verified local rules for your city or campus:

1. Verify official guidance from your municipality or waste authority.
2. Insert entries into the `recycling_rules` table with a clear `region` label (for example, `Hyderabad` or `Campus North`).
3. Query filtered rules via `GET /api/v1/education/rules?region=<Region>`.
4. Always note contamination restrictions (greasy cardboard, unwashed plastics, lithium batteries).
