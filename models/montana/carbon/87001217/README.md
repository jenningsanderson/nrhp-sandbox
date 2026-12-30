---
nrhp_ref: '87001217'
nrhp_refs_all:
- '87001217'
name: Bridger Opera House
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: E. Broadway
gers_id: 0602cfe0-5852-4e27-8fed-d3e2ba7f035d
status: held
publishable: false
held_reason: 'Tier B sculpt: footprint 96m2 slice vs 50x100ft dance-floor hall; fragment, held pending
  rematch.'
lon: null
lat: null
eave_height_m: 4.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001217
quality:
  verdict: legacy-review-held
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Legacy review verdict HELD in judge_summary; sculpting package verdict UNJUDGED (no JUDGE.md, no rubric scores). Status/held_reason fields are separate.'
  held_reason: 'Tier B sculpt: footprint 96m2 slice vs 50x100ft dance-floor hall; fragment, held pending
    rematch.'
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: **HELD** — Tier B sculpt: footprint 96m2 slice vs 50x100ft
    dance-floor hall; fragment, held pending rematch.'
sculpt: sculpt.py
source_script: pipeline/manual/87001217.py
model_file: models/montana/carbon/models-by-gers/0602cfe0-5852-4e27-8fed-d3e2ba7f035d.gltf
index: models/montana/carbon/index.yaml
---

# 87001217 — Bridger Opera House

E. Broadway, Bridger, Carbon County, Montana.

Status **held** — held: Tier B sculpt: footprint 96m2 slice vs 50x100ft dance-floor hall; fragment, held pending rematch.. GERS `0602cfe0-5852-4e27-8fed-d3e2ba7f035d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001217.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **HELD** — Tier B sculpt: footprint 96m2 slice vs 50x100ft dance-floor hall; fragment, held pending rematch.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001217 Bridger Opera House — manual review (Tier B tranche 1/5)**

Verdict: **HELD** — Tier B sculpt: footprint 96m2 slice vs 50x100ft dance-floor hall; fragment, held pending rematch.
GERS: 0602cfe0-5852-4e27-8fed-d3e2ba7f035d · Bridger, Carbon County · E. Broadway
Sources: nomination Text+Photos PDFs fetched cache-first 2026-12-27 into
`conflation/batch2/cache/87001217-Text.pdf` / `87001217-Photos.pdf` (sequential, 2s
pauses, no 429); pdftotext Section 7 read; photo pages pdftoppm-rendered and viewed.
Photo viewpoint compared: southwest view photo #13.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001217.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001217.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/87001217
Script: `pipeline/manual/87001217.py` (bespoke; helpers copied/adapted from
90001204 pattern, no generic generator). Packet:
`models/montana/by-gers/0602cfe0-5852-4e27-8fed-d3e2ba7f035d/metadata.json` + `model.gltf` only.
Manifest not edited (coordinator).

Evidence:
- Text: gambrel 1.5-story novelty-siding hall, green asphalt shingles, rubble foundation, large 2/2 windows, double 5-panel main doors, 3 south rear exits, dance floor 50x100ft, stage south
- Photo viewed SW: barn-like gambrel, weathered siding, tall windows, gable-end openings

Footprint fit: Footprint 20.8x4.6m/96m2 narrow slice vs hall with 50x100ft dance floor (~16x31m): clearly fragment/wrong. Model at evidence scale N-S rooted; held pending rematch.
Match: tier B, distance 6.7m, area 96m2, evidence ['6.7m', 'road match east broadway avenue'].

Iterations (2; independent reviewer to add 3rd):
Render1: viewpoint SE rear. Render2: AZ toward SW photo viewpoint; gambrel profile, side 2/2 windows, gable door read vs photo.
Renders: render1, render2 in this directory.
Note: shared render() is a painter's-algorithm preview; diagonal wall
triangles can cover openings in the PNG that are correctly placed in the
glTF (depth-buffered viewers render them fine).

Remaining gaps:
- Footprint slice (see mismatch); building size inferred from 50x100ft dance floor + walls; interior stage/floor not modelled

### Independent review (render3) — HELD (unchanged)
Cache text read; 2 photo pages + render2 viewed. Largest: render2 cropped/rear; gambrel lower slope too short; 6 oversize side windows; gable-end openings wrong (3 upper, no lower flanking); chimney hidden/oversize. Fixed: tall steep lower gambrel profile, 5 large 2/2 side windows, corner boards, double doors on concrete steps with flanking lower + 2 upper gable windows, small west-slope brick chimney, AZ to front gable+side. Render3 viewed vs SW photo. Remaining: 96m2 slice vs 50x100ft dance-floor hall - held=true unchanged; size inferred from dance floor; door-end orientation inferred from single photo.
