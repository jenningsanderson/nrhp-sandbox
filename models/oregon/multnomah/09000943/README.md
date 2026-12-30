---
nrhp_ref: 09000943
nrhp_refs_all:
- 09000943
name: Keller, Edward H. and Bertha R., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3028 NE Alameda St.
gers_id: 0ad26c18-1e99-4555-bca1-3a1824f72f36
status: finished
publishable: true
held_reason: null
lon: -122.63486455555555
lat: 45.54963975555555
eave_height_m: 4.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000943.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000943.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000943
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/09000943.py
model_file: models/oregon/multnomah/models-by-gers/0ad26c18-1e99-4555-bca1-3a1824f72f36.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63486455555555
  lat: 45.54963975555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000480c4cb8a1a85ec00d2c91555bc646403b10a331a4a85ec00c827d2a5dc646407c139e2ba5a85ec043cfc18e5ac646402bb4bd27a0a85ec08ce953d856c64640d82ec8f19ea85ec0cccc71135ac646408aea083ba0a85ec066d3b6065bc64640721b6899a0a85ec09010e50b5ac646401ebbb0daa1a85ec019da4af95ac64640480c4cb8a1a85ec00d2c91555bc64640
  bbox:
  - -122.6350812
  - 45.5495253
  - -122.6347012
  - 45.5497182
  index_anchor_offset_m: 7.95
---

# 09000943 — Keller, Edward H. and Bertha R., House

3028 NE Alameda St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0ad26c18-1e99-4555-bca1-3a1824f72f36`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09000943.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- Substitute/text-only source labelled in evidence/materials; not nomination-photo reviewed

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Keller, Edward H. and Bertha R., House (09000943) — Portland**

- Verdict: **publishable**
- Source: Nomination Text PDF with embedded photos viewed (Photos PDF not digitized/placeholder)
- Evidence: 2st English Cottage stucco 90ft wide steep hip low rolled thatch eaves eyebrow dormers casements, NE front arched porch stucco columns, stucco chimney, W front gable E garage wing; photos embedded in Text PDF
- Model: 2 modelled floors, eave 4.8 m, total 9.3 m, hip roof, principal-facade azimuth 45°
- Root: Overture footprint/GERS `0ad26c18-1e99-4555-bca1-3a1824f72f36`, footprint area 277 m², queue height 9.3 m / floors 2, match score 79.2 (medium), NRHP point distance 2.4 m
- Bespoke features: porch_front(b,FRONT,0.3,1.9,3.0,2); chimneys(b,1,TOTAL); bay_front(b,FRONT,2,EAVE,0.15,2.8)
- Render1 → render2: Render1 eyebrow dormers rendered as white triangles; removed rather than misrepresent, rolled-eave hip retained.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/09000943.py`, render1, render2, `models/oregon/by-gers/0ad26c18-1e99-4555-bca1-3a1824f72f36/model.gltf`, `models/oregon/by-gers/0ad26c18-1e99-4555-bca1-3a1824f72f36/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and embedded nomination photos in Text PDF viewed; render2 compared side-by-side.
Largest discrepancy fix: steep low-sweeping hip raised (TOTAL 9.3->11.0), eyebrow dormers + arched NE porch + tall stucco chimney per embedded photos/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
