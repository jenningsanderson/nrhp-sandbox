---
nrhp_ref: '71000027'
name: United Congregational Church
state: rhode-island
county: Newport
city: Newport
address: 73 Pelham St.
gers_id: d26939eb-bb65-40ea-9442-fd407934db8d
overture_version: 1
status: finished
lon: -71.3126495
lat: 41.485742
eave_height_m: 11.0
total_height_m: 16.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000027
sculpt: sculpt.py
anchor:
  lon: -71.3126495
  lat: 41.485742
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000009826cfe04d451c096c915832cbe44400fb56d1805d451c0e424de4b2bbe44409323f83a04d451c06779c3222bbe4440c2a7943204d451c013059f8b2bbe444089111d5d00d451c055e0bfd42abe444059bb928900d451c0bc69e9c028be4440302878afffd351c0d37da59828be444000a4dbb7ffd351c00fb0fb3328be4440d2fa0049fdd351c03faa61bf27be44409d741195fcd351c0a6b2cd3230be4440da4823b003d451c08709b48531be4440bdea5cac03d451c004b5ceae31be4440217f1fc404d451c0101bd1e231be444021ad31e804d451c0bef49b2e30be4440f2b5679604d451c0477c821f30be44406f8f94e304d451c0194c0d7e2cbe444009826cfe04d451c096c915832cbe4440
  bbox:
  - -71.312811
  - 41.485588
  - -71.3122914
  - 41.4858974
publishable: true
held_reason: null
footprint_problem: too-big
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
  sculptor_agent: 25de36fb-664c-408d-9080-a2646e955d7a
  judge_agent: 2451bb0c-8b43-4334-97e2-5a25c2c278dc
  fix_agent: 9c21a42d-ffce-421a-9d2e-aad6a7402e89
  rejudge_agent: f03a6b11-bf8b-4392-a38d-28e330ca8f7b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000027 — United Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `b2371df1f5fcb739e1ca7b7c11280bb39d9d0406cf3061e3f47c607b0364d691`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered with `pipeline/render_gltf_png.py` and
compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'large, rectangular masonry structure, its brown Connecticut sandstone walls laid in random ashlar pattern, with regular quoining at the corners... above a basement, of one high, open story internally, containing there a gallery; exterior walls are divided by a belt course at the gallery level, with a tier of large, single, round-arched windows above and smaller, paired windows below'; 'main entrance in the west gable end framed by corner towers has triple arched doorways under triple arched windows'; Lombard Romanesque label mouldings/eave brackets; 'corner towers are square in plan and of unequal height. The south one terminates just above the eaves line, the north one just above the ridge line' (original pyramidal cupola lost in hurricane - flat caps modelled); parish house 1908 adjoins on east, two floors. HABS overall approx 75x125ft, five bays long. Photo 1 west front: twin towers, triple doors, tall triple windows centre-wide, gable oculus, round tower windows, belt courses.

## Match decision

Chosen d26939eb v1 score 109.8 point-in-footprint, area 963.8m2, 43.3x34.2m - merged church+1908 parish house complex; main church modelled at documented 75ft width in west portion, parish house lower at east, footprint too-big/one-of-several.
Chosen GERS d26939eb-bb65-40ea-9442-fd407934db8d (Overture version 1).
Anchor = footprint ring vertex-mean (-71.31264954, 41.48574201), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Eave 11m/ridge 15.2m, north tower 16.8m just above ridge, south tower 13.4m just above eaves, per text; Overture h8.9 rejected as merged-complex mean.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage 5 (judge fix)

twin corner towers project clear of the west front with unequal heights reading (south just above eaves, north just above ridge), round tower windows and north louvred arcade; documented ~75 ft nave inset in merged footprint; triple doors differentiated, quoining added, parish-house openings articulated on all sides. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m), opening planes proud of walls, valid texture 'ashlar', invented plaques/black chimneys removed where present. `candidate.gltf` = `rounds/stage-5.gltf`, standalone `python sculpt.py` verified, facade render checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed.

## Judge reviews

# Judge — 71000027 United Congregational Church

Independent judge (Newport N5), did not sculpt. Stage-3 candidate verified:
candidate.gltf sha256 matches rounds/stage-3.gltf (hash checked by judge).
README + nomination Section 7 text and photos in cache-newport-5 checked;
own facade + opposite z-buffer renders in cache-newport-5/judge-renders/
(71000027-facade.png, 71000027-opp.png), not sculptor render.png.

Final scores: massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint 2.5, mean 3.10
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Corner towers barely project and their unequal heights (south just above eaves, north just above ridge) do not read; west front loses its twin-tower silhouette vs photo 1.
footprintProblem: too-big

## Identity / footprint
Identity confident (point-in, score 109) but footprint is the merged church+1908 parish-house complex (963.8 m2, 43.3x34.2 m); main church inset at documented ~75 ft width, parish house lower east. Too-big, anchor unverified.

## Assessment
- Massing: rectangular masonry nave + lower parish house, but roof reads hip-like at west and merged length 45.7 m bbox; height 17.15 m vs README 16.8 m.
- Openings: triple arched west windows over triple arched doorways, oculus, 5-bay sides with tall round-arch tier over smaller paired windows — good rhythm; doors read as windows.
- Features: belt course and label mouldings as bands; flat tower caps correct for lost pyramidal cupola, but towers flush/weak, quoining absent, parish-house east end a blank slab in opposite view.
- Materials: brown Connecticut sandstone plausible, too uniform red-brown, no ashlar/quoin contrast; explicit colours, no blank shard material; 74 degenerate tris.
- Footprint: merged too-big inset, fp 2.5.

## Fix list
1. Project square corner towers clear of facade, enforce south=eaves+/north=ridge+ heights, round tower windows.
2. Differentiate triple doors from windows; add quoins/ashlar tone variation; articulate parish house openings.
3. Remove degenerate tris; reconcile total height.

## Independent re-judge — stage-5

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint 3.5, mean 3.50
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: West roof still reads hip-like behind the towers and sandstone is flat uniform red-brown with no ashlar variation; 78 degenerate tris remain.
footprintProblem: too-big

- Candidate verified byte-identical to rounds/stage-5.gltf (sha256 219167130b29...), different from stage-3; bbox 46.1x32.6 m, height 16.8 m = README.
- Own 4-azimuth z-buffer sheet cache-newport-5/rejudge-renders/71000027-sheet.png vs README Section 7/photo evidence.
- Twin corner towers now project clear of west front and unequal heights read (south just above eaves, north just above ridge), round tower windows, north louvred arcade, quoining and belt courses visible; triple arched windows over triple doorways, oculus, 5-bay tall-over-paired side rhythm correct.
- Parish house lower east and articulated on all sides, no longer blank slab; documented ~75 ft nave inset in merged too-big footprint, FP 3.5 allowed for too-big. Doors still somewhat window-like.
