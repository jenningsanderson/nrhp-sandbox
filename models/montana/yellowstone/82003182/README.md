---
nrhp_ref: '82003182'
nrhp_refs_all:
- '82003182'
name: Prescott Commons
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: Rimrock Rd.
gers_id: 9d090752-cfcd-41cc-9409-4613baf1fee0
status: held
publishable: false
held_reason: 'Tier B sculpt: footprint 2733m2 Bair Family Student Center vs ~430m2 Prescott Commons; wrong/merged,
  held pending rematch.'
lon: null
lat: null
eave_height_m: 6.1
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003182
quality:
  verdict: held
  held_reason: 'Tier B sculpt: footprint 2733m2 Bair Family Student Center vs ~430m2 Prescott Commons;
    wrong/merged, held pending rematch.'
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: **HELD** — Tier B sculpt: footprint 2733m2 Bair Family Student
    Center vs ~430m2 Prescott Commons; wrong/merged, held pending rematch.'
sculpt: sculpt.py
source_script: pipeline/manual/82003182.py
model_file: models/montana/yellowstone/models-by-gers/9d090752-cfcd-41cc-9409-4613baf1fee0.gltf
index: models/montana/yellowstone/index.yaml
---

# 82003182 — Prescott Commons

Rimrock Rd., Billings, Yellowstone County, Montana.

Status **held** — held: Tier B sculpt: footprint 2733m2 Bair Family Student Center vs ~430m2 Prescott Commons; wrong/merged, held pending rematch.. GERS `9d090752-cfcd-41cc-9409-4613baf1fee0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003182.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **HELD** — Tier B sculpt: footprint 2733m2 Bair Family Student Center vs ~430m2 Prescott Commons; wrong/merged, held pending rematch.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003182 Prescott Commons — manual review (Tier B tranche 1/5)**

Verdict: **HELD** — Tier B sculpt: footprint 2733m2 Bair Family Student Center vs ~430m2 Prescott Commons; wrong/merged, held pending rematch.
GERS: 9d090752-cfcd-41cc-9409-4613baf1fee0 · Billings, Yellowstone County · Rimrock Rd.
Sources: nomination Text+Photos PDFs fetched cache-first 2026-12-27 into
`conflation/batch2/cache/82003182-Text.pdf` / `82003182-Photos.pdf` (sequential, 2s
pauses, no 429); pdftotext Section 7 read; photo pages pdftoppm-rendered and viewed.
Photo viewpoint compared: NW view + entrance (north) view.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003182.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003182.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/82003182
Script: `pipeline/manual/82003182.py` (bespoke; helpers copied/adapted from
90001204 pattern, no generic generator). Packet:
`models/montana/by-gers/9d090752-cfcd-41cc-9409-4613baf1fee0/metadata.json` + `model.gltf` only.
Manifest not edited (coordinator).

Evidence:
- Text: sandstone cross-axial 85x35ft hall + 28x28ft north block + 28x15ft south portico, twin 6x6ft towers 27.5ft, belt courses, intersecting gables, 10 dormers, end+rear chimneys, symmetric 6/2 sash, blind tower windows, monumental steps
- Photos viewed: rusticated sandstone, crenelated twin towers, dormered steep roof, tall end chimney, raised entrance

Footprint fit: Footprint 2733m2 named Bair Family Student Center vs described cross-axial commons ~430m2: clearly wrong/merged successor. Model at nomination dims; held pending rematch.
Match: tier B, distance 17.5m, area 2733m2, evidence ['17.5m', 'road match rimrock road', 'large footprint 2733m2'].

Iterations (2; independent reviewer to add 3rd):
Render1: stray triangles at ends. Render2: gable fix; twin crenelated towers, steps, dormers, end chimneys read vs photos.
Renders: render1, render2 in this directory.
Note: shared render() is a painter's-algorithm preview; diagonal wall
triangles can cover openings in the PNG that are correctly placed in the
glTF (depth-buffered viewers render them fine).

Remaining gaps:
- Footprint wrong building (see mismatch); random coursing, scissor trusses interior, bell (removed) not modelled

### Independent review (render3) — HELD (unchanged)
Cache text read; 4 photo pages + render2 viewed. Largest: windows huge blue slabs vs narrow sash (text 12x44in, photos small); dormers boxy; chimneys floating at ridge; stone plain; viewpoint aerial rear. Fixed: narrow basement/main sash, slimmer gable dormers, external full-height end/rear stone stacks, stone coursing bands, blind slit tower windows, AZ to entrance towers/steps. Render3 viewed vs NW + entrance photos: twin crenelated towers, steps, dormers, end stacks read. Remaining: 2733m2 Bair Center footprint vs ~430m2 commons - held=true unchanged; random coursing as bands only.
