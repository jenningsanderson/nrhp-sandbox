---
nrhp_ref: '83002314'
name: Vipham, Thomas, House
state: idaho
county: jerome
city: Jerome
address: 313 E. Ave. D
gers_id: e1464593-321d-4a20-bebb-9bdddd14f372
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.5139672
lat: 42.720052
eave_height_m: 3.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002314.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002314.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002314
sculpt: sculpt.py
anchor:
  lon: -114.5139672
  lat: 42.720052
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000558847e2e5a05cc0bc0dc578285c4540682a1fdde3a05cc086562767285c4540681316cbe3a05cc0a25d2adb2c5c454055713ed0e5a05cc0d714c8ec2c5c4540558847e2e5a05cc0bc0dc578285c4540
  bbox:
  - -114.514031
  - 42.719983
  - -114.5139034
  - 42.720121
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002314 — Vipham, Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo viewed from northwest. 1920 one-story house approx 30ft square, brick on high lava-rock foundation, lot slopes rear (one story street, two rear), shingled hipped roof wide enclosed stuccoed eaves, lava foundation wraps front as low porch walls for full inset porch, piers corners/entrance, concrete belt course dividing stone/brick and porch coping, Flemish-bond patterned red brick, tall square interior brick chimney corbelled cap, larger outset side chimney, four square brick porch columns, concrete lintels/sills, brick planters flanking centred steps.

## Match decision

Outline 10.4x15.3m at 2.2m, address 313 E Ave D; documented 9.1m square inset north/front, south remainder low plinth (rear slope), never filled. Chosen e1464593-321d-4a20-bebb-9bdddd14f372 v4 score 37.8,
dist 2.2 m, area 151.6 m2. Anchor = footprint ring
vertex-mean (-114.5139672, 42.720052), never the NRHP point (-114.51405597399997, 42.72002970600005).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.6 m / total 5.9 m from nomination form,
documented dimensions and photo proportion. Wall [0.52, 0.3, 0.24, 1], roof
[0.42, 0.38, 0.34, 1], accent [0.1, 0.14, 0.18, 1], texture brick; wall texture carries
colour, wall baseColorFactor white.
Gaps: Brick pattern/planters simplified; rear two-story slope not modelled below grade.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002314 Vipham, Thomas, House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 4
- openings/bays: 3
- features: 3
- materials/color: 4
- footprint fit: 2
- mean: 3.20

## Verdict
HELD

## Largest discrepancy
High lava-rock foundation wrapping the front as low porch walls, belt course and brick planters are missing: porch is open columns over a large plinth, and rear two-story slope is unmodelled.

## footprintProblem
too-big

Hipped wide-eaved roof, red Flemish-bond brick texture, four porch columns, centred steps and two brick chimneys match northwest photo; documented 9.1m square inset in 10.4x15.3m outline caps footprint fit.

## Fix note
Fix round (stage-5): high lava-rock foundation made proud wrapping porch as low walls with coping, belt course deepened, brick planters flanking steps, rear basement wall with windows for two-story rear slope. Footprint cap too-big (inset + plinth) unchanged.

Final scores: 4/3.5/4/4/2 = 3.50
Verdict: HELD
Largest discrepancy: South remainder plinth is about a third of the plan and dominates the front iso view.
footprintProblem: too-big
High lava-rock foundation wrapping the porch as low walls with coping, deepened belt course, brick planters by the steps and rear basement windows now read; hipped wide-eaved roof, red brick, four porch columns and two chimneys match the photo. Held solely by the too-big footprint cap despite a passing mean.
