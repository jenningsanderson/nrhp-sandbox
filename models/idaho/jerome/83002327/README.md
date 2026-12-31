---
nrhp_ref: '83002327'
name: Schmerschall, John F., House
state: idaho
county: jerome
city: Jerome
address: 248 E. Ave. A
gers_id: 98906d7e-d157-47fd-85a2-6186159de4ff
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.515616875
lat: 42.7238832875
eave_height_m: 3.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002327
sculpt: sculpt.py
anchor:
  lon: -114.515616875
  lat: 42.7238832875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000fa70da9dffa05cc045acb47ba85c45402282bbfd03a15cc04adfb595a85c4540226bb2eb03a15cc031e42208a15c4540798489f5fca05cc031e42208a15c4540ae523019fda05cc043869f49ac5c4540541b9c88fea05cc043869f49ac5c4540f5caab29ffa05cc0a8db7e9eab5c45405fac14a7ffa05cc0c17fa955aa5c4540fa70da9dffa05cc045acb47ba85c4540
  bbox:
  - -114.5158686
  - 42.7236643
  - -114.5154394
  - 42.7240078
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002327 — Schmerschall, John F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1.5-story lava-rock house 28x48 ft, front shorter side faces south, composition-shingle hipped roof, shallow hipped dormer centered front above full inset porch with two fixed horizontal windows, random rubble light brown/grayish lava, two tall interior brick chimneys, porch three lava pedestals with concrete caps supporting square white pillars, white balustrade, concrete stoop with lava side walls, double/tripartite double-hung windows, shed frame porch at back. Photo: view from southeast.

## Match decision

Town-lot address; nearest outline 12.0 m away is a 1026 m2 merged block outline. Documented 8.5x14.6 m house inset offset north toward NRHP point within it; outline not filled, position approximate. Chosen 98906d7e-d157-47fd-85a2-6186159de4ff v2 score 28.0, dist 12.0 m,
area 1026.0 m2, Overture release 2026-12-16.0. Anchor = footprint ring
vertex-mean (-114.5156169, 42.7238833), never the NRHP point
(-114.51566543499996, 42.72407174600005).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size blocks/roofs inset in the footprint where the
   outline is merged/oversize (frame u=east, v=north); no plinth filling.
2. Openings/features: documented bay rhythm, plain dark sash proud of walls
   on explicit outward normals, concrete lintel strips; no invented grids.
3. Refinement: bands, chimneys, porch/dormer/steps as documented;
   lettering not modelled.

Heights eave 3.5 m / total 6.4 m from documented dimensions
and photo proportion. Wall [0.4, 0.34, 0.27, 1], roof [0.34, 0.31, 0.28, 1],
accent [0.10, 0.14, 0.18, 1], texture stone (baseColorFactor white/default,
texture carries wall color).
Gaps: Inset position approximate within merged outline; rear shed porch simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 83002327

Independent stage-3 judge (did not sculpt this model). Rendered
`rounds/stage-3.gltf` at four azimuths (45/135/225/315 degrees) with a
z-buffered renderer and compared against nomination Section 7 text and
Photos sheet in cache-tranche2-22, plus the match record in README.md.
Wall texture is not shown by the renderer; materials scored from glTF
material/texture assignments. Pass bar: mean>=3.5, no category<3,
footprint fit>=3; too-big/too-small/unsure-match/wrong-shape/wrong-building
cap footprint fit below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Model extent is about 20.0 m versus the documented 28x48 ft (8.5x14.6 m) house inside a 1026 m2 merged block outline; the stretched hipped roof reads as a long slab and the shallow hipped dormer is nearly flush with the roof slope.
footprintProblem: too-big

Full inset porch, white balustrade/pillars, stoop and two brick chimneys are present and match the southeast photo in detail, but overall proportions are wrong and double/tripartite window character is lost.

Fix round (stage-5): rear shed porch and stoop compressed toward documented 28x48 ft extent, hipped dormer raised/rooted with taller horizontal windows so it stands proud of roof slope, side windows rebuilt as paired sashes.

Final scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Model extent is still about 19.1 m versus documented 28x48 ft (8.5x14.6 m) house, and both brick chimneys now tower well above the roof (height creep), so massing and footprint fit remain capped/low.
footprintProblem: too-big

Re-judged candidate.gltf against Section 7 and the southeast photo: paired side sashes are present and the hipped dormer stands proud of the slope, but its windows are oversized dark squares, front windows are oversized, and the rear shed porch reads as a blank beige garage-like slab. Compression toward documented extent is not visible in the geometry (wall extent 18.2 m), so the claimed fix did not land sufficiently.
