---
nrhp_ref: 08000858
name: Bryner, Albert and Mariah, House
state: utah
county: carbon
city: Price
address: 68 S. 100 E.
gers_id: 9a9ce427-3072-4873-a9a3-42a426ca4032
overture_version: 1
status: held
lon: -110.8096379875
lat: 39.6003663625
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000858.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000858.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000858
anchor:
  lon: -110.8096379875
  lat: 39.6003663625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000668286a3d0b35bc049d74cbed9cc43407dc4549fd0b35bc04f948444dacc434029d7ca3ad2b35bc01f10e84cdacc43401195fc3ed2b35bc0fc6d4f90d8cc43407c7665bcd2b35bc0382adc97d8cc43402f9402c1d2b35bc0c860c5a9d6cc43406d4892d6ceb35bc02769fe98d6cc43409ccc2ececeb35bc0795be9b5d9cc4340668286a3d0b35bc049d74cbed9cc4340
  bbox:
  - -110.8097384
  - 39.600299
  - -110.8094974
  - 39.600412
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 08000858 — Bryner, Albert and Mariah, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

1892 two-story Victorian Eclectic brick (painted salmon-pink) L-shaped cross-wing house, pebble-concrete foundation, cedar-shake roof, two-story octagonal bay on east elevation, segmental-arched brick window hoods, 2/2 double-hung windows, porches east and south, south elevation five bays under gable parallel to 200 South, one-story brick lean-to NW corner. Photos PDF not digitized (placeholder PNG); text-judged.

## Match decision

REASSIGNED: top d2be96d3 (418.7 m2, 31.6x13.3 m plain rectangle, score 37.0) rejected as oversize/non-L-shaped for this house; chosen 9a9ce427 (220.1 m2, 8.7 m, score 31.3) irregular L/notched outline converging with cross-wing plan. Identity held pending verification.
Anchor = footprint ring vertex-mean (-110.8096379875, 39.6003663625), never the NRHP
point [-110.809467886, 39.60022724700008]. Footprint 220.1 m2, dist 8.7 m,
score 31.3, sources ['Esri Community Maps'], name None.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.2 m. Eave 6.4/ridge 9.2 m from two-story cross-wing proportion in text; no Overture height; photos not digitized.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: salmon-pink painted brick, clarified cross-wing gable ends with attic windows, enlarged 2-story east octagonal bay glazing, segmental hoods (trim bands over arches), east+south porch columns/rails; footprint identity remains held/unverified (no digitized photos). Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 08000858 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity/footprint is unverified (reassigned L outline, no digitized photos) and intersecting roof planes read as a generic mass, not a clear cross-wing Victorian.
footprintProblem: unsure-match

Fix instructions: Verify footprint against address/imagery first; then clarify cross-wing gables, enlarge two-story east octagonal bay, salmon-pink painted brick, segmental hoods, east+south porches.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Reassigned L footprint identity is still unverified (no digitized photos) and intersecting roof planes read muddled rather than a clear cross-wing; east octagonal bay is present but cramped.
footprintProblem: unsure-match
Regression check: Improved vs stage-3 (bay glazing, porch columns, salmon tone); roof-plane clutter persists, no new opening irregularity.
