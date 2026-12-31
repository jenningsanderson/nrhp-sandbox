---
nrhp_ref: '85002081'
name: Security Building
state: arizona
county: maricopa
city: Phoenix
address: 234 N. Central
gers_id: c121eb0c-4fd1-4fef-ac7b-1788a62a518a
overture_version: 1
status: finished
held_reason: null
lon: -112.07430522
lat: 33.4511139
eave_height_m: 38.5
total_height_m: 45.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002081
sculpt: sculpt.py
anchor:
  lon: -112.07430522
  lat: 33.4511139
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000251d8aa7c3045cc039807edfbfb940400897e9f2c1045cc0743c0be7bfb9404055794ceec1045cc0c974e8f4bcb94040dd3f16a2c3045cc0227832eebcb94040a283899ac3045cc04e1df521b9b940400fd3beb9bf045cc083d49233b9b94040f9e41714bc045cc0fb4cac42b9b94040c98e8d40bc045cc0fbf900eec3b940402b3982afc3045cc04ef85bf1c3b94040251d8aa7c3045cc039807edfbfb94040
  bbox:
  - -112.0744437
  - 33.4509623
  - -112.0739794
  - 33.4512922
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002081 — Security Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Second Renaissance Revival 9-story+basement offices, 120x130ft, hand-molded brick, concrete quoins, arcade at original roofline, balcony near top, copper tower, flat built-up roof, dentil boxed eaves, casements with transoms, recessed offset entry with broken pediment. Photo viewed.

## Match decision

Chosen GERS `c121eb0c-4fd1-4fef-ac7b-1788a62a518a` v1, score 62.3, dist 2.7 m,
area 1440.1 m², Overture height 45.1, name Security Building.
name-matched Security Building candidate, score 62, 2.7m; L-notch NW modelled. Anchor = footprint ring vertex-mean (-112.07430522, 33.4511139),
never the NRHP point [-112.07395655999994, 33.451142781000044].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°),
   modelled bbox within footprint; merged/oversize blocks shrunk to documented
   dimensions as noted above.
2. Openings/features: dense regular dark-glass strip-panels (sub-panels ≤1.1 m,
   trim backing) on modelled wall planes of each range only, storefronts,
   entries, porches/porticos/arcades as documented; no invented
   chimneys/dormers/signage (blank pale sign panels where documented).
3. Refinement: parapets/cornices/bands/pilasters; flat roofs pale inset behind
   parapets; accent near-black is dark glass only.

Heights eave 38.5 m / total 45.1 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.58, 0.38, 0.3, 1] ROOF [0.72, 0.68, 0.62, 1] TEXTURE brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Judge reviews

# Judge — 85002081 Security Building (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: copper tower is reduced to a small pyramid cap on a generic setback block and the roofline arcade is repeated on all faces
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Name-matched footprint, 9-storey brick massing, regular casement bays, quoin strips, cornice, arched top floor and offset entry with pediment band read well against photo.

Palette/wall baseColorFactor check: wall baseColorFactor ABSENT in
candidate.gltf — wall colour is carried only by the embedded wall texture
(mean colour approx. the README WALL palette); roof/trim/accent
baseColorFactors are present as raw palette values. Sculptor brief predated
the encoding mandate, so absence is noted here and reflected in the
materials score, not treated as a separate geometry failure.

Regression/detail check: stage-3 candidate compared with rounds/stage-1/2
concept (massing -> openings -> materials); no complexity-without-evidence
regression found — windows remain regular in rhythm (no irregular overlapping
openings), and silhouette details (parapets, cornices, towers/caps, dormers,
sign panels without invented lettering, no invented chimneys/statues) were
checked against nomination text/photos. Renderer painter-sort triangulation
not counted as geometry.

Ship everything with quality noted; no fix round required by the pass bar.
