---
nrhp_ref: '80004521'
name: McAlester Scottish Rite Temple
state: oklahoma
county: pittsburg
city: McAlester
address: 2nd St. and Adams Ave.
gers_id: c0d482f3-3aba-40f2-878b-7bf3ee8204e0
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest small 154.9/81.8m2 rejected as ancillary;
  chosen c0d482f3 dist 28.2m area 1262.6, 50.7x35.0m half-block scale SE of 2nd/Adams
  point, size convergence. identity_held. Awaiting independent judge.'
lon: -95.76539868
lat: 34.93515661
eave_height_m: 14.0
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004521.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004521.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004521
sculpt: sculpt.py
anchor:
  lon: -95.76539868
  lat: 34.93515661
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001700000045c252b8f9f057c0f13ad164b57741405d386b4bf8f057c080c7a64bb577414069424937f8f057c0543c8963b8774140dab2d716f9f057c054f4d1f3b877414057a30d76f9f057c0fbf087fab877414019202cbefcf057c0b8e11c1abb774140ae3b2707fdf057c0d6b848ebb97741408ad5d5d3fdf057c0b2f6d26fba774140e34b4d27fef057c001248914b9774140374aa82afef057c0b9a5d590b8774140d228136dfdf057c0d7625c16b877414018d23cdbfef057c0c9998125b2774140d10bd2e7fef057c005d20f34b0774140b96a436afff057c09bdfd517ae77414036a6cc72fef057c08fef9c77ad7741407262597afef057c066005e55ac7741401fdd6344fdf057c0de640a8cab7741403739d78bfcf057c0252b757fab774140ae6cd564fcf057c084190923ac774140d331e719fbf057c0d2e4620cac77414056b4de14fbf057c084ff63d7ac77414098d7b6cdf9f057c0c9998125b277414045c252b8f9f057c0f13ad164b5774140
  bbox:
  - -95.7655893
  - 34.9349212
  - -95.7651499
  - 34.9353974
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest small 154.9/81.8m2 rejected
    as ancillary; chosen c0d482f3 dist 28.2m area 1262.6, 50.7x35.0m half-block scale
    SE of 2nd/Adams point, size convergence. identity_held. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004521 — McAlester Scottish Rite Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

McAlester Scottish Rite Temple: imposing buff brick/stone, half city block, Art Deco angular mass, neo-classic front with steps to arched recessed entries, recessed two-story colonnade of six Ionic columns, Egyptian-revival pyramidal partial facades on sides, tall auditorium/stage block rising behind front (photo), simplified neo-classic rear.

## Match decision

Chosen GERS `c0d482f3-3aba-40f2-878b-7bf3ee8204e0` v4, score 11.8, dist 28.2 m,
area 1262.6 m², sources ['Microsoft ML Buildings']. nearest small 154.9/81.8m2 rejected as ancillary; chosen c0d482f3 dist 28.2m area 1262.6, 50.7x35.0m half-block scale SE of 2nd/Adams point, size convergence. identity_held.
Anchor = footprint ring vertex-mean (-95.76539868, 34.93515661), never the NRHP point [-95.76572125899997, 34.93554874500006].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-26.06,24.62] v[-18.09,16.95] m on footprint axes
   (u at 68.3°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.
5. Judge fix (stage 5): sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("identity/footprint held: nearest small 154.9/81.8m2 rejected as ancillary; chosen c0d482f3 dist 28.2m area 1262.6, 50.7x35.0m half-block scale SE of 2nd/Adams point, size convergen") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 14.0 m / total 19.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 80004521 McAlester Scottish Rite Temple
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest small 154.9/81.8m2 rejected as ancillary; chosen c0d482f3 dist 28.2m area 1262.6, 50.7x35.0m half-block scale SE of 2nd/Adams point, size convergence. identity_held. Awaiting independent judge.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: McAlester Scottish Rite Temple: imposing buff brick/stone, half city block, Art Deco angular mass, neo-classic front with steps to arched recessed entries, recessed two-story colonnade of six Ionic columns, Egyptian-revival pyramidal partial facades on sides, tall auditorium/stage block rising behind front (photo), simplified neo-classic rear. Model: 1. Massing: footprint-rooted rect u[-26.06,24.62] v[-18.09,16.95] m on footprint axes (u at 68.3°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 11.8, dist 28.2 m, area 1262.6 m², sources ['Microsoft ML Buildings']. nearest small 154.9/81.8m2 rejected as ancillary; chosen c0d482f3 dist 28.2m area 1262.6, 50.7x35.0m half-block scale SE of 2nd/Adams point, size convergence. identity_held. Anchor = footprint ring vertex-mean (-95.76539868 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (16 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest small 154.9/81.8m2 rejected as ancillary; chosen c0d482f3 dist 28.2m area 1262.6, 50.7x35.0m half-block scale SE of 2nd/Adams point, size convergence. identity_held. Awaiting independent judge.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
