---
nrhp_ref: '74001722'
nrhp_refs_all:
- '74001722'
name: Tualatin Academy
state: oregon
county: Washington
county_slug: washington
city: Forest Grove
address: Pacific University Campus, 2043 College Way
gers_id: d266e9de-3e87-4f60-81da-fe1f073e5e55
status: held
publishable: false
held_reason: Footprint 897m2 bbox22x43m vs 20x45ft hall (84m2); merges campus buildings, needs rematch
lon: -123.1094649
lat: 45.5209266
eave_height_m: 6.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001722.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001722.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001722
quality:
  verdict: held
  held_reason: Footprint 897m2 bbox22x43m vs 20x45ft hall (84m2); merges campus buildings, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Held — footprint mismatch: Footprint 897m2 bbox22x43m vs 20x45ft
    hall (84m2); merges campus buildings, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/74001722.py
model_file: models/oregon/washington/models-by-gers/d266e9de-3e87-4f60-81da-fe1f073e5e55.gltf
index: models/oregon/washington/index.yaml
---

# 74001722 — Tualatin Academy

Pacific University Campus, 2043 College Way, Forest Grove, Washington County, Oregon.

Status **held** — held: Footprint 897m2 bbox22x43m vs 20x45ft hall (84m2); merges campus buildings, needs rematch. GERS `d266e9de-3e87-4f60-81da-fe1f073e5e55`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001722.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Held — footprint mismatch: Footprint 897m2 bbox22x43m vs 20x45ft hall (84m2); merges campus buildings, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001722 — Tualatin Academy (Forest Grove)**

Verdict: Held — footprint mismatch: Footprint 897m2 bbox22x43m vs 20x45ft hall (84m2); merges campus buildings, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1850 Old College Hall 20x45ft 2-story frame, clapboard, hipped roof, octagonal louvered belfry bracketed cornice, regular 12/12 sash 2 bays ends, open porches east/west; photos front/side

Model: bespoke `pipeline/manual/74001722.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 897 m2, GERS `d266e9de-3e87-4f60-81da-fe1f073e5e55`).
Eave 6.6 m, total 11.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: Footprint 897m2 bbox22x43m vs 20x45ft hall (84m2); merges campus buildings, needs rematch. Model exists but must be excluded from manifest pending rematch.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
belfry underscaled vs photo; enlarged belvedere. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/74001722.py`; packet `models/oregon/by-gers/d266e9de-3e87-4f60-81da-fe1f073e5e55/model.gltf` +
`metadata.json` (204404 bytes, sha256 ac5c7c9b2349…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/74001722-Text.pdf), nomination photos viewed (74001722-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: octagonal belfry enlarged/lowered onto hip ridge (was floating underscaled), west porch narrowed; held confirmed (campus merged footprint vs 30x60ft hall).
- Status after review: held — Footprint 897m2 bbox22x43m vs 20x45ft hall (84m2); merges campus buildings, needs rematch.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
