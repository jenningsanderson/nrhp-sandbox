---
nrhp_ref: '93000925'
nrhp_refs_all:
- '93000925'
name: Still--Perkins House
state: oregon
county: Umatilla
county_slug: umatilla
city: Milton-Freewater
address: 112 SE. Sixth Ave.
gers_id: 8c721a96-83a4-4146-a0b2-08d9dcc184d7
status: held
publishable: false
held_reason: Footprint 79m2/11x7.1m fragment vs nomination 34x60ft (10.4x18.3m,190m2) first floor; only
  part of house, needs rematch
lon: -118.3841278
lat: 45.9301961
eave_height_m: 4.2
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000925.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000925.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000925
quality:
  verdict: held
  held_reason: Footprint 79m2/11x7.1m fragment vs nomination 34x60ft (10.4x18.3m,190m2) first floor; only
    part of house, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 79m2/11x7.1m fragment vs nomination 34x60ft
    (10.4x18.3m,190m2) first floor; only part of house, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/93000925.py
model_file: models/oregon/umatilla/models-by-gers/8c721a96-83a4-4146-a0b2-08d9dcc184d7.gltf
index: models/oregon/umatilla/index.yaml
---

# 93000925 — Still--Perkins House

112 SE. Sixth Ave., Milton-Freewater, Umatilla County, Oregon.

Status **held** — held: Footprint 79m2/11x7.1m fragment vs nomination 34x60ft (10.4x18.3m,190m2) first floor; only part of house, needs rematch. GERS `8c721a96-83a4-4146-a0b2-08d9dcc184d7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000925.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment

## Gaps

- Patterned shingle bands schematic
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 79m2/11x7.1m fragment vs nomination 34x60ft (10.4x18.3m,190m2) first floor; only part of house, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000925 — Still--Perkins House (Milton-Freewater)**

Verdict: Held — Footprint 79m2/11x7.1m fragment vs nomination 34x60ft (10.4x18.3m,190m2) first floor; only part of house, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/93000925-Text.pdf`, `93000925-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Eastlake Stick Queen Anne 1.5st, gable roof + rear hip, two setting porches, polygonal bays both sides+front, fishscale/diamond/rectangular patterned shingles below gables, hexagon portal window east; photos tall front gable, patterned shingles, porch

Model: bespoke `pipeline/manual/93000925.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 79 m2, GERS `8c721a96-83a4-4146-a0b2-08d9dcc184d7`).
Eave 4.2 m, total 7.6 m, roof `gable_perp`, floors/opening rows 2,
front azimuth ~90deg. Features written in script: porch, bay, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Patterned shingle bands schematic. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/93000925.py`; packet `models/oregon/by-gers/8c721a96-83a4-4146-a0b2-08d9dcc184d7/model.gltf` +
`metadata.json` (65859 bytes, sha256 6a16fa1c07f8…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/93000925-Text.pdf`), nomination photos viewed (`93000925-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (footprint fragment); patterned-shingle band below front gable and hexagonal portal window added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
