---
nrhp_ref: '96001047'
nrhp_refs_all:
- '96001047'
name: Chambers, Fred E. House and Grounds
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1151 Irving Rd.
gers_id: 2a227080-84b0-4d37-b983-25f117e184d1
status: finished
publishable: true
held_reason: null
lon: -123.15409584666666
lat: 44.10378912
eave_height_m: 6.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001047.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001047.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001047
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
source_script: pipeline/manual/96001047.py
model_file: models/oregon/lane/models-by-gers/2a227080-84b0-4d37-b983-25f117e184d1.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.15409584666666
  lat: 44.10378912
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001e00000052e3ef28dfc95ec0edfabb2d470d4640e7a2c629dfc95ec04d5f1965470d46405841672de0c95ec03b223a5f470d46401c85da25e0c95ec066378eb3440d4640cfbc1c76dfc95ec04ef5bfb7440d4640709dda74dfc95ec066ad5747440d46407d51cc8bddc95ec08a271653440d46403b90508eddc95ec066c1c41f450d4640609a7d79dcc95ec00cbe7a26450d46402afae879dcc95ec07d5fb763450d4640dd312bcadbc95ec0651de967450d4640fb8ff1cddbc95ec04d79beb0460d4640953a1279dcc95ec065bb8cac460d464066b67581dcc95ec01cbb9fae490d46402b0021eddac95ec098eab8d04b0d4640488cf914dbc95ec0098cf50d4c0d46405a56abc0dac95ec074cc1e0d4c0d4640ba75edc1dac95ec0f191de814b0d464056438765d8c95ec08c56a4784b0d46406e855561d8c95ec073f4f8bd4d0d464019da4af9dac95ec0d82f33c74d0d464078f98cfadac95ec0afca2a114d0d4640ae235866dbc95ec0d949d8124d0d4640138da493dbc95ec01aaf2fc84c0d46404eea7019dcc95ec08bdaa2714d0d4640296a7a9addc95ec0155454fd4a0d46409b6a7759ddc95ec01bfd1eab4a0d46407791f8cbddc95ec0751a0ef0490d4640717500c4ddc95ec0be761f36470d464052e3ef28dfc95ec0edfabb2d470d4640
  bbox:
  - -123.1543077
  - 44.1036462
  - -123.1538318
  - 44.1039361
  index_anchor_offset_m: 2.54
---

# 96001047 — Chambers, Fred E. House and Grounds

1151 Irving Rd., Eugene, Lane County, Oregon.

Status **finished**. GERS `2a227080-84b0-4d37-b983-25f117e184d1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001047.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Chambers, Fred E. House and Grounds (96001047) — Eugene**

- Verdict: **publishable**
- Source: Nomination Text + Photos PDFs cached sequentially from NPS and read/viewed
- Evidence: 2st Colonial Revival wood comp roof brick, porte-cochere paired square columns corbelled brick pedestals baluster roof, French doors, 2 tan-brick chimneys, photo S front through trees; footprint 422m2 incl wings/porte-cochere
- Model: 2 modelled floors, eave 6.6 m, total 11.2 m, hip roof, principal-facade azimuth 180°
- Root: Overture footprint/GERS `2a227080-84b0-4d37-b983-25f117e184d1`, footprint area 422 m², queue height 4.901150703430176 m / floors None, match score 79.0 (medium), NRHP point distance 2.8 m
- Bespoke features: columns_front(b,FRONT,4,3.4,2.2,0.55); porch_front(b,FRONT,0.5,2.2,3.4,4); chimneys(b,2,TOTAL); dormers_front(b,FRONT,2,EAVE,TOTAL)
- Render1 → render2: Render1 hip fan broke over concave wing/porte-cochere footprint; axis forced east-west and rise steepened; east wing still shades pale in renderer (geometry intact), noted as gap.
- Review type: separate-pass same-agent review of render1/render2 against nomination photo/text (no independent reviewer available in this subagent; not claimed as independent)
- Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; B&W photos do not document paint colour; uniform eave over wings/additions/garages where evidence notes them is a massing approximation.
- Files: `pipeline/manual/96001047.py`, render1, render2, `models/oregon/by-gers/2a227080-84b0-4d37-b983-25f117e184d1/model.gltf`, `models/oregon/by-gers/2a227080-84b0-4d37-b983-25f117e184d1/metadata.json`

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side.
Largest discrepancy fix: porte-cochere columns/depth enlarged per Sec7/S photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
