---
nrhp_ref: 68000011
name: Wentworth--Coolidge Mansion
state: new-hampshire
county: rockingham
city: Portsmouth
address: 2 mi. S of Portsmouth, off US 1A
gers_id: b553115e-95a1-40f9-b361-16d7633e171f
overture_version: 2
status: held
lon: -70.7379687273
lat: 43.0619759227
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/68000011.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/68000011.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/68000011
sculpt: sculpt.py
anchor:
  lon: -70.7379687273
  lat: 43.0619759227
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000004f7f51dd37af51c01fc07d78f18745401e824f1839af51c06095664ef28745402a7288b839af51c0f6d03e56f0874540128f7a3e39af51c067ba3203f0874540834424543aaf51c0572d9f9bec874540e7d54a323caf51c057cb42e0ed8745400bf7802f3baf51c0b4f51d0df1874540234dbc033caf51c0b4ad669df187454088e7b68e3baf51c0ef35a90df3874540d4a6a0913eaf51c04df0f219f58745400f49884d3faf51c0011764cbf2874540c95ddfe23caf51c025694826f1874540100709513eaf51c0106734a8ec87454035a1a41b3caf51c0c9a60128eb874540c4ff67de3baf51c0ed061be8eb8745403b3602f13aaf51c0b7973446eb874540f4cbbb453baf51c0d69c723bea874540786e90ff38af51c06b6281afe88745409cd4e13238af51c0c3a11232eb874540a149624939af51c028c3a7efeb8745409ca6cf0e38af51c07396fecaef874540d1a2885638af51c02cfea5fbef8745404f7f51dd37af51c01fc07d78f1874540
  bbox:
  - -70.7382387
  - 43.0617885
  - -70.7377847
  - 43.0621674
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 68000011 — Wentworth--Coolidge Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix round).
Status held awaiting independent judge; no judge scores claimed.

## Evidence

Wentworth-Coolidge Mansion c.1695/1730/1750, rambling 40-room frame clapboard, 3 main sections roughly H, each 2 stories attic gabled roof, 1-story wing rear north of western leg, windows 4/4 6/6 9/9 12/12 paneled shutters molded cornices, U carriage shed west separate, lilac hedges lawn. Photo viewed south front: white H sections, gables, chimneys, shutters.

## Match decision

confident identity despite dist57.9: score55.0 margin25 over 466.3m2 U-shaped carriage-shed candidate west (50.2m, score30) explicitly rejected; chosen 581.8m2 rambling H footprint matches 40-room mansion; NRHP point in lawn south. Chosen GERS `b553115e-95a1-40f9-b361-16d7633e171f` v2, score 55.0, dist 57.9 m,
area 581.8 m². Anchor = footprint ring vertex-mean (-70.7379687, 43.0619759),
never the NRHP point (-70.73875718650535, 43.06159778312305).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form per nomination (u at -20°).
2. Openings/features: bay rhythm, doors/windows/dormers per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, cupola/balustrade as documented.

5. Fix: three H blocks shrunk to ~572 m2 modelled plan (was ~830 m2 vs ~582 m2 footprint); long leg side walls windowed (dense 2-storey rhythm) and front legs to 5 bays; undocumented columned portico removed (door cornice kept); walls whitened, chimneys brick-toned, windows dark.

Heights eave 6.2 m / total 9.4 m from nomination form and photo
proportion. Unseen elevations follow documented rhythm. Mapillary not used —
NPS text/photos sufficient (Photos PDF placeholder where noted; photos in Text PDF).

## Judge reviews

# Judge review — 68000011 Wentworth--Coolidge Mansion
Judge agent: 8d8509b8-1e22-41e1-b76a-0cba05060e6f
Final scores: 3/2/2/2/2 = 2.20
Verdict: HELD
Largest discrepancy: Shrink the three H-section blocks to the 588 m2 footprint outline (modeled plan ~830 m2) and window the long leg side walls
footprintProblem: too-big
H arrangement, three 2-story gabled sections and 1-story rear wing are present, but rectangular blocks overfill the rambling footprint and courtyards.
Front legs get only 3 bays each and the long side walls of both legs are blank, against the photo's dense shuttered fenestration.
A columned portico at the center door is not in Section 7 or the photo; paneled shutters/molded cornices are not differentiated.
Cream-tan clapboard reads too dark vs the white photo, and accent-green chimneys should be brick.
Identity is convincing (H footprint, carriage shed rejected), so this is a geometry fix, not a rematch.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: H-block junctions/courtyard outline remain rectangular approximations; paneled shutters and molded cornices are not differentiated.
footprintProblem: complex
Improvement vs prior 2.20: blocks shrink to about footprint area, long leg side walls and 5-bay fronts are windowed, undocumented portico is removed, walls are white and chimneys brick.
No regression vs stage 3; dense fenestration is regular and documented. Rambling section proportions and rear 1-story wing still need refinement for pass.
