---
nrhp_ref: '83002319'
name: Blessing, Carl, Outbuildings
state: idaho
county: jerome
city: Jerome
address: NW of Jerome
gers_id: 1eb120bf-2827-4bb8-ad1c-c5883b389c83
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.5916636
lat: 42.7531475
eave_height_m: 2.45
total_height_m: 3.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002319
sculpt: sculpt.py
anchor:
  lon: -114.5916636
  lat: 42.7531475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e72f99cfdea55cc0267d10b86460454060b1868bdca55cc05b34aec964604540770a5e99dca55cc0fa0560a8686045403b31900cdea55cc0d68ba19c686045404752770adea55cc0ee152708686045400baa57dbdea55cc0ddd8470268604540e72f99cfdea55cc0267d10b864604540
  bbox:
  - -114.5917271
  - 42.7530737
  - -114.591586
  - 42.7531939
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002319 — Blessing, Carl, Outbuildings

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo viewed from north (smoke house). 1918 smoke house and cellar side by side east of farm residence on lava outcropping; cellar left 20x26ft, bulkhead door down steps to dirt floor, perpendicular unpointed rubble walls about 8ft tall; smoke house right approx 9x9ft about 8ft tall centred wooden plank door, dirt floor below grade; dugout between approx 5ft wide/high/deep with stone back/shared walls; boards/straw/tin/dirt rounded roofs about a foot of dirt; railroad-tie door frames; grapevine cover.

## Match decision

Outline 11.5x13.3m at 8.1m contains side-by-side outbuildings; modelled cellar+dugout+smoke house at documented sizes inset in outline, one-of-several complex in one footprint. Chosen 1eb120bf-2827-4bb8-ad1c-c5883b389c83 v4 score 31.9,
dist 8.1 m, area 139.6 m2. Anchor = footprint ring
vertex-mean (-114.5916636, 42.7531475), never the NRHP point (-114.59148736199995, 42.75306634700007).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 2.45 m / total 3.15 m from nomination form,
documented dimensions and photo proportion. Wall [0.32, 0.25, 0.2, 1], roof
[0.47, 0.44, 0.33, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Below-grade floors/bulkhead simplified; grapevine not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002319 Blessing, Carl, Outbuildings

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3
- openings/bays: 3
- features: 2
- materials/color: 2
- footprint fit: 2
- mean: 2.40

## Verdict
HELD

## Largest discrepancy
Cellar, dugout and smoke house read as smooth olive mounds with a stray thin rectangular outline floating above; perpendicular unpointed rubble walls ~8ft tall, bulkhead steps, plank doors and railroad-tie frames are not legible.

## footprintProblem
one-of-several

Side-by-side rounded dirt roofs and centred doors in one 11.5x13.3m outline match north photo in arrangement only; one-of-several complex treated as unsure, footprint capped below 3.

## Fix note
Fix round (stage-5): stray floating band removed; vertical rubble front walls with coping added to cellar and smoke house (mounds inset behind them), plank doors enlarged with railroad-tie frames, bulkhead steps added. Cap is identity-based (one-of-several complex in one footprint).

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Empty south half of the outline is a dominant slab in plan, and cellar/smoke-house mounds remain smooth regular barrel vaults.
footprintProblem: too-big
Stray floating band is gone; vertical rubble front walls with coping, enlarged plank doors with railroad-tie frames and bulkhead steps now read in north elevation/iso, with cellar, dugout and smoke house side by side at documented sizes. The one-of-several arrangement itself is not the cap; the dominating empty slab is.
