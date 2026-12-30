---
nrhp_ref: '12000964'
nrhp_refs_all:
- '12000964'
name: Wallowa County Chieftain Building
state: oregon
county: Wallowa
county_slug: wallowa
city: Enterprise
address: 106 NW. 1st St.
gers_id: cf129209-f052-47b3-ad74-e2eba9048336
status: held
publishable: false
held_reason: Footprint 1689m2 bbox73x24m vs 50x80ft block (372m2); merges downtown block, needs rematch
lon: -117.2795115
lat: 45.4260569
eave_height_m: 4.6
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000964.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000964.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000964
quality:
  verdict: held
  held_reason: Footprint 1689m2 bbox73x24m vs 50x80ft block (372m2); merges downtown block, needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held — footprint mismatch: Footprint 1689m2 bbox73x24m vs
    50x80ft block (372m2); merges downtown block, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/12000964.py
model_file: models/oregon/wallowa/models-by-gers/cf129209-f052-47b3-ad74-e2eba9048336.gltf
index: models/oregon/wallowa/index.yaml
---

# 12000964 — Wallowa County Chieftain Building

106 NW. 1st St., Enterprise, Wallowa County, Oregon.

Status **held** — held: Footprint 1689m2 bbox73x24m vs 50x80ft block (372m2); merges downtown block, needs rematch. GERS `cf129209-f052-47b3-ad74-e2eba9048336`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000964.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- Photos PDF not digitized (PNG placeholder); embedded photos in nomination Text PDF viewed

## Judge / review summary

Review verdicts: Verdict: Held — footprint mismatch: Footprint 1689m2 bbox73x24m vs 50x80ft block (372m2); merges downtown block, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12000964 — Wallowa County Chieftain Building (Enterprise)**

Verdict: Held — footprint mismatch: Footprint 1689m2 bbox73x24m vs 50x80ft block (372m2); merges downtown block, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1916 one-part commercial block dressed Bowlby stone, 1 story 50x80ft, east front centered entry flanked windows, flat roof stone parapet higher front, concrete lintels/sills, north concrete-block addition set back; embedded photos east/north

Model: bespoke `pipeline/manual/12000964.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 1689 m2, GERS `cf129209-f052-47b3-ad74-e2eba9048336`).
Eave 4.6 m, total 5.3 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
HELD: Footprint 1689m2 bbox73x24m vs 50x80ft block (372m2); merges downtown block, needs rematch. Model exists but must be excluded from manifest pending rematch.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
parapet/front glazing understated; raised front band. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/12000964.py`; packet `models/oregon/by-gers/cf129209-f052-47b3-ad74-e2eba9048336/model.gltf` +
`metadata.json` (119221 bytes, sha256 b7d3331f22c4…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/12000964-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF placeholder), render2 compared, render3 saved.
- Largest discrepancy fixed: centered east entry added, parapet metal extension band darkened per embedded photos (blue-trim stone facade); held confirmed (downtown-block merged footprint).
- Status after review: held — Footprint 1689m2 bbox73x24m vs 50x80ft block (372m2); merges downtown block, needs rematch.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
