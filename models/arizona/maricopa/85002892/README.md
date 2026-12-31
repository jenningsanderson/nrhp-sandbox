---
nrhp_ref: '85002892'
name: Firestone
state: arizona
county: maricopa
city: Phoenix
address: 302 W. Van Buren
gers_id: fbc37c37-7ba0-44cf-a7dd-0e985648135c
overture_version: 1
status: finished
held_reason: null
lon: -112.07815542
lat: 33.4517421
eave_height_m: 6.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002892.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002892.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002892
sculpt: sculpt.py
anchor:
  lon: -112.07815542
  lat: 33.4517421
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000043e9a4503055cc015d0fa4ad6b940405e41e43e03055cc0df3df669cbb94040bba761aefb045cc098778b76cbb940409744acb4fb045cc063c96658d6b940404c384fd001055cc0d40e7f4dd6b94040043e9a4503055cc015d0fa4ad6b94040
  bbox:
  - -112.0783247
  - 33.4515202
  - -112.0778614
  - 33.4518538
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 85002892 — Firestone

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1929 Firestone auto supplies/repair, Moderne, 150x125ft, brick stuccoed south/east, flat built-up roof parapet, plate glass (some infilled), open bays for cars, Moderne pilasters, exposed steel truss, altered 1934 garage doors. Form+photo viewed: corner showroom, sign band, open service bays.

## Match decision

Chosen GERS `fbc37c37-7ba0-44cf-a7dd-0e985648135c` v1, score 90.0, dist 0.0 m,
area 1574.2 m², Overture height 9.9, name None.
point-in-footprint 43x37m fits documented dims. Anchor = footprint ring vertex-mean (-112.07815542, 33.4517421),
never the NRHP point [-112.07805133999994, 33.45164838900007].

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

Heights eave 6.8 m / total 7.6 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.78, 0.72, 0.64, 1] ROOF [0.74, 0.7, 0.64, 1] TEXTURE stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Judge reviews

# Judge — 85002892 Firestone (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: open car service bays are modelled as paired narrow dark slits rather than wide open bays
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: 150x125ft Moderne block fits footprint; corner showroom plate glass, blank sign band, pilasters and taller corner bay match photo/form. Exposed truss not visible.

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
