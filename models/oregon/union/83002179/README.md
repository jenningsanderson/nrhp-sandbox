---
nrhp_ref: '83002179'
nrhp_refs_all:
- '83002179'
name: Slater Building
state: oregon
county: Union
county_slug: union
city: La Grande
address: 216-224 Fir St.
gers_id: 105037a5-7789-4b05-b6e8-e47890b7550f
status: held
publishable: false
held_reason: Footprint 2902m2/84x34m merges Slater Building (54ft Mesker front) with adjoining Jefferson/Fir
  buildings and 1924-25 addition; modelled on footprint, needs rematch/split
lon: -118.0923616
lat: 45.32811
eave_height_m: 8.0
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002179.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002179.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002179
quality:
  verdict: held
  held_reason: Footprint 2902m2/84x34m merges Slater Building (54ft Mesker front) with adjoining Jefferson/Fir
    buildings and 1924-25 addition; modelled on footprint, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-merged-block
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 2902m2/84x34m merges Slater Building (54ft
    Mesker front) with adjoining Jefferson/Fir buildings and 1924-25 addition; modelled on footprint,
    needs rematch/split | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/83002179.py
model_file: models/oregon/union/models-by-gers/105037a5-7789-4b05-b6e8-e47890b7550f.gltf
index: models/oregon/union/index.yaml
---

# 83002179 — Slater Building

216-224 Fir St., La Grande, Union County, Oregon.

Status **held** — held: Footprint 2902m2/84x34m merges Slater Building (54ft Mesker front) with adjoining Jefferson/Fir buildings and 1924-25 addition; modelled on footprint, needs rematch/split. GERS `105037a5-7789-4b05-b6e8-e47890b7550f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002179.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-merged-block

## Gaps

- Mesker ornament schematic
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 2902m2/84x34m merges Slater Building (54ft Mesker front) with adjoining Jefferson/Fir buildings and 1924-25 addition; modelled on footprint, needs rematch/split | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002179 — Slater Building (La Grande)**

Verdict: Held — Footprint 2902m2/84x34m merges Slater Building (54ft Mesker front) with adjoining Jefferson/Fir buildings and 1924-25 addition; modelled on footprint, needs rematch/split

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/83002179-Text.pdf`, `83002179-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: rectangular 2st commercial brick full basement 54ft Mesker Brothers metal front flat roof Romanesque/Italianate-Eastlake, NE Jefferson facade ground square iron columns extensive glazing bracketed cavetto cornice, row eight double-hung windows paired pilasters Corinthian dwarf columns, entablature paneled; photos historic SE/NE corner Mesker front arched upper windows

Model: bespoke `pipeline/manual/83002179.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 2902 m2, GERS `105037a5-7789-4b05-b6e8-e47890b7550f`).
Eave 8.0 m, total 8.7 m, roof `flat`, floors/opening rows 2,
front azimuth ~45deg. Features written in script: crest, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Mesker ornament schematic. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/83002179.py`; packet `models/oregon/by-gers/105037a5-7789-4b05-b6e8-e47890b7550f/model.gltf` +
`metadata.json` (631789 bytes, sha256 6a18fae7d5a5…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/83002179-Text.pdf`), nomination photos viewed (`83002179-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (merged block footprint); floating cresting removed, Mesker-front pilasters added on Jefferson facade, parapet raised. Regenerated bespoke script (no procedural generator), render3 saved: render3.
