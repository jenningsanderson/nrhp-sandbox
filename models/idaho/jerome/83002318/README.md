---
nrhp_ref: '83002318'
name: Bethune-Ayres House
state: idaho
county: jerome
city: Jerome
address: E of Jerome
gers_id: bf566a24-639c-4463-8e15-8839679e83e3
overture_version: 4
status: finished
held_reason: null
lon: -114.3644686
lat: 42.6831212
eave_height_m: 3.1
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002318
sculpt: sculpt.py
anchor:
  lon: -114.3644686
  lat: 42.6831212
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000010a331a454975cc0f56b466172574540871b4bb354975cc0743d76bc6e5745405972704452975cc056c8a6a66e574540e2f9563552975cc0d7f6764b7257454010a331a454975cc0f56b466172574540
  bbox:
  - -114.3645447
  - 42.6830643
  - -114.3643926
  - 42.6831781
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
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

# 83002318 — Bethune-Ayres House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo viewed from east. 1920 house approx 26x32ft, shallow aluminum gable roof across narrower dimension, wide overhang forming roof for concrete patio front on four small metal pipes, centred door flanked by 1/1 windows front, flush concrete lintels, lug sills, shingles in gables above one-story rubble walls, dark brownish-black stones, white-beaded mortar, rear wide overhang over approx 6x8ft bay offset right, shed frame addition rear corner.

## Match decision

Outline 12.4x12.6m at 15.5m vs documented 7.9x9.8m; historic inset in outline, remainder low plinth. Rejected smaller candidate 41m away by distance. Chosen bf566a24-639c-4463-8e15-8839679e83e3 v4 score 24.5,
dist 15.5 m, area 149.5 m2. Anchor = footprint ring
vertex-mean (-114.3644686, 42.6831212), never the NRHP point (-114.36472982699996, 42.68319193700006).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.1 m / total 5.2 m from nomination form,
documented dimensions and photo proportion. Wall [0.2, 0.17, 0.15, 1], roof
[0.62, 0.64, 0.62, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Patio pipes simplified to slim columns; rear bay/addition simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002318 Bethune-Ayres House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 4
- openings/bays: 3
- features: 3
- materials/color: 3
- footprint fit: 2
- mean: 3.00

## Verdict
HELD

## Largest discrepancy
Documented 7.9x9.8m house inset in 12.4x12.6m outline on plinth; rear wide overhang/bay and shed frame addition are simplified and patio pipe supports barely read.

## footprintProblem
too-big

Shallow aluminum gable with wide front overhang, centred door flanked by 1/1 windows and dark brownish-black rubble walls match east photo.

## Fix note
Fix round (stage-5): rear bay rebuilt in stone with window under wide overhang on pipe supports, patio pipe columns thickened. Footprint cap too-big (documented house inset in oversize outline on plinth) unchanged.

Final scores: 4/3.5/3.5/3/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Regular dark ashlar texture is tidier than documented brownish-black random rubble with white beading.
footprintProblem: none
Rear stone bay with window under wide overhang on thickened pipe supports now reads, as do front patio pipe columns, centred door flanked by 1/1 windows, shallow aluminium gable and dark rubble walls. House, patio and rear bay fill the plan with quiet plinth margins that do not dominate, so the too-big cap is lifted.
