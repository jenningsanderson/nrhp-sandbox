---
nrhp_ref: '91000217'
nrhp_refs_all:
- '91000217'
name: Quaw, Thomas, House
state: montana
county: Gallatin
county_slug: gallatin
city: Belgrade
address: 5 Central Ave.
gers_id: ed3367dc-1e6f-42da-ab9c-22197069d8cc
status: held
publishable: false
held_reason: 'Tier B sculpt: 271m2 rectangle, 16.5m off, address-number mismatch vs irregular Queen Anne;
  held pending rematch.'
lon: null
lat: null
eave_height_m: 6.3
total_height_m: 10.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000217.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000217.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000217
quality:
  verdict: legacy-review-held
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Legacy review verdict HELD recorded in judge_summary; no rubric scores and no JUDGE.md, so sculpting package verdict is UNJUDGED. Status field is separate.'
  held_reason: 'Tier B sculpt: 271m2 rectangle, 16.5m off, address-number mismatch vs irregular Queen
    Anne; held pending rematch.'
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: **HELD** — Tier B sculpt: 271m2 rectangle, 16.5m off, address-number
    mismatch vs irregular Queen Anne; held pending rematch.'
sculpt: sculpt.py
source_script: pipeline/manual/91000217.py
model_file: models/montana/gallatin/models-by-gers/ed3367dc-1e6f-42da-ab9c-22197069d8cc.gltf
index: models/montana/gallatin/index.yaml
---

# 91000217 — Quaw, Thomas, House

5 Central Ave., Belgrade, Gallatin County, Montana.

Status **held** — held: Tier B sculpt: 271m2 rectangle, 16.5m off, address-number mismatch vs irregular Queen Anne; held pending rematch.. GERS `ed3367dc-1e6f-42da-ab9c-22197069d8cc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000217.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **HELD** — Tier B sculpt: 271m2 rectangle, 16.5m off, address-number mismatch vs irregular Queen Anne; held pending rematch.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000217 Quaw, Thomas, House — manual review (Tier B tranche 1/5)**

Verdict: **HELD** — Tier B sculpt: 271m2 rectangle, 16.5m off, address-number mismatch vs irregular Queen Anne; held pending rematch.
GERS: ed3367dc-1e6f-42da-ab9c-22197069d8cc · Belgrade, Gallatin County · 5 Central Ave.
Sources: nomination Text+Photos PDFs fetched cache-first 2026-12-27 into
`conflation/batch2/cache/91000217-Text.pdf` / `91000217-Photos.pdf` (sequential, 2s
pauses, no 429); pdftotext Section 7 read; photo pages pdftoppm-rendered and viewed.
Photo viewpoint compared: NE/E/SE/NW/SW elevations.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000217.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000217.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/91000217
Script: `pipeline/manual/91000217.py` (bespoke; helpers copied/adapted from
90001204 pattern, no generic generator). Packet:
`models/montana/by-gers/ed3367dc-1e6f-42da-ab9c-22197069d8cc/metadata.json` + `model.gltf` only.
Manifest not edited (coordinator).

Evidence:
- Text: 2.5-story Queen Anne, lap 1st/shingle 2nd skirting, central pyramidal roof+gables each side, metal cap/balls, NE 2-story pavilion porch+balcony, SE shed-ell formal entrance, SW main gable+bay, stained-glass upper lights, 2 chimneys
- Photos viewed NE/E/SE/NW/SW: tall cross-gabled shingled house, pavilion porch, steep roofs, chimneys

Footprint fit: Footprint perfect 19.7x13.7m/271m2 rectangle 16.5m from point, address 91 vs 5 Central Ave, vs irregular-massed house with ~4-bay facades: oversize/likely wrong. Model at evidence scale axis-rooted; held pending rematch.
Match: tier B, distance 16.5m, area 271m2, evidence ['16.5m', 'road match east central avenue'].

Iterations (2; independent reviewer to add 3rd):
Render1: stray gable triangles, pavilion side hidden. Render2: gable fix + AZ change; pyramidal/cross-gable massing, shingle upper story, paired gable windows read vs photos.
Renders: render1, render2 in this directory.
Note: shared render() is a painter's-algorithm preview; diagonal wall
triangles can cover openings in the PNG that are correctly placed in the
glTF (depth-buffered viewers render them fine).

Remaining gaps:
- Footprint oversize rectangle (see mismatch); Eastlake spindlework, stained glass, scalloped metalwork simplified; house dims not in text, scale from photo bay rhythm

### Independent review (render3) — HELD (unchanged)
Cache text read; 10 photo pages + render2 viewed. Largest: render2 SW hid NE pavilion porch; central pyramid shallow; shingle/lap contrast weak; chimneys wall-coloured; SW bay missing. Fixed: AZ to NE pavilion elevation, steeper pyramid/gables, dark shingle upper story vs pale lap, brick corbelled chimneys, metal cap/balls, balcony balusters/deck, SW square bay, stained upper-light bands. Render3 viewed vs NE/E/SE/NW/SW photos. Remaining: 271m2 rectangle 16.5m off + address mismatch - held=true unchanged; Eastlake spindlework/scalloped metalwork simplified; dims from photo bay rhythm.
