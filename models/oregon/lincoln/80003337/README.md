---
nrhp_ref: '80003337'
nrhp_refs_all:
- '80003337'
name: Dorchester House
state: oregon
county: Lincoln
county_slug: lincoln
city: Lincoln City
address: 2701 U.S. 101
gers_id: 8f5b2254-1d61-4f2c-b24f-5706ffe9276e
status: held
publishable: false
held_reason: Footprint 1637m2 bbox64x48m vs 40x195ft inn (~725m2); merges adjacent mass, needs rematch
lon: -124.0075238
lat: 44.9847336
eave_height_m: 8.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003337
quality:
  verdict: held
  held_reason: Footprint 1637m2 bbox64x48m vs 40x195ft inn (~725m2); merges adjacent mass, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Held — footprint mismatch: Footprint 1637m2 bbox64x48m vs
    40x195ft inn (~725m2); merges adjacent mass, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/80003337.py
model_file: models/oregon/lincoln/models-by-gers/8f5b2254-1d61-4f2c-b24f-5706ffe9276e.gltf
index: models/oregon/lincoln/index.yaml
---

# 80003337 — Dorchester House

2701 U.S. 101, Lincoln City, Lincoln County, Oregon.

Status **held** — held: Footprint 1637m2 bbox64x48m vs 40x195ft inn (~725m2); merges adjacent mass, needs rematch. GERS `8f5b2254-1d61-4f2c-b24f-5706ffe9276e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003337.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Held — footprint mismatch: Footprint 1637m2 bbox64x48m vs 40x195ft inn (~725m2); merges adjacent mass, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003337 — Dorchester House (Lincoln City)**

Verdict: Held — footprint mismatch: Footprint 1637m2 bbox64x48m vs 40x195ft inn (~725m2); merges adjacent mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Dorchester House English country inn 3-story rectangular 40x145ft +50ft north extension, balloon frame, hipped composition roof numerous dormers, 2 gabled bays picture windows, recessed entry porch square columns, rear 2-story porch+3rd balcony; photos east front/south

Model: bespoke `pipeline/manual/80003337.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 1637 m2, GERS `8f5b2254-1d61-4f2c-b24f-5706ffe9276e`).
Eave 8.6 m, total 11.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: Footprint 1637m2 bbox64x48m vs 40x195ft inn (~725m2); merges adjacent mass, needs rematch. Model exists but must be excluded from manifest pending rematch.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
gabled bays/dormers underscaled; enlarged gablet and dormers. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003337.py`; packet `models/oregon/by-gers/8f5b2254-1d61-4f2c-b24f-5706ffe9276e/model.gltf` +
`metadata.json` (482640 bytes, sha256 5f5ca9a17f42…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/80003337-Text.pdf), nomination photos viewed (80003337-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: two documented gabled bays (was one), numerous dormers moved onto roof slope in a row; held confirmed (merged footprint vs 40x195ft inn).
- Status after review: held — Footprint 1637m2 bbox64x48m vs 40x195ft inn (~725m2); merges adjacent mass, needs rematch.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
