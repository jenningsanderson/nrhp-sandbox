---
nrhp_ref: '100009036'
name: Laboratory of Anthropology Director’s Residence
state: new-mexico
county: santa_fe
city: Santa Fe
address: 750 Camino Lejo
gers_id: 2fd59842-5743-459f-886b-7128bd6c8e6b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.92410576578948
lat: 35.66590843421053
eave_height_m: 4.0
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009036.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009036.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009036
sculpt: sculpt.py
anchor:
  lon: -105.92410576578948
  lat: 35.66590843421053
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000027000000168d1079267b5ac05088258a35d5414051bccada267b5ac08645fb0e34d5414046e63686257b5ac010b9742733d54140b2852007257b5ac0ebc2b41435d54140583dbbd7247b5ac0d352d4f434d541408ef7f422247b5ac00774cbb337d5414070c74043247b5ac025e99ac937d54140a622ba0c247b5ac03c3fd69d38d5414064027e8d247b5ac0b31314f538d5414082b9cc9f257b5ac0c5364eaf39d54140760eaf35257b5ac0d068064c3bd54140c4808010247b5ac0060c37853ad54140e26b19ba237b5ac09464c2d43bd5414047be5cd5237b5ac05edb36e73bd54140c49a255c237b5ac05d3123bc3dd54140ca3db896247b5ac033c6e2923ed54140c4df4092237b5ac0738f5b8242d541401ea4a7c8217b5ac0976b764941d54140368a517c217b5ac03dd8bd7042d541405a4cc7f7207b5ac07305251642d54140070951be207b5ac0845671f442d541409622f94a207b5ac03cb8e0b144d54140133ea594217b5ac00c48b19245d541408f00c9cf217b5ac0fbf664b444d54140fb6e04f3217b5ac00d7cfb2944d541408896e1e4237b5ac018528f7e45d541406af06371247b5ac0ef20d15f43d54140409c2c5a257b5ac0665133ff43d54140fed478e9267b5ac03a1389f83dd541400a100533267b5ac02e51627c3dd54140f2406491267b5ac0db8651103cd54140e14b3cfb257b5ac0ed39faa93bd54140a519e65f267b5ac0953ce8233ad54140c246fe05277b5ac0124427953ad54140e68f0eb4277b5ac00dd5def137d54140047ba75d277b5ac05b7226b737d54140da6e27b6277b5ac0261de56036d541406f48a302277b5ac0d99942e735d54140168d1079267b5ac05088258a35d54140
  bbox:
  - -105.9242988
  - 35.6656236
  - -105.923846
  - 35.6661857
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009036 — Laboratory of Anthropology Director’s Residence

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Nomination not digitized at NPS. Secondary sources (Spanish Colonial Arts Society / Nuevo Mexicano Heritage Arts Museum, UNM guide): 1930 John Gaw Meem Pueblo-Spanish Revival Director's Residence, 5,560sqft, pentile hollow-tile walls three feet thick, battered, tinted plaster resembling adobe, east portal with window wall toward Sun Mountain, maid's quarters and garage, later 6,000sqft collections/research center attached by enclosed breezeway (in footprint).

Nomination availability: Text+Photos not digitized at NPS (placeholder PNG); secondary museum/UNM sources read. Mapillary not used.

## Match decision

Chosen GERS `2fd59842-5743-459f-886b-7128bd6c8e6b` v2, score 90.0, dist 0.0 m,
area 898 m², sources OpenStreetMap, Microsoft ML Buildings.
Chosen top GERS, score 90.0 point-in-footprint, 898m2 - larger than 5,560sqft residence (516m2) because footprint merges attached collections center/breezeway. Modelled as residence plus attached wing, flagged merged.
Anchor = footprint ring vertex-mean (-105.92410576578948, 35.66590843421053), never the NRHP point
(-105.92414999999994, 35.665921000000026).

## Model / stages / palette / heights

1. Massing: Residence mass plus attached collections wing. Envelope 57.2×37.7 m at -90° in footprint frame, centre offset (0.4,3.0) from anchor.
2. Openings/features: Casements and east portal window wall.
3. Refinement: Portal posts/roof, chimneys.

Heights eave 4.0 m / total 4.6 m: One-story residence form from secondary sources; Overture height 3.30m low for parapet.
Gaps/inference: No nomination photos viewed; bay rhythm inferred; residence vs collections-center boundary approximate within merged trace.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Fixed floating/detached windows: front row and window wall now only on residence face (u<=0.62W); later collections wing demoted to 3.15 m plain with low breezeway link; east portal posts at scale, battered parapet/base; pale flat roofs.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: collections wing demoted further (2.78 m) with plain smaller windows, residence junction pier, low breezeway, portal window-wall mullion grid, battered base step; merged boundary still approximate.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 100009036 Laboratory of Anthropology Director's Residence (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`100009036-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3/2/2.5/3/2.5 = 2.60
Verdict: HELD
Largest discrepancy: Floating/detached windows off the wall plane; footprint merges later collections center
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
898 m2 trace merges the 5,560 sq ft residence with the attached collections/research center and breezeway; nomination not digitized. East portal/window wall is token and several window panels float detached from walls in multiple azimuths — a clear regression-class defect.

## Re-judge (stage 5)
Candidate == stage-5; render only, nomination not digitized (secondary sources). Floating windows fixed onto residence face, collections wing demoted with breezeway, east portal posts added. Footprint still merges later collections center; portal window wall weak.
Re-judge scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Merged footprint with later collections center; residence boundary approximate
footprintProblem: merged

## Re-judge (stage 6)
Candidate == stage-6; render only, nomination not digitized (secondary sources). Collections wing demoted further with plain windows, junction pier/breezeway and portal window-wall grid added, but portal detaches at az35 and merged residence boundary remains approximate.
Re-judge scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Merged footprint with later collections center; residence boundary approximate
footprintProblem: merged
