---
nrhp_ref: '94000485'
name: Pawhuska Armory
state: oklahoma
county: osage
city: Pawhuska
address: 823 E. 8th St.
gers_id: a7fbda9f-6218-418c-ae8f-bb99e6281b95
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held assumptive nearest
lon: -96.32841499
lat: 36.66577761
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000485.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000485.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000485
sculpt: sculpt.py
anchor:
  lon: -96.32841499
  lat: 36.66577761
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000120c31a8001558c0894caf83395542408fa042bf001558c050a50b564155424049c44abb071558c0af7f322141554240978fa4a4071558c01ede736039554240440aaf6e061558c08319ae6939554240748e4b66061558c0ba38e0a936554240f13c02c9051558c037b6e8ae36554240fd5de9c6051558c06d5919e83555424003322a5f061558c0859be7e335554240e5d3635b061558c02dfaf9a53455424086167e15051558c0923534af3455424045550218051558c0b5c35f9335554240c2908b20041558c05cc0159a3555424022b0cd21041558c05b4a4c0636554240d47146de031558c01a89d00836554240ce6c57e8031558c018d9846a39554240120c31a8001558c0894caf8339554240
  bbox:
  - -96.3285969
  - 36.6656692
  - -96.3281651
  - 36.6660564
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held assumptive nearest
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000485 — Pawhuska Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: Pawhuska Armory WPA 1935-37 broad T, barrel-roof drill hall north parallel E 8th + narrower flat-roof admin south centered facing E 8th, rusticated coursed buff sandstone concrete coping, broad pediment pilasters above roofline at corners, elongated steel transom/hopper windows, complex south portal pediment parapet + Thunderbird plaque, groups of four windows flanking, overhead drill-hall door east.

## Match decision

Chosen GERS `a7fbda9f-6218-418c-ae8f-bb99e6281b95` v4, score 31.3, dist 8.7 m,
area 1189.9 m², sources ['Microsoft ML Buildings']. score 31.3 dist 8.7m area 1189.9m2 extents 38.1x42.2m T-plan, next candidate 39.4m; assumptive nearest identity_held.
Anchor = footprint ring vertex-mean (-96.32841499, 36.66577761), never the NRHP point
(-96.32819318799994, 36.66573879400005). Identity: identity_held assumptive nearest.

## Model / stages / palette / heights

1. Massing: footprint-rooted 38.1×42.2 m block on footprint axes
   (u at -179.0°, front at -v), roof form per evidence (armory_p).
2. Openings/features: bay rhythm (8 front / 6 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.72, 0.63, 0.5, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 6.2 m / total 9.2 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: assumptive nearest") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 94000485 Pawhuska Armory
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: Pawhuska Armory WPA 1935-37 broad T, barrel-roof drill hall north parallel E 8th + narrower flat-roof admin south centered facing E 8th, rusticated coursed buff sandstone concrete coping, broad pediment pilasters above roofline at corners, elongated steel transom/hopper windows, complex south portal pediment parapet + Thunderbird plaque, groups of four windows flanking, overhead drill-hall door eas Model: 1. Massing: footprint-rooted 38.1×42.2 m block on footprint axes (u at -179.0°, front at -v), roof form per evidence (armory_p). 2. Openings/features: bay rhythm (8 front / 6 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in  Match: score 31.3, dist 8.7 m, area 1189.9 m², sources ['Microsoft ML Buildings']. score 31.3 dist 8.7m area 1189.9m2 extents 38.1x42.2m T-plan, next candidate 39.4m; assumptive nearest identity_held. Anchor = footprint ring vertex-mean (-96.32841499, 36.66577761), never the NRHP point (-96.32819318799994, Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: assumptive nearest
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
