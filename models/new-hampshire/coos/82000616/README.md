---
nrhp_ref: 82000616
name: Garland Mill
state: new-hampshire
county: coos
city: Lancaster
address: Garland Rd.
gers_id: ac876c60-48a5-43ce-b6c0-9bdfb424758f
overture_version: 2
status: held
lon: -71.479716825
lat: 44.47320535
eave_height_m: 5.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000616.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000616.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000616
sculpt: sculpt.py
anchor:
  lon: -71.479716825
  lat: 44.47320535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007b7203f4b1de51c0f4bcc051973c4640e92c0ec2b7de51c0d9171a99913c46400e999768b5de51c0dccd9daa8c3c4640d67e219aafde51c0f7724463923c46407b7203f4b1de51c0f4bcc051973c4640
  bbox:
  - -71.4799657
  - 44.4730428
  - -71.4794679
  - 44.4733679
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; held (coos-1): identity confident exact-name Garland Mill;
  footprint oversize 697m2 vs nomination 84x51ft, placement inside outline uncertain
  and south windows over-regularized vs sparse small sash (JUDGE)'
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; held (coos-1): identity confident exact-name Garland
    Mill; footprint oversize 697m2 vs nomination 84x51ft, placement inside outline
    uncertain and south windows over-regularized vs sparse small sash (JUDGE)'
  sculptor_agent: 62cf5d5f-4370-4086-85ad-2a82b2210c73
  judge_agent: 666637e7-2c6d-45e4-990a-145782ca0a8a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000616 — Garland Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (finalize sets); awaiting independent judge. No judge scores claimed.
Identity: confident (footprint oversize vs nomination dims).

## Evidence (Section 7 read; Photos PDF viewed)

Garland Mill: rectangular wooden mill, nomination 84x51ft, effectively 1 story on long posts below enclosed portion for machinery/water outflow, vertical pine/spruce sheathing, low-pitched asphalt roll roof, north principal access 3 wide doors+random windows, east/west wide slip doors, south windows to Garland Brook, 18ft shed-roof west addition, high posts from fieldstone/concrete retaining wall north, south/west open below on concrete footings. South/spillway photo viewed (dam east).

## Match decision

Top ac876c60 score62.8 dist27.2m area697.3 name-sim 1.00 'Garland Mill'; footprint 34.1x20.2m larger than 84x51ft nomination (roof/addition/ML extent) but identity exact-name. REJECT 1c466142 small 55.9m2 shed 19.1m. Confident identity, footprint oversize flagged.
Chosen GERS `ac876c60-48a5-43ce-b6c0-9bdfb424758f` v2, score 62.8, dist 27.2 m,
area 697.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.479716825, 44.473205350), never the NRHP point
(-71.48013972499996, 44.473404394000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 34°,
   34.1×20.2 m frame), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/pinnacles as
   documented; lettering not modelled.

5. Fix round stage-5 (judge 2.80, built to oversize footprint): model shrunk ~33% to nomination dimensions inside the 34.1x20.2 m outline — mill 84x51 ft (25.6x15.5 m) plus the 18 ft west shed addition as a distinct lower volume with its own shed roof and west lumber door, no longer absorbed into the main block. North three wide doors, south windows, east slip door, posts/footings and retaining wall respaced to the nomination plan; open-below machinery floor retained. Regression check: door/window rhythm regular at the corrected scale; footprint oversize remains flagged in the match note.


6. Fix round stage-6 (re-judge 3.20, south elevation near-blank / weak board+machinery read): documented south windows to Garland Brook enlarged from four small high sash to a regular five-bay row of tall multi-pane windows (1.6×2.1 m) filling the enclosed floor; shed south windows enlarged to match. Vertical board battens (~1 m rhythm, skipping openings) added across mill and shed south faces and wall palette shifted from flat beige to weathered grey-brown so the vertical pine/spruce sheathing reads. Machinery openness strengthened below: south girder, diagonal braces between south posts, recessed machinery housing behind the open post line. Regression check: five-bay south rhythm regular, nomination scale retained; footprint oversize remains flagged.
Heights eave 5.4 m / total 7.4 m from nomination form and
photo proportion (see sculpt.py docstring). Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 82000616 Garland Mill
Judge agent: separate judge 666637e7-2c6d-45e4-990a-145782ca0a8a
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Model is built to the oversize 34.1x20.2m footprint, ~33% larger than the 84x51ft nomination mill; shrink to nomination dims plus 18ft west shed.
footprintProblem: too-big

Exact-name identity is confident, but footprint area 697m2 vs nomination 84x51ft (397m2) is flagged oversize and the model fills it.
Raised enclosed floor on posts, open below, north retaining wall and low gable roof match the spillway photo in kind.
Three north doors, slip doors and south windows are present but spaced for the inflated plan; west shed addition is absorbed into the main block.
Weathered vertical-board palette is plausible; machinery/water-outflow openness reads only at the south posts.

## Re-judge after stage 5
Re-judge scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: South elevation is near-blank in render and vertical-board/machinery openness is weakly expressed; add documented south windows and board texture at nomination scale.
footprintProblem: too-big
Model shrunk to nomination 84x51ft plus distinct 18ft west shed inside the oversize 34.1x20.2m outline, with posts/footings, retaining wall and respaced doors; rhythm regular at corrected scale.
Footprint remains oversize so placement inside it is uncertain, and palette is flat beige rather than weathered vertical boarding.
Improvement vs prior mean 2.80 (+0.40), still below pass bar.

## Re-judge after stage 6
Re-judge scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: South face now has five tall regular 1.6x2.1m windows, but the nomination photo/text show sparse small windows plus sheathed former openings — shrink to sparse irregular sash; battens also stop at the south face.
footprintProblem: too-big
Vertical battens, weathered grey-brown palette, south girder, diagonal post braces (matching the spillway photo) and recessed machinery housing strengthen the open-below mill read; candidate.gltf verified identical to rounds/stage-6.gltf.
Regression vs stage 3 in openings only: stage-3's sparse small south windows were closer to the photo; stage-6 over-regularizes them, while massing at nomination 84x51ft + west shed inside the oversize outline is retained.
Improvement vs stage-5 mean 3.20 (+0.20), still below pass bar.
