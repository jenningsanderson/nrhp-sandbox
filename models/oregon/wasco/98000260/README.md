---
nrhp_ref: '98000260'
nrhp_refs_all:
- '98000260'
name: First Wasco County Courthouse
state: oregon
county: Wasco
county_slug: wasco
city: The Dallas
address: 410 W. Second Pl.
gers_id: 2516f6fa-d23d-4fb2-b7ec-b22555254dbc
status: held
publishable: false
held_reason: 'Footprint oversize/contradicted: 11.4x11.4m square (130m2) vs nomination 25x33ft + 7ft porch
  (~92m2); rematch/re-digitize footprint before publishing as sited. Model sculpted at true text dimensions.'
lon: null
lat: null
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000260.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000260.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000260
quality:
  verdict: held
  held_reason: 'Footprint oversize/contradicted: 11.4x11.4m square (130m2) vs nomination 25x33ft + 7ft
    porch (~92m2); rematch/re-digitize footprint before publishing as sited. Model sculpted at true text
    dimensions.'
  iterations: null
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98000260.py
model_file: models/oregon/wasco/models-by-gers/2516f6fa-d23d-4fb2-b7ec-b22555254dbc.gltf
index: models/oregon/wasco/index.yaml
---

# 98000260 — First Wasco County Courthouse

410 W. Second Pl., The Dallas, Wasco County, Oregon.

Status **held** — held: Footprint oversize/contradicted: 11.4x11.4m square (130m2) vs nomination 25x33ft + 7ft porch (~92m2); rematch/re-digitize footprint before publishing as sited. Model sculpted at true text dimensions.. GERS `2516f6fa-d23d-4fb2-b7ec-b22555254dbc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000260.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98000260 First Wasco County Courthouse — manual review (Oregon tranche 1, sculpt 4/5)**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially to
`conflation/oregon/cache/98000260-Text.pdf` / `98000260-Photos.pdf`, text read
(pdftotext), photo pages rendered and viewed. Bespoke script
`pipeline/manual/98000260.py` via `_oregon_builder.py` + `_or4_helpers.py`,
rooted in Overture footprint/GERS `2516f6fa-d23d-4fb2-b7ec-b22555254dbc`. No generic generator, no photo textures.

View compared: front 3-bay porch view. Matched: white end-gable 25x33ft, 3 bays, full-width 7ft porch 4 posts.

### Iteration 1 -> 2
porch posts thickened. Renders: render1, render2 (render2 viewed
against nomination photos; painter-sort diagonal shading on flat slabs is
render-only, glTF is double-sided).

### Remaining gaps / flags
HELD: footprint 11.4x11.4m square contradicts text dims; sculpted true dims, held flag in metadata. Evidence, footprint mismatch and provenance in packet
`models/oregon/by-gers/2516f6fa-d23d-4fb2-b7ec-b22555254dbc/metadata.json` (iterations=2, held=true + heldReason).

### Independent review (render3) — HELD (unchanged)
Reviewer did not sculpt. Cache nomination Text read (pdftotext) + Photos pages rendered/viewed + render2 viewed. Largest: 6/6 windows oversize plain; chimney white (wall colour) vs brick flue text; porch posts heavy; roof overhang large. Fixed: windows 1.0->0.85m with muntin crosses, brick chimney, posts 0.30->0.22m, overhang 0.4->0.25m. Render3 viewed vs photo (white end-gable, 3 bays, full-width porch). HELD unchanged: 11.4x11.4m square footprint contradicts 25x33ft+7ft porch; held=true+heldReason in metadata, do not publish as sited.
Metadata iterations=3, renders render1-3.
