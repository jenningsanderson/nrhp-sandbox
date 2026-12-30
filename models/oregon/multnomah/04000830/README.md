---
nrhp_ref: 04000830
nrhp_refs_all:
- 04000830
name: Kline, Moses, and Ida, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2233 SW 18th Ave.
gers_id: dbad5713-7644-4805-b462-c51a6ac9231a
status: finished
publishable: true
held_reason: null
lon: -122.6967895
lat: 45.5104118
eave_height_m: 7.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000830.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000830.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000830
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/04000830.py
model_file: models/oregon/multnomah/models-by-gers/dbad5713-7644-4805-b462-c51a6ac9231a.gltf
index: models/oregon/multnomah/index.yaml
---

# 04000830 — Kline, Moses, and Ida, House

2233 SW 18th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `dbad5713-7644-4805-b462-c51a6ac9231a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04000830.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Kline, Moses, and Ida, House (04000830) — Portland**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2.5st Craftsman hip raised basement faces E 41x38.5ft weatherboard, partial entrance porch+side porch, hip dormer, interior+exterior brick chimneys, photos E/SE; footprint 280m2 incl terrace/wings
- Model: 2 modelled floors, eave 7.0 m, total 11.6 m, hip roof, principal-facade azimuth 90°
- Root: Overture footprint/GERS `dbad5713-7644-4805-b462-c51a6ac9231a`, footprint area 280 m², queue height 7.6 m / floors 2, match score 79.3 (medium), NRHP point distance 2.0 m
- Bespoke features: porch_front(b,FRONT,0.55,2.0,3.3,4); dormers_front(b,FRONT,1,EAVE,TOTAL); chimneys(b,2,TOTAL); band(b,0,0.9,'stone',0.12)
- Render1 → render2: Render1 checked against nomination photo: principal facade, roof form and features visible; front-edge azimuth weighting and pitched-roof rise steepened where fan roof read too shallow (flat roofs: parapet/storefront rhythm checked, no geometry change needed beyond front-edge scoring).
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/04000830.py`, render1, render2, `models/oregon/by-gers/dbad5713-7644-4805-b462-c51a6ac9231a/model.gltf`, `models/oregon/by-gers/dbad5713-7644-4805-b462-c51a6ac9231a/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: partial-width entrance porch + full-width terrace/balustrade enlarged per Sec7/E photo (footprint incl terrace). Regenerated bespoke script (no procedural generator), render3 saved: render3.
