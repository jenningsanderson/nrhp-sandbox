---
nrhp_ref: '87001244'
nrhp_refs_all:
- '87001244'
name: Methodist Episcopal Church and Parsonage
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: 220 W. Broadway
gers_id: 2fac5921-9178-4029-b227-bba260437af8
status: finished
publishable: true
held_reason: null
lon: -108.91680647199996
lat: 45.29569433000006
eave_height_m: 5.2
total_height_m: 14.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001244
quality:
  verdict: legacy-review-publishable
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Legacy review verdict publishable in judge_summary; sculpting package verdict UNJUDGED (no JUDGE.md, no rubric scores). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 14.5x26.9m/377m2 fits church (south) + 1947 parish hall (rear north);
    parsonage separate and unmatched.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001244.py
model_file: models/montana/carbon/models-by-gers/2fac5921-9178-4029-b227-bba260437af8.gltf
index: models/montana/carbon/index.yaml
---

# 87001244 — Methodist Episcopal Church and Parsonage

220 W. Broadway, Bridger, Carbon County, Montana.

Status **finished**. GERS `2fac5921-9178-4029-b227-bba260437af8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001244.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 14.5x26.9m/377m2 fits church (south) + 1947 parish hall (rear north); parsonage separate and unmatched.

## Gaps

- Parsonage (2nd contributing building, 896sqft enclosed-porch house) not in matched footprint, not modelled - complex flagged, matched building only; tower exact corner inferred from photos/footprint notch; ramp rail approximated level

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001244 Methodist Episcopal Church and Parsonage — manual review (Tier B tranche 1/5)**

Verdict: **publishable**
GERS: 2fac5921-9178-4029-b227-bba260437af8 · Bridger, Carbon County · 220 W. Broadway
Sources: nomination Text+Photos PDFs fetched cache-first 2026-12-27 into
`conflation/batch2/cache/87001244-Text.pdf` / `87001244-Photos.pdf` (sequential, 2s
pauses, no 429); pdftotext Section 7 read; photo pages pdftoppm-rendered and viewed.
Photo viewpoint compared: SE / looking NE / looking S church + parsonage looking south.
URLs: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001244.pdf · https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001244.pdf · https://npgallery.nps.gov/AssetDetail/NRIS/87001244
Script: `pipeline/manual/87001244.py` (bespoke; helpers copied/adapted from
90001204 pattern, no generic generator). Packet:
`models/montana/by-gers/2fac5921-9178-4029-b227-bba260437af8/metadata.json` + `model.gltf` only.
Manifest not edited (coordinator).

Evidence:
- Text: cross-gable wood church, tall bell tower at ell juncture, 1947 rear parish hall, novelty siding, scalloped/diamond gable shingles, triplet tall 1/1 gable ends centre stained, green asphalt roofs, high concrete foundation, ramp west, hall 6/6 bands
- Photos viewed: white church spired tower cross gables, long parish hall; parsonage separate photo

Footprint fit: Footprint 14.5x26.9m/377m2 fits church (south) + 1947 parish hall (rear north); parsonage separate and unmatched.
Match: tier B, distance 11.7m, area 377m2, evidence ['11.7m', 'road match west broadway avenue', 'address number 222~220'].

Iterations (2; independent reviewer to add 3rd):
Render1: viewpoint NE hid front, tower spire detached by gable bug. Render2: AZ to SW/front + gable fix; tower, cross gables, parish hall band windows read vs photos.
Renders: render1, render2 in this directory.
Note: shared render() is a painter's-algorithm preview; diagonal wall
triangles can cover openings in the PNG that are correctly placed in the
glTF (depth-buffered viewers render them fine).

Remaining gaps:
- Parsonage (2nd contributing building, 896sqft enclosed-porch house) not in matched footprint, not modelled - complex flagged, matched building only; tower exact corner inferred from photos/footprint notch; ramp simplified

### Independent review (render3) — publishable (unchanged)
Cache text read; 8 photo pages + render2 viewed. Largest: spire short vs photos; east triplet offset from transept gable centre; hall windows tall singles vs paired 6/6 bands; ramp floating slab; viewpoint cropped. Fixed: taller tower/belfry band/steep spire/finial, east triplet centred on transept (-6.2), paired hall band windows, sloped west ramp with posts/rail, gable shingle panels, AZ to S/SE. Render3 viewed vs SE/NE/S photos: tower, cross gables, triplet, hall read. Remaining: parsonage separate contributing building not in footprint/not modelled (complex flagged); tower corner inferred. Footprint fits church+parish hall - publishable.
