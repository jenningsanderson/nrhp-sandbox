---
nrhp_ref: '90000839'
nrhp_refs_all:
- '90000839'
name: Ducey, Elizabeth, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2773 NW. Westover Rd.
gers_id: 2a876780-ead0-4dd1-a0f3-55f22163b447
status: finished
publishable: true
held_reason: null
lon: -122.70754932272729
lat: 45.53077893636364
eave_height_m: 5.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000839.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000839.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000839
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held (demoted in independent review) | Verdict: held independentReviewNote:
    same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/90000839.py
model_file: models/oregon/multnomah/models-by-gers/2a876780-ead0-4dd1-a0f3-55f22163b447.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70754932272729
  lat: 45.53077893636364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000016000000b1f3db7c48ad5ec0136ee81cf2c346401c4b0e8e48ad5ec007921c55f2c34640dbe5b6d848ad5ec0a2e018b8f2c34640348a405049ad5ec0313fdc7af2c34640e0a2ee5e49ad5ec084e11236f2c346405d4e098849ad5ec0c0cbb161f2c3464051e56a1a4aad5ec05bf2d313f1c34640d4ac7d4b4aad5ec096dc723ff1c34640bc500a044bad5ec0203c7f7fefc34640e101afe048ad5ec0690822e6edc34640229518ba48ad5ec039e0a936eec3464023c6c61748ad5ec0a4c4aeededc34640b2248ada47ad5ec0d32ea699eec346403b9567b947ad5ec09844076eeec346408e7cb9aa47ad5ec044a2d0b2eec34640b8e45d9a47ad5ec0b6e7e8a7eec34640713898f246ad5ec0debc827ef0c34640ac0b2e0c47ad5ec0ccdbc7c0f0c346407066aa1647ad5ec0fc17ad48f1c346402f01536147ad5ec0252191b6f1c346407035fcb847ad5ec09033a891f1c34640b1f3db7c48ad5ec0136ee81cf2c34640
  bbox:
  - -122.7077036
  - 45.5306976
  - -122.7074553
  - 45.5308447
  index_anchor_offset_m: 2.18
---

# 90000839 — Ducey, Elizabeth, House

2773 NW. Westover Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2a876780-ead0-4dd1-a0f3-55f22163b447`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000839.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- Main lobe delineated in articulated polygon; rear towers simplified
- Garage notch low volume inferred

## Judge / review summary

Review verdicts: Verdict: Held (demoted in independent review) | Verdict: held independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000839 — Ducey, Elizabeth, House, Portland**

Verdict: Held (demoted in independent review)
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: English Cottage stucco 28x42ft steep hip to 1st ceiling, large front gable, garage notch low hip, brick chimney, small dormers, rear octagonal towers; photo west/side
Model: eave 5.6 m, total 9.0 m, floors 2, roof hip, front azimuth 270, GERS 2a876780-ead0-4dd1-a0f3-55f22163b447, footprint area 193 m2, queue height 6.1, queue floors 2, score 78.2. Bespoke features: dormers_front(b,FRONT,2,EAVE,TOTAL); bay_front(b,FRONT,1,EAVE,0.5,2.8); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/90000839.py; models/oregon/by-gers/2a876780-ead0-4dd1-a0f3-55f22163b447/model.gltf + metadata.json; render1, render2, 90000839-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: DEMOTED publishable->held: footprint 193m2/19x16m vs Sec7 28x42ft (109m2) rectangle, oversize/merged; front gable pediment added to held model. Regenerated bespoke script (no procedural generator), render3 saved: render3.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/90000839-*.pdf).

Evidence: English Cottage stucco 28x42ft, steep hip to 1st ceiling, large front gable, garage notch low hip, brick chimney, small dormers, rear octagonal towers; photo west
Decision: Match: Old 2a876780 contains 2773 NW Westover, articulated 193m2 vs 109m2 house+garage/towers; delineated main rotated lobe + SE garage low, neighbours 2763/2785 Westover rejected
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 3.0} mean 3.2. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS 2a876780-ead0-4dd1-a0f3-55f22163b447 models/oregon/multnomah/models-by-gers/2a876780-ead0-4dd1-a0f3-55f22163b447.gltf bytes=70271 sha256=1ba044d441fe2a727e8610194914c247adcde83f1aab0bc829f802e8139095b2
Gaps: Main lobe delineated in articulated polygon; rear towers simplified; Garage notch low volume inferred
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
