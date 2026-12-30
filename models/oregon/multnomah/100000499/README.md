---
nrhp_ref: '100000499'
nrhp_refs_all:
- '100000499'
name: Alco Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 100-11- NE Martin Luther King Blvd.
gers_id: ee97ef21-3b63-47b0-8040-62554996a022
status: held
publishable: false
held_reason: Footprint 14m2 3x4m fragment vs 60x100ft 3st apartment building; fragment only, needs rematch
lon: -122.6113571
lat: 45.5238316
eave_height_m: 11.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000499.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000499.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000499
quality:
  verdict: held
  held_reason: Footprint 14m2 3x4m fragment vs 60x100ft 3st apartment building; fragment only, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 5
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 14m2 3x4m fragment vs 60x100ft 3st apartment
    building; fragment only, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/100000499.py
model_file: models/oregon/multnomah/models-by-gers/ee97ef21-3b63-47b0-8040-62554996a022.gltf
index: models/oregon/multnomah/index.yaml
---

# 100000499 — Alco Apartments

100-11- NE Martin Luther King Blvd., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 14m2 3x4m fragment vs 60x100ft 3st apartment building; fragment only, needs rematch. GERS `ee97ef21-3b63-47b0-8040-62554996a022`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100000499.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- Photos PDF not digitized (PNG placeholder); embedded nomination photos in Text PDF viewed instead
- HELD: Footprint 14m2 3x4m fragment vs 60x100ft 3st apartment building; fragment only, needs rematch

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 14m2 3x4m fragment vs 60x100ft 3st apartment building; fragment only, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100000499 — Alco Apartments (Portland)**

Verdict: HELD — Footprint 14m2 3x4m fragment vs 60x100ft 3st apartment building; fragment only, needs rematch

Source: Embedded nomination photos in Text PDF viewed (Photos PDF returned PNG placeholder, not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Alco Apartments 3st beige brick 60x100ft, storefront ground floor, metal cornice parapet brick banding lightwell; embedded color photo brick front

Model: bespoke `pipeline/manual/100000499.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 14 m2, GERS `ee97ef21-3b63-47b0-8040-62554996a022`).
Eave 11.6 m, total 12.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (band2(b,3.9,4.25,'trim',0.14); band2(b,7.8,8.15,'trim',0.14)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD footprint caveat above; model exists but must be excluded from manifest pending rematch.

Files: script `pipeline/manual/100000499.py`; packet `models/oregon/by-gers/ee97ef21-3b63-47b0-8040-62554996a022/model.gltf` +
`metadata.json` (45362 bytes, sha256 cac85a991c67…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: held confirmed (14m2 fragment vs 60x100ft); entry arch narrowed, azimuth 3/4. Regenerated bespoke script; render3: render3. Verdict: HELD confirmed.
