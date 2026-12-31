---
nrhp_ref: '100001661'
name: Bauder, Jean and Paul, House
state: arizona
county: pima
city: Tucson
address: 4775 N. Camino Antonio
gers_id: 565699b7-364b-4324-8593-c80a241e8e1c
overture_version: 1
status: finished
held_reason: null
lon: -110.92784938
lat: 32.29499448
eave_height_m: 4.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001661.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001661.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001661
sculpt: sculpt.py
anchor:
  lon: -110.92784938
  lat: 32.29499448
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001c000000bd7ca13660bb5bc082131b3dc8254040764309e95fbb5bc0f252fbbec925404081e8eedf61bb5bc05d03b6deca2540403fb1a94e62bb5bc0a51710b5c8254040e04fe85061bb5bc07ce01923c8254040c89aecfa60bb5bc030d978b0c52540408c7c033862bb5bc062cbe149c1254040d4b59b8562bb5bc0672cf587c1254040d384ed2763bb5bc0278b5649bf254040a370e25064bb5bc016b0d3febd25404073a1f2af65bb5bc016962eb3be2540406d0f311466bb5bc0342bdb87bc254040e445cb2665bb5bc0e7a7380ebc254040b568a62064bb5bc0ab5b3d27bd2540406eeaf29c63bb5bc011cbc1c7bb25404015600e7162bb5bc0bd6a0a09bd254040aa6400a862bb5bc07b61d79bbd25404021c9acde61bb5bc07b754474be254040bc48579f61bb5bc05dd2623abe2540401c0c755861bb5bc0da63d817bf25404051f4c0c760bb5bc05180cddebe2540406437d8405fbb5bc066683c11c4254040dbf40c865fbb5bc00c8dccc8c5254040355717015fbb5bc053af5b04c6254040d593f9475fbb5bc01d4eaac7c7254040d53439c65fbb5bc0946a9f8ec7254040346b84d95fbb5bc0e1ed4108c8254040bd7ca13660bb5bc082131b3dc8254040
  bbox:
  - -110.9281054
  - 32.2947931
  - -110.9276736
  - 32.2952536
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001661 — Bauder, Jean and Paul, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix round complete, awaiting independent re-judge. Judge stage-3 scores in JUDGE.md; no new scores claimed.

## Evidence

Joesler house oriented N-S, east principal facade like Sonoran rowhouse: tall unadorned plastered walls, deeply inset tall windows with wrought-iron reja grilles, segmental-arch double entry in alcove up 4 brick steps, flat parapet roofs varying height with burnt-adobe coping and ornate cast-stone canales, rear porch/terrace low-pitch clay mission-tile gables, stuccoed burnt-adobe walls, French doors. Section 7 read; Photos stub, text-only.

## Match decision

Chosen GERS `565699b7-364b-4324-8593-c80a241e8e1c` v1, score 90.0, dist 0.0 m,
area 617.1 m², sources OpenStreetMap. score 90.0 point-in-footprint, area 617.1m2, no near rival; rambling masses shrunk centred.
Second candidate: score 0.0, dist 396.5 m, area 90.2 m², GERS be66b868-b9af-407e-bf65-4e01f82b6607.
Anchor = footprint ring vertex-mean (-110.92784938, 32.29499448), never the NRHP point
(-110.92775999999998, 32.29498600000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 60°, modelled 44×20 m
   envelope, shrunk/offset within footprint where noted), roof form per evidence.
2. Openings/features: bay rhythm, doors/windows/porches/towers as documented;
   openings sit on modelled walls, walls/roofs panelized.
3. Refinement: parapet/coping/bands, chimneys only where documented, porch/balcony
   attached and legible, dark glass accent; no unevidenced dormers/signage.

5. Fix round (stage-5): east (+v) Sonoran facade made tall principal plane (5.2m) with tall reja-grilled windows (iron bars), pilastered segmental-arch entry alcove + 4 steps, canales/coping; side/rear masses recessed/lowered, rear tile porch subordinated; regression: flat parapets/canales/French doors retained.

Palette WALL=[0.91, 0.85, 0.72, 1]; ROOF=[0.55, 0.28, 0.18, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; texture "stucco" — from documented
materials in Evidence. Heights eave 4.8 m / total 6.4 m from nomination
stories/dimensions and text proportion. Gaps/inference flagged in held_reason and
match decision; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 100001661 (Pima County, tranche az7-1)

Separate critical judge, never sculptor. Evidence: nomination Section 7 /
substitute text in sculptor cache and README; nomination Photos PDF is a
not-digitized stub for this tranche, so the model is text-led and no photo
comparison was possible — evidence limit labelled. Render of candidate.gltf
viewed (pipeline/render_gltf_png.py) and compared with text/palette.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: rambling 44x20 m envelope shrunk into footprint; east Sonoran-rowhouse facade and reja-grilled tall windows do not read as principal elevation
footprintProblem: none

Critique: Flat parapet masses with burnt-adobe coping, canales, arched entry with steps, rear tile-gable porch/terrace and stucco/tile palette are documented elements; render is dominated by the rear tile gable and openings shard into triangles. Point-in-footprint, no near rival.

Regression/detail check: Openings regular, no invented dormers/signage; canales present, no spurious chimneys. Complexity is evidence-led but facade hierarchy is lost.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7/substitute text in cache-az7-1 and README; Photos PDF not-digitized stub, text-led, no photo comparison. Candidate render viewed vs stage-3 render; materials from palette/README (renderer texture-blind). Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: rambling envelope still compressed in footprint and left facade bays read as narrow slits beside the tall reja windows; flat roof plane featureless
footprintProblem: none

Critique: Opposite (+v) view checked as instructed: tall Sonoran-rowhouse principal plane now dominates, tall reja-grilled windows, pilastered segmental-arch entry alcove with steps, canales and burnt-adobe coping legible; rear tile-gable porch subordinated in default view. Text-only, palette-judged materials.

Regression check: Regression vs stage-3: facade hierarchy improved without losing parapets/canales/French doors; openings regular, no invented dormers/chimneys/signage; tile porch no longer dominates.
