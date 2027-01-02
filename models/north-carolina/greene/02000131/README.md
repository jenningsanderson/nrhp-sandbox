---
nrhp_ref: '02000131'
name: Coward, Edward R. and Sallie Ann, House
state: north-carolina
county: greene
city: Ormondsville
address: NC 1405, 0.2 mi. E of jct. with NC 1400
gers_id: e6cfc655-e01f-49b4-90d0-e1bbbf9be3d9
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; score 32.7 <34, nearest 7.3m, road match not in candidate evidence
lon: -77.54666235
lat: 35.44998233
eave_height_m: 6.9
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000131
  substitute_text: https://en.wikipedia.org/wiki/Edward_R._and_Sallie_Ann_Coward_House
sculpt: sculpt.py
anchor:
  lon: -77.54666235
  lat: 35.44998233
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000084d38217fd6253c0a08a1bb798b94140bb09be69fa6253c0c4f06cea97b941407aec1d24fa6253c0feba2e579ab94140fb4800edfd6253c093ea96789bb9414060f76750fe6253c00ce5e90198b9414073c4b535fd6253c0534f30ad97b9414084d38217fd6253c0a08a1bb798b94140
  bbox:
  - -77.5467721
  - 35.4499413
  - -77.5465174
  - 35.4500571
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; score 32.7 <34, nearest 7.3m, road match not in candidate
    evidence
  sculptor_agent: 766e66f3-59ae-4e73-8970-e506c9c48755 S3
  judge_agent: d681e7be-0eb7-4cf6-890e-73dad5124ae6 J3 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000131 — Coward, Edward R. and Sallie Ann, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence

NPS PDFs not digitized. Substitute NRHP summary: c.1850 two-story single-pile three-bay Greek Revival heavy-timber frame dwelling, one-story rear ell, low hip roof. No photos viewed; no porch documented.

## Match decision

Score 32.7, nearest 7.3 m, area 200.6 m2, margin 16.2 over 56.8 m2 neighbour. Accepted as nearest rural house at NC 1405 address with L-shaped main+ell footprint; identity_held flagged (road match not in candidate evidence).
Anchor = footprint ring vertex-mean (-77.54666235, 35.44998233), never the NRHP point
(-77.54658446899998, 35.44988924200004).

## Model / stages / palette / heights

Stage1 main block low hip + rear ell gable; stage2 three-bay front both floors, side windows; stage3 cornice/foundation bands, end chimneys (inferred), entry stoop (inferred, no porch invented).
Heights eave 6.9 m / total 8.7 m (basis in sculpt.py SPEC note).
Gaps/inference flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 02000131 (independent judge J3, tranche-3; not the sculptor)

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Model frame ANG 10 is ~20 degrees off the footprint axes (edges at 170/80 degrees; polygon about 21.4x11.9 m in that frame vs modelled 15.6 m main block plus ell), and identity is only score 32.7 nearest-neighbour.
footprintProblem: wrong-shape

Order of scores: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass = mean>=3.5, none<3, footprint>=3).

Evidence: NPS PDFs are not-digitized placeholders; judged against README substitute NRHP summary and render. No photos viewed.
Massing/roof 3: two-story single-pile block, low hip roof and one-story rear ell match the summary in type; dimensions/heights inferred and ell placement within the L footprint is asserted, not demonstrated. Openings/bays 3: documented three-bay front both floors is regular; single-bay sides and ell windows are invented and side elevations read sparse. Features 2: Greek Revival identity is barely expressed beyond a cornice band; end chimneys and entry stoop are inferred, and correctly no porch was invented, but that leaves a generic house. Materials/color 3: white weatherboard assumed, roof colour invented, brick-red chimneys plausible but undocumented, foundation band generic. Footprint fit 2: nearest rural house at 7.3 m with L-shaped footprint is a defensible but identity-held match (score 32.7 <34, road match not in candidate evidence), compounded by the 20-degree rotation mismatch and size gap.
Regression/detail check: windows regular and aligned, no overlap; silhouette chimneys are plausible end stacks, no dormers/spire/signage invented. Unsupported complexity is low, but so is documented detail. Fix first: verify identity/address, rotate to ~170-degree facade axis and fit main+ell to the L polygon, then seek photo evidence for porch/chimneys/trim.
