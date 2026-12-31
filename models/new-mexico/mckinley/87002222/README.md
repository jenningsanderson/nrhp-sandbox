---
nrhp_ref: '87002222'
name: El Rancho Hotel
state: new-mexico
county: mckinley
city: Gallup
address: 100 E. Sixty-sixth Ave.
gers_id: f9c6c2bd-33e4-4bd6-b238-4277c1ed6325
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.7222797
lat: 35.5295089
eave_height_m: 11.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002222.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002222.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002222
sculpt: sculpt.py
anchor:
  lon: -108.7222797
  lat: 35.5295089
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000809f71e1402e5bc0761a69a9bcc34140083bc5aa412e5bc0d960e124cdc34140139b8f6b432e5bc026fe28eaccc341404910ae80422e5bc036936fb6b9c34140c9b08a37322e5bc07c0bebc6bbc341404b75012f332e5bc02a53cc41d0c34140a915a6ef352e5bc0077de9edcfc3414050e449d2352e5bc0eacbd24ecdc34140a47213b5342e5bc0fc36c478cdc34140d41055f8332e5bc02849d74cbec34140809f71e1402e5bc0761a69a9bcc34140
  bbox:
  - -108.722865
  - 35.529105
  - -108.721815
  - 35.529793
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87002222 — El Rancho Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1936 Rustic El Rancho, central three-story lobby block pitched shake roof brick/stone chimneys, large portico + second-floor balcony on six square posts, stone entry vestibule, wavy brick/stone/wood, east/west additions linear E-W, white/dark-brown paint, balconies. Photo viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `f9c6c2bd-33e4-4bd6-b238-4277c1ed6325` v2, score 14.1, dist 25.9 m,
area 2014.3 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
reassigned: nearest 315m2 strip is only part; chosen 2014m2 U-shaped complex footprint 25.9m from point fits rambling linear hotel on ~1 acre; address in matches (100 E) vs nomination 1000 E 66th.
Anchor = footprint ring vertex-mean (-108.7222797, 35.5295089), never the NRHP point
(-108.72226257599999, 35.52957986700005).
Footprint problem: complex footprint includes courtyard; wing extents approximated.

## Model / stages / palette / heights

1. Massing: footprint-rooted 26×18 m main block on footprint axes
   (u at 0°, front at +v, centre offset 0,14), roof gable_u, plus documented wings/towers where present.
2. Openings/features: 7 front bays, 4 side bays, 3 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 11.0 m / total 14.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: U-shaped complex traced with returning wings, stone vestibule/first-floor band, portico/balcony with posts/deck/criss-cross rail, roof sign panel with letter bars, white/dark-brown palette. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
roof sign enlarged, sparse windows on outer return-wing faces (rear wings no longer blank), white paint + dark shake roof via baseColorFactor+light stucco texture; merged extent unchanged. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
