---
nrhp_ref: '70000412'
name: El Santuario de Chimayo
state: new-mexico
county: santa_fe
city: Chimayo
address: 1 mi. NW of Santa Cruz Reservoir Dam
gers_id: e9032a5a-8443-4b3a-aac2-112c9cea5899
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.9319955
lat: 35.9893665
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000412.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000412.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000412
sculpt: sculpt.py
anchor:
  lon: -105.9319955
  lat: 35.9893665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b7b585e7a57b5ac0c9207711a6fe41407592ad2ea77b5ac0a1f5f065a2fe4140bd8c62b9a57b5ac04221020ea1fe4140ffaf3a72a47b5ac06a4c88b9a4fe4140b7b585e7a57b5ac0c9207711a6fe4140
  bbox:
  - -105.932079
  - 35.98929
  - -105.931912
  - 35.989443
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f3348c60-2df9-427b-8268-8b02445d482f
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000412 — El Santuario de Chimayo

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Small adobe pueblo/Spanish Colonial church (built by 1816), low adobe walls over 3 ft thick, wall-enclosed garden/atrium entered through arched gate, two twin tapering front towers with belfries and pointed/pitched caps (added after 1917), pitched metal roof between towers (1930, John Gaw Meem; 1969 survey text calls it flat-roofed), carved main doors, small deep-set windows, viga ceiling and painted reredos inside (not modelled). Church about 60 ft long x 24 ft wide. Photos 1,3,5,7 viewed (front with twin towers and atrium wall, road approach, side wall/towers, gated atrium).

Nomination availability: Text digitized is the 1969 National Survey of Historic Sites and Buildings summary with boundary description (no full Section 7 nomination); Photos digitized and viewed. Mapillary not used.

## Match decision

No candidates in matches file. NRHP point (-105.927657,35.989716; 105deg55'38"W) lies ~400 m east of the church with no building within 225 m in the Overture dump; the nomination boundary longitudes (105deg55'49"-59"W) and the 15 Santuario Dr geocode (35.9888,-105.93218) place the church ~400 m west. In the dump at that location, chosen GERS e9032a5a-8443-4b3a-aac2-112c9cea5899 v2 (OpenStreetMap+Microsoft ML), area 131.1 m2, height 4.02 m, 14.3x9.2 m parallelogram on a NE axis: area matches the 60x24 ft church (~134 m2) though the ML outline is shorter/wider, likely including tower/atrium-wall edges. Rejected: bb22a081 (507 m2, 48.7 m merged complex west), 1f416816 (264 m2 hall east), 744dc145/15e178a1 north-east (Santo Nino Chapel area, geocode 35.98956,-105.9319), 9ada3d93 (383 m2 south-east). Identity assumptive/provisional: several shrine-complex buildings crowd the site and no footprint is named in Overture.
Anchor = footprint ring vertex-mean (-105.9319955, 35.9893665), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted masses in footprint frame (u at 60.4°, envelope 13.5×8.6 m, centre offset (0.0,0.0)).
2. Openings/features: doors/windows per Section 7/photos as specified in sculpt.py.
3. Refinement: portals/bands/chimneys/towers/steps as documented; lettering not modelled.

Heights eave 4.6 m / total 8.6 m: Nave parapet 4.6 m, pitched roof ridge 5.8 m, twin towers 7.2 m with caps to 8.6 m, from photos. Overture height 4.02 m is nave-wall scale.
Gaps/inference: Atrium/garden wall and gate lie outside the chosen footprint and are not modelled; towers/narthex massing fitted inside the 14.3 m outline so nave is compressed vs the documented 18.3 m length. Interior reredos/vigas not modelled.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Added wall-enclosed atrium/garden court with arched gate in front of facade, tapering tower bases/buttresses, carved doors at scale with lintel. Footprint proportions/identity remain as judged (ML outline, anchor unverified) - FOOTPRINTS unchanged.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: darker pitched metal roof + ridge cap so nave length reads, belfry arches/crosses enlarged, nave buttresses, atrium coping demoted; footprint proportions still compressed vs documented 60x24 ft.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 70000412 El Santuario de Chimayo (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`70000412-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: No matcher candidates: 14.3x9.2 m ML outline is shorter/wider than the 60x24 ft church and atrium wall/gate is absent
footprintProblem: too-small

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Twin tapering towers with belfry caps/crosses, pitched roof between them, carved doors and small deep windows make the church identifiable and match Photos 1/3/5/7 in silhouette. Footprint honesty: NRHP point lies ~400 m east with no candidates; chosen GERS e9032a5a (131.1 m2) was picked from the Overture dump by boundary longitudes/geocode and area alone, likely including tower/atrium edges, anchor unverified — identity plausible but not proven, plan proportions wrong, enclosed atrium/garden wall missing.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact photos. Wall-enclosed atrium with arched gate, tapering tower bases/buttresses and carved doors added; twin towers/crosses identifiable. ML outline still shorter/wider than 60x24 ft church, anchor unverified.
Re-judge scores: 3.5/3.5/4/3.5/2 = 3.30
Verdict: HELD
Largest discrepancy: Footprint proportions wrong/too small for documented church plan
footprintProblem: too-small

## Re-judge (stage 6)
Candidate == stage-6; render vs contact photos. Darker pitched metal roof/ridge, enlarged belfry arches/crosses, nave buttresses and demoted atrium make twin-tower church identifiable; footprint proportions still compressed vs documented 60x24 ft.
Re-judge scores: 4/3.5/4/3.5/2 = 3.40
Verdict: HELD
Largest discrepancy: Footprint proportions wrong/too small for documented church plan
footprintProblem: too-small
