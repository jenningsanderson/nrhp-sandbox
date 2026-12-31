---
nrhp_ref: '85002077'
name: Walker, J. W., Building-Central Arizona Light & Power
state: arizona
county: maricopa
city: Phoenix
address: 10 N. 3rd Ave. & 300 W. Washington
gers_id: d2493602-1048-477d-8a65-962329ad73cb
overture_version: 1
status: finished
held_reason: null
lon: -112.07792797
lat: 33.44858397
eave_height_m: 8.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002077
sculpt: sculpt.py
anchor:
  lon: -112.07792797
  lat: 33.44858397
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000009036e911fe045cc08ac67f2667b940409c57d00ffe045cc032cfa51364b94040c6dcb584fc045cc0f10d2a1664b940406e24bf34fb045cc01a8dd71764b94040df80e03bfb045cc03206312b6fb940407440b73cfb045cc0fcd2911271b94040c1ac50a4fb045cc0fcd2911271b94040f64ce5a3fb045cc03100f9b770b9404096557d53fd045cc073c174b570b94040ccf51153fd045cc026e2adf36fb940406dd6cf51fd045cc0097316516eb940400db78d50fd045cc08786c5a86bb94040ae974b4ffd045cc0be8b529d69b9404084189e4dfd045cc01f86562767b940409036e911fe045cc08ac67f2667b94040
  bbox:
  - -112.0780072
  - 33.4483666
  - -112.0778324
  - 33.4487632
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

# 85002077 — Walker, J. W., Building-Central Arizona Light & Power

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1926 Neo-Classical Revival 2-story, 140x50ft, stucco over brick, flat roof, Corinthian pilasters and entablature cornice, wood double-hung north / casement elsewhere, large display storefronts (lower infilled), recessed entries. Photo viewed.

## Match decision

Chosen GERS `d2493602-1048-477d-8a65-962329ad73cb` v1, score 90.0, dist 0.0 m,
area 552.3 m², Overture height 10.4, name Stickler's.
point-in-footprint 16x44m fits 50x140ft rotated; L-notch at NW modelled as two ranges. Anchor = footprint ring vertex-mean (-112.07792797, 33.44858397),
never the NRHP point [-112.07790413199996, 33.44844786600004].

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

Heights eave 8.6 m / total 10.4 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.78, 0.72, 0.62, 1] ROOF [0.74, 0.7, 0.64, 1] TEXTURE stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Judge reviews

# Judge — 85002077 Walker, J. W., Building-Central Arizona Light & Power (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: storefront glazing is carried around all faces including the west/rear, where the nomination describes display fronts mainly at street faces
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: 2-storey stucco block fits 140x50ft footprint with NW notch, entablature cornice, pilasters, recessed entry and regular upper double-hung rhythm. Corinthian detail is simplified to strips.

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
