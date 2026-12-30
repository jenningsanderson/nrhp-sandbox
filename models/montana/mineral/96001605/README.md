---
nrhp_ref: '96001605'
nrhp_refs_all:
- '96001605'
name: Thorn House
state: montana
county: Mineral
county_slug: mineral
city: Alberton
address: 140 2nd St.
gers_id: 85063c86-5e6e-4e97-9aad-1f891d317a7d
status: finished
publishable: true
held_reason: null
lon: -114.48267330000002
lat: 47.0050284
eave_height_m: 3.5
total_height_m: 6.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001605.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001605.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001605
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 18.3x8.2m rectangle fits porch+house+rear-addition length and gable-front
    width; front SE per photo caption (view looking northwest).
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96001605.py
model_file: models/montana/mineral/models-by-gers/85063c86-5e6e-4e97-9aad-1f891d317a7d.gltf
index: models/montana/mineral/index.yaml
anchor:
  lon: -114.48267330000002
  lat: 47.0050284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000033a7cb62e29e5cc0a63627e5a4804740a2afc513e69e5cc0937d46d8a6804740965d30b8e69e5cc06a1e7695a480474027553607e39e5cc07dd756a2a280474033a7cb62e29e5cc0a63627e5a4804740
  bbox:
  - -114.482832
  - 47.0049632
  - -114.4825675
  - 47.0050917
  index_anchor_offset_m: 15.41
---

# 96001605 — Thorn House

140 2nd St., Alberton, Mineral County, Montana.

Status **finished**. GERS `85063c86-5e6e-4e97-9aad-1f891d317a7d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001605.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 18.3x8.2m rectangle fits porch+house+rear-addition length and gable-front width; front SE per photo caption (view looking northwest).

## Gaps

- Historic open shed at rear is separate contributing building, not in matched footprint, not modelled; rafter tails simplified, transom lights as plain bands; 2 of 6 photo pages unreadable (BAD PAGE); chimney not in text, small stack in photo - inferred

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96001605 Thorn House — manual review (Tier B tranche 1/5)**

Verdict: **publishable**
GERS: 85063c86-5e6e-4e97-9aad-1f891d317a7d · Alberton, Mineral County · 140 2nd St.
Sources: nomination Text+Photos PDFs fetched cache-first 2026-12-27 into
`conflation/batch2/cache/96001605-Text.pdf` / `96001605-Photos.pdf` (sequential, 2s
pauses, no 429); pdftotext Section 7 read; photo pages pdftoppm-rendered and viewed.
Photo viewpoint compared: front (view looking NW) + side photos; 2 of 6 pages BAD PAGE.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001605.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001605.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/96001605
Script: `pipeline/manual/96001605.py` (bespoke; helpers copied/adapted from
90001204 pattern, no generic generator). Packet:
`models/montana/by-gers/85063c86-5e6e-4e97-9aad-1f891d317a7d/metadata.json` + `model.gltf` only.
Manifest not edited (coordinator).

Evidence:
- Text: 1.5-story Craftsman clapboard, gable-front, full-width hip-roof porch w/ lattice+steps, central door, large fixed windows, gable pair 1/1, shed dormer south, green asphalt roof, exposed rafters, concrete daylight basement, rear T1-11 addition
- Photos viewed: white gable-front house, porch across front, long side 4 windows, rear addition; 2 photo pages are BAD PAGE in scan

Footprint fit: Footprint 18.3x8.2m rectangle fits porch+house+rear-addition length and gable-front width; front SE per photo caption (view looking northwest).
Match: tier B, distance 5.1m, area 150m2, evidence ['5.1m', 'road match 2nd street north', 'address number near 104~140'].

Iterations (2; independent reviewer to add 3rd):
Render1: rear addition flat slab roof read as tray. Render2: low gable on rear addition + gable-triangle fix; front porch/gable pair/shed dormer read vs photo.
Renders: render1, render2 in this directory.
Note: shared render() is a painter's-algorithm preview; diagonal wall
triangles can cover openings in the PNG that are correctly placed in the
glTF (depth-buffered viewers render them fine).

Remaining gaps:
- Historic open shed at rear is separate contributing building, not in matched footprint, not modelled; rafter tails/transom lights simplified; 2 of 6 photo pages unreadable (BAD PAGE)

### Independent review (render3) — publishable (unchanged)
Cache text read; 6 photo pages (2 BAD PAGE) + render2 viewed. Largest: render2 side-on hid gable-front/porch; rear-addition roof above main eave; dormer flat-topped/boxy; side windows squat. Fixed: AZ to S/SE front+south dormer, lowered rear addition below main eave, shed-dormer slope, tall narrow side sash, transom bands over front fixed windows, lattice slats, slim brick chimney. Render3 viewed vs front/side photos. Remaining: rear open shed separate/not modelled; rafter tails simplified; chimney inferred from photo (not in text). Footprint 18.3x8.2m fits porch+house+addition - publishable.
