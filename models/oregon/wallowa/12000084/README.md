---
nrhp_ref: '12000084'
nrhp_refs_all:
- '12000084'
name: Enterprise Mercantile and Milling Company Building
state: oregon
county: Wallowa
county_slug: wallowa
city: Enterprise
address: 115 E. Main St.
gers_id: eba8d887-22ff-4b1d-98a6-b79eb84338c6
status: held
publishable: false
held_reason: Footprint 1844m2 rectangle 55.6x32.8m vs nomination 110x150ft (33.5x45.7m,1533m2); merges
  adjacent stone building/street extent; needs rematch
lon: -117.2768167
lat: 45.4258011
eave_height_m: 11.4
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000084
quality:
  verdict: held
  held_reason: Footprint 1844m2 rectangle 55.6x32.8m vs nomination 110x150ft (33.5x45.7m,1533m2); merges
    adjacent stone building/street extent; needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/12000084.py
model_file: models/oregon/wallowa/models-by-gers/eba8d887-22ff-4b1d-98a6-b79eb84338c6.gltf
index: models/oregon/wallowa/index.yaml
---

# 12000084 — Enterprise Mercantile and Milling Company Building

115 E. Main St., Enterprise, Wallowa County, Oregon.

Status **held** — held: Footprint 1844m2 rectangle 55.6x32.8m vs nomination 110x150ft (33.5x45.7m,1533m2); merges adjacent stone building/street extent; needs rematch. GERS `eba8d887-22ff-4b1d-98a6-b79eb84338c6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000084.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 1844m2 rectangle 55.6x32.8m vs nomination 110x150ft (33.5x45.7m,1533m2); merges adjacent stone building/street extent; needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12000084 — Enterprise Mercantile and Milling Company Building (Enterprise)**

Verdict: Held for rematch
Held reason: Footprint 1844m2 rectangle 55.6x32.8m vs nomination 110x150ft (33.5x45.7m,1533m2); merges adjacent stone building/street extent; needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Photos embedded in Text PDF (Photos PDF is stub).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1916-22 Enterprise Mercantile stone/concrete Commercial 3st rectangular 110x150ft, 7 bays Main +5 bays 1st, coursed-stone pilasters, window bands, entablature dentil cornice high parapet central pediment date plate, flat roof skylights; photo long stone facade pilasters

Model: bespoke `pipeline/manual/12000084.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 1844 m2, GERS `eba8d887-22ff-4b1d-98a6-b79eb84338c6`).
Eave 11.4 m, total 13.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
central skylight monitor on flat roof; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD packet excluded from manifest by coordinator.

Files: script `pipeline/manual/12000084.py`; packet `models/oregon/by-gers/eba8d887-22ff-4b1d-98a6-b79eb84338c6/model.gltf` +
`metadata.json` (269569 bytes, sha256 855e68039472…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/12000084-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF is stub), render2 compared, render3 saved.
Largest discrepancy fix: held confirmed; window bands added to Main St facade, skylight monitor and parapet pediment reduced. Regenerated bespoke script (no procedural generator), render3 saved: render3.
