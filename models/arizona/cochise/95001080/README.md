---
nrhp_ref: '95001080'
name: St. Patrick's Roman Catholic Church
state: arizona
county: cochise
city: Bisbee
address: Oak Ave., on Higgins Hill
gers_id: 6ad41023-b8ca-47dc-a219-f5b965c0f0a4
overture_version: 2
status: held
held_reason: 'identity_held: named reassignment 183.8m, NRHP point offset'
lon: -109.92123842
lat: 31.44324984
eave_height_m: 9.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001080
sculpt: sculpt.py
anchor:
  lon: -109.92123842
  lat: 31.44324984
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f9bd4d7ff67a5bc03f7be4c578713f4022ad8ca1f77a5bc0f77deeba6d713f4088c0ecf9f57a5bc0a5fb94be6b713f408f554acff47a5bc09351651877713f401efcc401f47a5bc0cfcb722376713f409bd88d88f37a5bc0158035bd7a713f4065355d4ff47a5bc0320972ab7b713f4053b36213f47a5bc0ae669df17d713f40f3a4f1b0f57a5bc0b3ef8ae07f713f40f90505eff57a5bc0439c3d867d713f404025f8f0f67a5bc03602f1ba7e713f40d5850e70f77a5bc0156cc8e479713f40f9bd4d7ff67a5bc03f7be4c578713f40
  bbox:
  - -109.9213642
  - 31.4430503
  - -109.9211141
  - 31.4433575
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity_held: named reassignment 183.8m, NRHP point offset'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001080 — St. Patrick's Roman Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix addressing the judge's largest discrepancy; awaiting re-judge. Judge scores/verdict in JUDGE.md (stage-3).

## Evidence

1915-17 St Patrick's Gothic Revival: light tan brick terra-cotta trim, slate roof, 103ft narthex-to-apse, nave+aisles 44ft, transept 66ft, vault apex ~40ft, apse, buttresses, lancet/tracery stained glass, pinnacles/turreted corners, 3 large windows (front Assumption, transept ends), 10 clerestory +16 aisle windows (Section 7 + photo: twin turrets flanking tall front gable window, arched entry, steps).

## Match decision

Chosen GERS `6ad41023-b8ca-47dc-a219-f5b965c0f0a4` v2, score 15.7, dist 183.8 m,
area 420.8 m², sources OpenStreetMap, name Saint Patrick Church.
REJECTED nearest 62.2m2 at 21.3m (rectory/outbuilding scale); chose named 'Saint Patrick Church' 420.8m2 at 183.8m by name+size (103x44ft+transept), NRHP point offset. Identity: identity_held: named reassignment, point offset.
Anchor = footprint ring vertex-mean (-109.92123842, 31.44324984), never the NRHP point
([-109.92249169199994, 31.44466521000004]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.6×20.9 m block on footprint axes
   (u at -109.4°, front at +v), roof form per evidence (gable_u).
2. Openings/features: door/window bays on the modelled front/side/back walls per evidence;
   unseen elevations follow the documented rhythm (inference flagged).
3. Refinement: porch/parapet/chimneys/dormers/signage/vigas as documented in sculpt.py;
   lettering not modelled. Wall [0.82, 0.72, 0.58, 1], roof [0.32, 0.34, 0.38, 1], accent [0.45, 0.55, 0.65, 1],
   texture brick.
5. Fix round (stage-5, = candidate): documented window programme modelled: 16 aisle lancets + 10 clerestory + front Assumption and two transept-end tracery windows on transept walls; apse with conical roof and facet lancets; taller turreted front corners/pinnacles, transept pinnacles, stepped buttresses, string course, cross finial. Regression check vs stage-3: openings sit on modelled walls, window/bay rhythm kept regular, no complexity added without evidence; identity/footprint flags unchanged where noted.

Heights eave 9.5 m / total 14.5 m from nomination form and photo
proportion. Gaps/inference flagged in held_reason and match decision. Mapillary not used —
NPS text/photos (or labelled absence) were the evidence base.

## Judge reviews

# Judge — 95001080 (independent judge, tranche az3-1 Cochise; judge did not sculpt this model)

Scores: 3.5/2.5/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: documented window programme (10 clerestory + 16 aisle + 3 large tracery windows) is reduced to a handful of openings; apse/transept masses are crude
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Named church footprint, long nave, transept, buttresses, twin turrets with conical caps, gothic front window/door and slate roof are present. Front facade in the photo is far richer: tall Assumption window, turreted corners/pinnacles, terra-cotta trim and steps do not read at this simplification. Turrets read as small spires.

Evidence compared: nomination/inventory text and photo sheets in cache-az3-1, README evidence/match summary, sculpt.py feature code, and pipeline/render_gltf_png.py render of candidate.gltf. Render painter triangulation can clip openings and textured wall base colour is not shown by the renderer, so material judgement uses palette/texture in sculpt.py/README as well as render.

## Regression / detail check
Windows regular but far too few; turret/spire silhouette present yet undersized, cross finial minimal.

## Re-judge (stage-5, independent)

Final scores: 3.5/4/4/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: named reassignment 183.8 m from offset NRHP point; tracery/terra-cotta detail simplified
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): candidate.gltf (= rounds/stage-5.gltf, verified identical) rendered via pipeline/render_gltf_png.py and compared with rounds/stage-3.gltf render, prior JUDGE.md, README evidence/match, and cache-az3-1 nomination text/photo sheets. Render painter triangulation can clip openings and textured wall base colour is not shown, so materials judged also from palette/texture in README/sculpt.py.

Critique: Documented window programme now modelled (16 aisle lancets, 10 clerestory, front Assumption and transept-end tracery windows), apse with conical roof/facet lancets, taller turreted front corners/pinnacles, transept pinnacles, stepped buttresses, string course and cross finial. Named Saint Patrick Church footprint fits 103x44 ft + transept size; nearest small footprint correctly rejected as rectory scale.

Regression/detail check: vs stage-3: windows numerous yet regular, turret/pinnacle silhouette (not spire/statue) strengthened, cross finial present. No regression; detail is evidence-based.
