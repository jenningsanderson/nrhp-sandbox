---
nrhp_ref: '98000051'
name: Redwood Lodge
state: new-mexico
county: mckinley
city: Gallup
address: 907 E. 66 Ave.
gers_id: 1cb848ed-a4a8-4e65-b950-64660979b210
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.73024293
lat: 35.53057729
eave_height_m: 3.6
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000051
sculpt: sculpt.py
anchor:
  lon: -108.73024293
  lat: 35.53057729
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000026aab706b62e5bc0938ac6dadfc3414050711c78b52e5bc074266daaeec34140f9122a38bc2e5bc0bbd23252efc34140c98e8d40bc2e5bc0b058c345eec341401021ae9cbd2e5bc0f1475167eec34140e09c11a5bd2e5bc009a4c4aeedc34140902fa182c32e5bc0b058c345eec3414019e59997c32e5bc0758e01d9ebc34140f2d3b837bf2e5bc0e144f46bebc34140cee33098bf2e5bc0e6b0fb8ee1c34140761a69a9bc2e5bc093567c43e1c341402997c62fbc2e5bc009a4c4aeedc34140677fa0dcb62e5bc004e78c28edc341409cc0745ab72e5bc0d57954fcdfc3414026aab706b62e5bc0938ac6dadfc34140
  bbox:
  - -108.730688
  - 35.530269
  - -108.729826
  - 35.530741
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000051 — Redwood Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1931 Redwood Lodge tourist court: three one-story buildings flat asphalt roofs white cement-stucco adobe, stepped parapets, shed portals bracket supports, I/L-plan lodging wings along side/rear periphery, manager residence centre courtyard facing Route 66 with hipped office front, garages between units, large vertical sign. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `1cb848ed-a4a8-4e65-b950-64660979b210` v2, score 34.3, dist 5.7 m,
area 1453.2 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
score 34.3 nearest 5.7m; footprint 1453m2 is whole tourist-court complex, model is three buildings within it.
Anchor = footprint ring vertex-mean (-108.73024293, 35.53057729), never the NRHP point
(-108.73017271399999, 35.53063055100006).
Footprint problem: complex footprint; wing extents approximated.

## Model / stages / palette / heights

1. Massing: footprint-rooted 14×10 m main block on footprint axes
   (u at 20°, front at +v, centre offset 0,10), roof hip, plus documented wings/towers where present.
2. Openings/features: 3 front bays, 2 side bays, 1 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 3.6 m / total 4.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: white stucco, stepped parapets, bracketed shed portals, garages between units, hipped manager/office front, sign as trim panel with letter bars (teal slab/openings fixed). No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
white cement stucco now rendered white via baseColorFactor [0.97,0.95,0.92]+light stucco texture (was beige default), dark asphalt roofs, redwood-brown accent; complex extent approximate/unchanged. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
