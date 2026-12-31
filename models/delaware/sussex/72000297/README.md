---
nrhp_ref: '72000297'
name: Old Christ Church
state: delaware
county: sussex
city: Laurel
address: SE of Laurel at jct. of SR 465 and 465A
gers_id: 69a0df45-46dd-448f-bc29-d65164bc0ea2
overture_version: 1
status: finished
lon: -75.53729195
lat: 38.561219875
eave_height_m: 5.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000297
anchor:
  lon: -75.53729195
  lat: 38.561219875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001c237e6a61e252c0e5a14a28d8474340c086f1e464e252c0620be654d74743409db00e9164e252c064bb31f3d3474340f84c9b1661e252c05292bfc5d44743401c237e6a61e252c0e5a14a28d8474340
  bbox:
  - -75.5374081
  - 38.5611557
  - -75.5371758
  - 38.5612841
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: bd9b7b32-1de3-4488-a350-306b6976d918
  judge_agent: 3b092d74-7a16-433c-a136-56942da6cb17
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000297 — Old Christ Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence
Section 7: heart-of-pine plank church, only white sashes painted, rest weathered "rich golden brown", solid plank shutters with wrought-iron T fasteners, west gallery/east altar (interior). Exterior Photos pp.7,9: steep gable, cross on west gable, four tall arched shuttered windows per long side, two arched east windows, two west doors and two west upper windows, low brick foundation.
## Match decision
Top 69a0df45 (37.8, 2.2 m, 214.6 m2, 18.7x11.5 m, church class) chosen; remaining candidates score 0 at 87-294 m. Identity confident.
## Stages
1 massing: long gabled nave on brick foundation. 2 openings: arched windows/doors/steps as photographed. 3 materials: golden-brown weatherboard, dark roof, plank shutters, west cross, cornice/courses.
Uncertainties: eave/ridge from photo proportion; north side assumed mirror of south (4 windows visible in p.7 view). No Mapillary used.
Heights: eave 5.0 m, total 8.8 m. Eave 5.0/ridge 8.8 m from tall arched windows + steep gable in exterior photos over 11.5 m span; no Overture height.
Chosen footprint: 214.6 m2, score 37.8, dist 2.2 m, sources ['OpenStreetMap'], name None, class church.

## Judge reviews

# Judge review — 72000297 Old Christ Church

Independent judge (did not sculpt). Evidence: nomination Text Section 7, Photos exterior
pp.7 (east/south) and 9 (west), README/sculpt.py, own render of candidate.gltf
(judge-scratch-A3/render-72000297.png; render script ignores wall texture, so colour
judged from sculpt.py WALL/TEXTURE).

Final scores: 4/4/3.5/3.5/4.5 = 3.9
Verdict: PASS
Largest discrepancy: West-gable cross is oversized (~1.45 m tall, 1.1 m wide, plain) vs the smaller ringed cross in the photos; white-painted sashes and brick foundation colour are also missing.
footprintProblem: none

- Massing/roof 4: long gabled nave (18.7x11.5 m, eave 5.0/ridge 8.8 m) on a low foundation matches both exterior photos; roof pitch reads slightly shallow vs the steep gable in the west view.
- Openings/bays 4: four tall arched windows per long side, two arched east windows, two west doors with two rectangular upper windows (one shuttered) — all as photographed, regular rhythm; west door plank shutters omitted.
- Features 3.5: plank shutters flanking arched windows, west cross, door steps and cornice present; cross scale/form is the main silhouette error, no diagonal brace.
- Materials/color 3.5: golden-brown weatherboard (Section 7 heart-of-pine, unpainted) and dark roof correct; foundation is cream trim, not brick, and sashes are dark accent instead of the only white-painted element.
- Footprint fit 4.5: walls fill the church-class footprint (2.2 m from NRHP point); length/width ratio matches photos.
- Identity: confident — top candidate by a wide margin, church class, plan proportions and west/east fenestration all corroborate.
