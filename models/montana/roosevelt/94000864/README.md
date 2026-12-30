---
nrhp_ref: '94000864'
nrhp_refs_all:
- '94000864'
name: Hale's Filling Station and Grocery
state: montana
county: Roosevelt
county_slug: roosevelt
city: Bainville
address: Lanark Townsite
gers_id: 6aad549b-bafa-40f2-b61a-6745188627fb
status: held
publishable: false
held_reason: 'Tier B sculpt: footprint 658m2 vs 12x16ft station+canopy; wrong/merged, held pending rematch.'
lon: null
lat: null
eave_height_m: 3.0
total_height_m: 5.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000864.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000864.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000864
quality:
  verdict: held
  held_reason: 'Tier B sculpt: footprint 658m2 vs 12x16ft station+canopy; wrong/merged, held pending rematch.'
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: **HELD** — Tier B sculpt: footprint 658m2 vs 12x16ft station+canopy;
    wrong/merged, held pending rematch.'
sculpt: sculpt.py
source_script: pipeline/manual/94000864.py
model_file: models/montana/roosevelt/models-by-gers/6aad549b-bafa-40f2-b61a-6745188627fb.gltf
index: models/montana/roosevelt/index.yaml
---

# 94000864 — Hale's Filling Station and Grocery

Lanark Townsite, Bainville, Roosevelt County, Montana.

Status **held** — held: Tier B sculpt: footprint 658m2 vs 12x16ft station+canopy; wrong/merged, held pending rematch.. GERS `6aad549b-bafa-40f2-b61a-6745188627fb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000864.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **HELD** — Tier B sculpt: footprint 658m2 vs 12x16ft station+canopy; wrong/merged, held pending rematch.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**94000864 Hale's Filling Station and Grocery — manual review (Tier B tranche 1/5)**

Verdict: **HELD** — Tier B sculpt: footprint 658m2 vs 12x16ft station+canopy; wrong/merged, held pending rematch.
GERS: 6aad549b-bafa-40f2-b61a-6745188627fb · Bainville, Roosevelt County · Lanark Townsite
Sources: nomination Text+Photos PDFs fetched cache-first 2026-12-27 into
`conflation/batch2/cache/94000864-Text.pdf` / `94000864-Photos.pdf` (sequential, 2s
pauses, no 429); pdftotext Section 7 read; photo pages pdftoppm-rendered and viewed.
Photo viewpoint compared: views S/SE/NE/SW/SSW.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000864.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000864.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/94000864
Script: `pipeline/manual/94000864.py` (bespoke; helpers copied/adapted from
90001204 pattern, no generic generator). Packet:
`models/montana/by-gers/6aad549b-bafa-40f2-b61a-6745188627fb/metadata.json` + `model.gltf` only.
Manifest not edited (coordinator).

Evidence:
- Text: brick domestic-style station, 12x16ft enclosure, perpendicular gable canopy on two brick box columns over pump island, return eave, metal roof, centre door flanked 3x3 windows (one boarded), rear door+chimney, clapboard privy SE, faces north
- Photos viewed: small brick station, big gable canopy on brick piers, privy beside, boarded window

Footprint fit: Footprint 658m2 vs 12x16ft enclosure+canopy (~35m2): clearly wrong/merged. Model at evidence scale north-facing; held pending rematch.
Match: tier B, distance 0m, area 658m2, evidence ['0m from footprint'].

Iterations (2; independent reviewer to add 3rd):
Render1: viewpoint hid canopy front. Render2: AZ to north-front view + gable fix; brick canopy columns, centre door, boarded window, privy read vs photos.
Renders: render1, render2 in this directory.
Note: shared render() is a painter's-algorithm preview; diagonal wall
triangles can cover openings in the PNG that are correctly placed in the
glTF (depth-buffered viewers render them fine).

Remaining gaps:
- Footprint wrong/merged (see mismatch); pump island/pumps not documented in text, not modelled; shingle pattern in front gable simplified

### Independent review (render3) — HELD (unchanged)
Cache text read; 10 photo pages + render2 viewed. Largest: front windows tall slabs vs documented 3x3ft square; brick saturated red; chimney oversize; privy flat roof/hidden; return eave missing. Fixed: square front windows, boarded planks, door light, pale brick + coursing bands, return eave + shingled front gable, slim capped rear chimney, sloped privy roof, AZ to N/NE front canopy. Render3 viewed vs photos #1/#2. Remaining: 658m2 footprint vs 12x16ft station - held=true unchanged; pump island/pumps undocumented, not modelled.
