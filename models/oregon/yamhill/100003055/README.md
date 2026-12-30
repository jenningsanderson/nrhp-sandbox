---
nrhp_ref: '100003055'
nrhp_refs_all:
- '100003055'
name: Cameo Theatre
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: 304 E 1st St.
gers_id: c779e4a8-3dc4-456a-b3d2-e06291ed291e
status: finished
publishable: true
held_reason: null
lon: -122.9767439
lat: 45.3001076
eave_height_m: 8.4
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003055
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 15.7m north edge vs text facade 50ft5in (15.4m); depth 31m auditorium
    volume. Fit good.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100003055.py
model_file: models/oregon/yamhill/models-by-gers/c779e4a8-3dc4-456a-b3d2-e06291ed291e.gltf
index: models/oregon/yamhill/index.yaml
---

# 100003055 — Cameo Theatre

304 E 1st St., Newberg, Yamhill County, Oregon.

Status **finished**. GERS `c779e4a8-3dc4-456a-b3d2-e06291ed291e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100003055.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 15.7m north edge vs text facade 50ft5in (15.4m); depth 31m auditorium volume. Fit good.

## Gaps

- Sign lettering/medallion portrait not modelled (no textures); marquee trapezoid simplified to slab; height inferred from 2.5 stories (no Overture height)

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100003055 Cameo Theatre — manual review (Oregon tranche1 sculpt 3/5)**

Verdict: **publishable**
GERS: c779e4a8-3dc4-456a-b3d2-e06291ed291e · Newberg, Yamhill County · 304 E 1st St.
Sources: nomination Text+Photos PDFs fetched cache-first sequentially (2s pauses, no 429) into
`conflation/oregon/cache/100003055-Text.pdf` / `100003055-Photos.pdf`; pdftotext description read;
photo pages pdftoppm-rendered and viewed (Photos PDF is placeholder; exterior photos inside Text PDF viewed).
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003055.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003055.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/100003055
Script: `pipeline/manual/100003055.py` (bespoke, _oregon_builder footprint-rooted, 90001204 pattern).
Packet: `models/oregon/by-gers/c779e4a8-3dc4-456a-b3d2-e06291ed291e/metadata.json` + `model.gltf` only. Manifest not edited (coordinator).

Evidence:
- Text: 2.5-story concrete Art Deco/Streamline, asymmetrical north facade, recessed west entry under trapezoid marquee, east storefront, projecting west bay w/ stepped spans+black glass+vertical sign, east 3 five-light vertical windows, grooved cornice, flat roof parapet, blank sides, rear exits
- Photos viewed (Text figs 12-16, 1937): cream facade, marquee with round cameo medallion, vertical CAMEO sign, storefront east

Footprint fit: Footprint 15.7m north edge vs text facade 50ft5in (15.4m); depth 31m auditorium volume. Fit good.
Match: confidence high, distance 0.0m, area 491m2, evidence ['NRHP point inside footprint', 'exact Overture address inside/on footprint', 'name similarity 1.00'].

Iterations (2):
Render1 north front compressed, marquee dark/small. Render2 marquee enlarged/lightened, AZ tried 215 (side, worse) reverted 180.
Renders: render1, render2 in this directory.
Note: shared render() is painter's-algorithm preview; diagonal roof/wall triangles can
cover openings in PNG that are correctly placed in glTF.

Remaining gaps:
- Sign lettering/medallion portrait not modelled (no textures); marquee trapezoid simplified to slab; height inferred from 2.5 stories (no Overture height)

### Independent review (render3)
Reviewer did not sculpt this model. Cache-first: read cached nomination text/description and viewed cached photo sheets + render2 (no new fetch).
Largest discrepancy: marquee read as plain slab, no cameo medallion (Text figs 14-16, rendered from cached Text PDF pp.55-56), sign fin stopped at parapet. Fix: stepped-box medallion + dark cameo centre on marquee front, light marquee fascia, taller black sign fin (total 10.15m), black storefront base. Render3 viewed; medallion small at this azimuth, blank side wall correct per text (grey panels are painter's-algorithm bleed). Verdict unchanged: publishable.
Iterations: 3. Renders: render1, render2, render3. Metadata iterations=3.
