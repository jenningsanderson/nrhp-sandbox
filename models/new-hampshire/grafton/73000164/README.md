---
nrhp_ref: 73000164
name: Littleton Town Building
state: new-hampshire
county: grafton
city: Littleton
address: 1 Union St.
gers_id: 9572e027-b656-4ff2-8b0a-8408e02b2791
overture_version: 2
status: finished
held_reason: null
lon: -71.76982635
lat: 44.305926424999996
eave_height_m: 10.6
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000164
sculpt: sculpt.py
anchor:
  lon: -71.76982635
  lat: 44.305926424999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bab1eabd42f151c0d742da102d2746404069a85148f151c04f37f5262b274640d029c8cf46f151c00542fc0d242746409194997741f151c0b7faa01d26274640bab1eabd42f151c0d742da102d274640
  bbox:
  - -71.770039
  - 44.3057878
  - -71.7696208
  - 44.3060628
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 5c6eafea-0f98-45cc-bfd3-f21c0d792ffb
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000164 — Littleton Town Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence

1894-95 Victorian municipal/opera house, clapboard, rectangular 89 ft Union x 77 ft Cottage, 3 stories front / 5 rear on river bank, granite foundation S, brick basement, six-sided tower at NW corner with truncated top (tower top/roof altered by 1973), truncated hip roof. Photo viewed: octagonal clock tower center-front, arched upper windows, gabled entrance bays with canopy porches left, opera-house gable right, rows of sash windows, fire-station basement openings right.

## Match decision

Confident: 9572e027 score 39.5, 0.5 m, 681.4 m2 vs 89x77 ft (~637 m2); rejected Kilburn Building candidate by name/distance. Adjacent 0796331a (601.6 m2, 30 m) is neighbouring block, not chosen.
Chosen GERS `9572e027-b656-4ff2-8b0a-8408e02b2791` v2, score 39.5, dist 0.5 m,
area 681.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Anchor = footprint ring vertex-mean (-71.76982635, 44.305926424999996), never the NRHP point
(-71.76999828099997, 44.30589288600004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 15°),
   roof/tower massing per evidence above.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, clocks/crosses
   as documented; lettering not modelled.
5. Fix round (stage 5): removed invented tower cone cap — tower now flat truncated top with railing all round the octagon; clock discs added to all tower faces (was side faces only); opera-house gable window and rear basement openings (river-bank drop) added. Regression check: front bay rhythm and arched upper windows unchanged/regular.

Heights eave 10.6 m / total 16.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm.

## Judge reviews

# Judge review — 73000164 Littleton Town Building
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: Tower has an added cone cap; the documented/photo tower is truncated with railing—remove the cone.
footprintProblem: none
Large 3-story block, truncated hip and central octagonal tower give the right civic massing.
Arched upper windows and entrance canopies are present, but opera-house gable/bay rhythm is simplified.
Clock discs only on side tower faces; tower-top railing is a straight simplified arc.
Footprint area fits 89x77ft well; rear five-story river-bank drop is not expressed.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Opera-house gable/bay rhythm still simplified; tower sidedness (six-sided text vs octagonal photo) unresolved.
footprintProblem: none
Improvement on prior 3.4: invented cone removed for flat truncated tower top with all-round railing, clock discs on all faces, rear basement openings added.
Front arched rhythm unchanged/regular, no regression; massing now matches documented truncated silhouette.
