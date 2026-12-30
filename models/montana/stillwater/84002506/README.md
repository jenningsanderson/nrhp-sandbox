---
nrhp_ref: '84002506'
nrhp_refs_all:
- '84002506'
name: Hovda, Oliver H., House
state: montana
county: Stillwater
county_slug: stillwater
city: Absarokee
address: N. Woodward St.
gers_id: cc71b80d-7e78-4b19-94f3-12eafefbe879
status: held
publishable: false
held_reason: 'Tier B sculpt: footprint 21m elongated L vs basically-square house+small kitchen; merged/oversize,
  held from manifest/map pending rematch.'
lon: null
lat: null
eave_height_m: 6.0
total_height_m: 9.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002506.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002506.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002506
quality:
  verdict: held
  held_reason: 'Tier B sculpt: footprint 21m elongated L vs basically-square house+small kitchen; merged/oversize,
    held from manifest/map pending rematch.'
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: **HELD** — Tier B sculpt: footprint 21m elongated L vs basically-square
    house+small kitchen; merged/oversize, held from manifest/map pending rematch.'
sculpt: sculpt.py
source_script: pipeline/manual/84002506.py
model_file: models/montana/stillwater/models-by-gers/cc71b80d-7e78-4b19-94f3-12eafefbe879.gltf
index: models/montana/stillwater/index.yaml
---

# 84002506 — Hovda, Oliver H., House

N. Woodward St., Absarokee, Stillwater County, Montana.

Status **held** — held: Tier B sculpt: footprint 21m elongated L vs basically-square house+small kitchen; merged/oversize, held from manifest/map pending rematch.. GERS `cc71b80d-7e78-4b19-94f3-12eafefbe879`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002506.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **HELD** — Tier B sculpt: footprint 21m elongated L vs basically-square house+small kitchen; merged/oversize, held from manifest/map pending rematch.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002506 Hovda, Oliver H., House — manual review (Tier B tranche 1/5)**

Verdict: **HELD** — Tier B sculpt: footprint 21m elongated L vs basically-square house+small kitchen; merged/oversize, held from manifest/map pending rematch.
GERS: cc71b80d-7e78-4b19-94f3-12eafefbe879 · Absarokee, Stillwater County · N. Woodward St.
Sources: nomination Text+Photos PDFs fetched cache-first 2026-12-27 into
`conflation/batch2/cache/84002506-Text.pdf` / `84002506-Photos.pdf` (sequential, 2s
pauses, no 429); pdftotext Section 7 read; photo pages pdftoppm-rendered and viewed.
Photo viewpoint compared: 1983 + 1921 exterior photos.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002506.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002506.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/84002506
Script: `pipeline/manual/84002506.py` (bespoke; helpers copied/adapted from
90001204 pattern, no generic generator). Packet:
`models/montana/by-gers/cc71b80d-7e78-4b19-94f3-12eafefbe879/metadata.json` + `model.gltf` only.
Manifest not edited (coordinator).

Evidence:
- Text: 2-story basically-square frame, cross-axial gable, rear 1-story kitchen, soft yellow/white trim originally, granite foundation, Doric wrap porch W+S, SW corner entry pediment, tripart+half-circle west gable, south fanlight, centre chimney
- Photos viewed (1983, 1921): white cross-gabled house, wrap porch with columns, steep dark roofs, corner entry

Footprint fit: Footprint 21.0x8.3m elongated L (136m2) vs basically square house + small rear kitchen projection: clearly merged/oversize length. Model sculpted at evidence scale axis-rooted in SE block; held pending rematch.
Match: tier B, distance 2.3m, area 136m2, evidence ['2.3m from footprint'].

Iterations (2; independent reviewer to add 3rd):
Render1: gable-end triangles misplaced (stray geometry), porch hard to read. Render2: fixed gable triangle coordinates in copied helper; cross-gable, wrap porch columns, tripart/fanlight read vs photo.
Renders: render1, render2 in this directory.
Note: shared render() is a painter's-algorithm preview; diagonal wall
triangles can cover openings in the PNG that are correctly placed in the
glTF (depth-buffered viewers render them fine).

Remaining gaps:
- Footprint merged/elongated (see mismatch); porch garland relief, return eaves simplified; current siding colour not documented (original yellow used, labelled)

### Independent review (render3) — HELD (unchanged)
Cache text read; 14 photo pages + render2 viewed. Largest: render2 viewpoint hid the wrap porch; porch roofs were flat slabs; chimney wall-coloured. Fixed: sloped shed porch roofs, raised deck, balustrade rails, corner-entry steps, brick chimney, AZ to W/SW photo viewpoint. Render3 viewed vs 1983/1921 photos: west tripart+half-circle gable, wrap porch columns/rails, corner pediment read. Remaining: footprint merged/elongated (21m L vs basically-square house) - held=true unchanged; garland/return eaves simplified; pale-yellow original siding vs white 1983 photo labelled.
