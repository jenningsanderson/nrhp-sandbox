---
nrhp_ref: '00001524'
nrhp_refs_all:
- '00001524'
name: Glover Cabin
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: Washoe Park
gers_id: dbb0cd5a-2a01-4e70-a27b-920ba52aec87
status: held
publishable: false
held_reason: 'Tier B sculpt: footprint 305m2 vs single-pen log cabin; wrong/merged, held pending rematch.'
lon: null
lat: null
eave_height_m: 2.7
total_height_m: 4.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001524.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001524.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001524
quality:
  verdict: legacy-review-held
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Legacy review verdict HELD recorded in judge_summary; no rubric scores and no JUDGE.md, so sculpting package verdict is UNJUDGED. Status field is separate.'
  held_reason: 'Tier B sculpt: footprint 305m2 vs single-pen log cabin; wrong/merged, held pending rematch.'
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: **HELD** — Tier B sculpt: footprint 305m2 vs single-pen log
    cabin; wrong/merged, held pending rematch.'
sculpt: sculpt.py
source_script: pipeline/manual/00001524.py
model_file: models/montana/deer_lodge/models-by-gers/dbb0cd5a-2a01-4e70-a27b-920ba52aec87.gltf
index: models/montana/deer_lodge/index.yaml
---

# 00001524 — Glover Cabin

Washoe Park, Anaconda, Deer Lodge County, Montana.

Status **held** — held: Tier B sculpt: footprint 305m2 vs single-pen log cabin; wrong/merged, held pending rematch.. GERS `dbb0cd5a-2a01-4e70-a27b-920ba52aec87`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001524.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **HELD** — Tier B sculpt: footprint 305m2 vs single-pen log cabin; wrong/merged, held pending rematch.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00001524 Glover Cabin — manual review (Tier B tranche 1/5)**

Verdict: **HELD** — Tier B sculpt: footprint 305m2 vs single-pen log cabin; wrong/merged, held pending rematch.
GERS: dbb0cd5a-2a01-4e70-a27b-920ba52aec87 · Anaconda, Deer Lodge County · Washoe Park
Sources: nomination Text+Photos PDFs fetched cache-first 2026-12-27 into
`conflation/batch2/cache/00001524-Text.pdf` / `00001524-Photos.pdf` (sequential, 2s
pauses, no 429); pdftotext Section 7 read; photo pages pdftoppm-rendered and viewed.
Photo viewpoint compared: Photo #1 SE view, Photo #2 south/east elevations.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001524.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001524.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/00001524
Script: `pipeline/manual/00001524.py` (bespoke; helpers copied/adapted from
90001204 pattern, no generic generator). Packet:
`models/montana/by-gers/dbb0cd5a-2a01-4e70-a27b-920ba52aec87/metadata.json` + `model.gltf` only.
Manifest not edited (coordinator).

Evidence:
- Text: 1-story single-pen saddle-notched hewn-log cabin, wood shingle gable, no foundation, chimney removed, north door gabled entry, south door flanked two 6/6, east 6/6, west 6-light fixed
- Photos viewed: low long log cabin, shallow shingled gable, sparse openings

Footprint fit: Footprint 305m2 complex polygon vs single-pen log cabin (photo ~11x5m): clearly wrong/merged park building. Model at evidence scale E-W rooted; held pending rematch.
Match: tier B, distance 16.1m, area 305m2, evidence ['16.1m', 'road match washoe park road'].

Iterations (2; independent reviewer to add 3rd):
Render1: gable-end stray triangles. Render2: gable fix; low log cabin, south door flanked windows, east window read vs photo.
Renders: render1, render2 in this directory.
Note: shared render() is a painter's-algorithm preview; diagonal wall
triangles can cover openings in the PNG that are correctly placed in the
glTF (depth-buffered viewers render them fine).

Remaining gaps:
- Footprint wrong/merged (see mismatch); cabin length estimated from photo proportions (no dims in text); chinking/notches simplified

### Independent review (render3) — HELD (unchanged)
Cache text read; 4 photo pages + render2 viewed. Largest: roof too steep/tall vs shallow shingled gable; vent read as chimney (text: chimney removed); windows oversize plain; chinking invisible. Fixed: ridge 4.15->3.82m, wider overhang, slim twin vent pipes, smaller 6/6 windows with muntin crosses, pale chinking stripes, AZ SE (south+east, photo #2). Render3 viewed. Remaining: 305m2 footprint vs single-pen cabin - held=true unchanged; length from photo proportions; saddle notches simplified.
