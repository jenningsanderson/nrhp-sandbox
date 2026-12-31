---
nrhp_ref: '66000489'
name: Palace of the Governors
state: new-mexico
county: santa_fe
city: Santa Fe
address: Palace Avenue at Santa Fe Plaza
gers_id: f394e5cc-49d0-4ddd-9cf6-a7dc5925c3d4
overture_version: 2
status: finished
held_reason: null
lon: -105.93812971304347
lat: 35.68800522608696
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000489.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000489.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000489
sculpt: sculpt.py
anchor:
  lon: -105.93812971304347
  lat: 35.68800522608696
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000018000000d4ea50f20f7c5ac08bb9b59613d8414033a83638117c5ac02b69c53714d841403879db96127c5ac0944c4eed0cd84140ce80c4c0047c5ac0bbf8911106d84140fedc8607037c5ac00aa58a3d0fd84140468ce8e8027c5ac069931ee10fd841401c3b4d0b037c5ac00a8be5f10fd84140c8c0f000057c5ac0b6ce09eb10d84140f0ee12e6077c5ac05c97755a12d84140d8c34dfc077c5ac0f7d104e511d84140792e4267087c5ac02cb7b41a12d8414031d86894097c5ac0a9ec05b012d841401f84807c097c5ac008ad872f13d841404544d6bf107c5ac0fa2070c916d8414086787f17117c5ac0ba0908f714d84140deae97a6087c5ac04b60cec710d841405633219c057c5ac0466117450fd841406e72535e067c5ac000659d3b0bd841407a347ada067c5ac006c6b0790bd84140889e94490d7c5ac0b7eee6a90ed841405725917d107c5ac0b0e3bf4010d84140c2f28c22107c5ac0bb719c2512d841402129d835107c5ac0b56cad2f12d84140d4ea50f20f7c5ac08bb9b59613d84140
  bbox:
  - -105.9386346
  - 35.6876852
  - -105.9376776
  - 35.6881954
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 66000489 — Palace of the Governors

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Large one-story adobe Spanish-Pueblo Revival, rooms enclosing long interior placita, tan cement stucco, slightly pitched metal roofs behind parapets south/west and flat asphalt north/east, main south facade long portal on 15 massive posts with carved corbels, projecting viga ends and 19 canales, white wall under portal, dark-green Territorial doors/windows (9/6, 15/15 double-hung, panel doors with transoms), east library wing 1930, north rooms 1909-13. Photo 1 viewed (south portal facade); Section 7/NHL description read.

Nomination availability: Text digitized and read (NHL description); Photos digitized, photo 1 viewed (later pages caption sheets). Mapillary not used.

## Match decision

Chosen GERS `f394e5cc-49d0-4ddd-9cf6-a7dc5925c3d4` v2, score 115.0, dist 0.0 m,
area 1942 m², sources OpenStreetMap.
Chosen top GERS, score 115.0 point-in-footprint, name-sim 1.00 'Palace of the Governors', 1942m2 courtyard ring. Separate portal-strip candidate 187c4025 (408m2, 0.9m) noted as portal footprint, not chosen; portal modelled in front of south wing.
Anchor = footprint ring vertex-mean (-105.93812971304347, 35.68800522608696), never the NRHP point
(-105.93808003899994, 35.687766614000054).

## Model / stages / palette / heights

1. Massing: Courtyard ring: south/west/east/north wings. Envelope 81.3×53.0 m at 180° in footprint frame, centre offset (2.4,7.2) from anchor.
2. Openings/features: Territorial doors/windows on all facades.
3. Refinement: 15-post south portal, viga/canale ends.

Heights eave 4.6 m / total 5.1 m: One-story from description; Overture height 5.0m consistent with parapet.
Gaps/inference: Placita interior fenestration simplified to exterior rhythm; pitched roof behind parapet modelled flat; portal depth approximate.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. South portal at scale: 15 massive posts (r=0.30) with corbel capitals/bases and beam, white portal wall with dark-green Territorial openings/doors, 19 canales and projecting viga ends; duplicate thin post row removed; pale flat roofs behind parapets.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 66000489 Palace of the Governors (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`66000489-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: South portal on 15 massive posts is a token green strip; vigas/canales do not read
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Courtyard placita ring is preserved and named 1942 m2 footprint is exact, which carries massing/footprint. But the defining long south portal, projecting viga ends, 19 canales, white portal wall and dark-green Territorial doors/windows are barely legible; portal footprint is separate and only token-modelled in front.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact photo. Courtyard placita ring preserved; south portal now 15 massive posts with corbels/beam, white portal wall, dark-green openings, canales/viga ends read (az305). Other elevations sparse.
Re-judge scores: 4/3/4/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Non-portal elevations have sparse tiny openings
footprintProblem: none
