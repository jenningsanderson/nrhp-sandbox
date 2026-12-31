---
nrhp_ref: '73001152'
name: U.S. Courthouse
state: new-mexico
county: santa_fe
city: Santa Fe
address: Federal Pl.
gers_id: dac865f9-dac7-4cd3-9c05-bd29e730ebfd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.93757256842106
lat: 35.690916873684216
eave_height_m: 9.2
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001152
sculpt: sculpt.py
anchor:
  lon: -105.93757256842106
  lat: 35.690916873684216
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000bb31981afc7b5ac0c31db97f76d8414016a98b6f037c5ac0b51bd8857ad8414010cf1264047c5ac00bb6114f76d8414023d3461a017c5ac036b1c05774d84140528259fc017c5ac055c26e3370d841406e5ee685057c5ac0b42094f771d841406ea06582067c5ac069f750476cd841401c806841037c5ac0763579ca6ad84140f37684d3027c5ac0290efb986ad84140e1af6e61027c5ac088e821646ad84140526b50ea017c5ac0be439b2d6ad84140662a696afe7b5ac006103e9468d84140ef1010ddfd7b5ac016e5886b6bd84140fb90b75cfd7b5ac07a5c0afe6dd8414082c476f7007c5ac0cdde63fa6fd84140dcb0b7de007c5ac0551e937b70d841404767aa71007c5ac05a03a5b272d841402ac4c837007c5ac0b9a981e673d8414085bc7905fd7b5ac03d049f3072d84140bb31981afc7b5ac0c31db97f76d84140
  bbox:
  - -105.9378973
  - 35.6906915
  - -105.9372622
  - 35.6912391
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001152 — U.S. Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Stone U.S. Courthouse begun 1853, completed 1889, 60x140ft original, basement plus two floors, Greek Revival stone porticoes (west original remains), first-floor flat-arch windows, second-floor arched heads, dressed-stone quoins/lintels, pedimented roof hipped at east/west ends, central entrance; 1926 50x140ft north building and connecting vestibule, south portico replaced by classic-revival entrance with engaged Doric pilasters, east entrance added. Photos viewed (south pediment facade, arched windows, stone walls).

Nomination availability: Text digitized and read (description); Photos digitized and viewed. Mapillary not used.

## Match decision

Chosen GERS `dac865f9-dac7-4cd3-9c05-bd29e730ebfd` v2, score 39.6, dist 0.4 m,
area 1696 m², sources OpenStreetMap, Microsoft ML Buildings.
Chosen top/nearest GERS, score 39.6, dist 0.4m, named 'Santiago E. Campos United States Courthouse', 1696m2 merging 1889 block + 1926 north building + vestibule. Anchor unverified (merged).
Anchor = footprint ring vertex-mean (-105.93757256842106, 35.690916873684216), never the NRHP point
(-105.93734236799997, 35.69083780500006).

## Model / stages / palette / heights

1. Massing: 1889 stone block with pedimented roof plus 1926 north block. Envelope 48.8×52.1 m at 175° in footprint frame, centre offset (1.1,-5.5) from anchor.
2. Openings/features: Flat-arch first floor, arched second floor.
3. Refinement: South entrance projection, quoin-tone band, steps.

Heights eave 9.2 m / total 11.8 m: Basement plus two tall floors from nomination; Overture height 8.88m consistent with eave.
Gaps/inference: Hip ends of pedimented roof approximated gable; west portico simplified; Kit Carson monument/oval omitted.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Greek Revival west portico added (6 columns at scale, entablature, pedimented roof, podium), dressed-stone quoins at corners, Doric pilasters + entablature at south entrance, cornice at scale; 1926 north addition demoted to 7.6 m plain below 1889 block; pale roof.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: 1889 roof changed gable->hip with darker roof colour, 1926 north building demoted further (6.95 m) with own lower cornice, connecting vestibule plain; merged footprint unchanged.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 73001152 U.S. Courthouse (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`73001152-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Greek Revival portico/pediment absent; footprint merges 1889 block with 1926 north building
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Basement-plus-two-floors stone mass with flat-arch first-floor and arched second-floor window rows is legible; named Santiago E. Campos trace (1696 m2) merges original + 1926 addition + vestibule. West portico, pedimented hipped roof ends, quoins and Doric-pilaster south entrance are token or missing, stone texture is generic.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact photos. Greek Revival west portico (6 columns/entablature/pediment/podium), quoins, Doric south entrance and cornice added; 1926 addition demoted. Footprint still merges 1889+1926; roof pale/flat vs pedimented hip.
Re-judge scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Merged 1889 block + 1926 north building footprint
footprintProblem: merged

## Re-judge (stage 6)
Candidate == stage-6; render vs contact photos. Darker hip roof, further-demoted 1926 north building with lower cornice and plain vestibule improve junction, Greek Revival portico/quoins remain; footprint still merges 1889+1926 and windows tiny.
Re-judge scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Merged 1889 block + 1926 north building footprint
footprintProblem: merged
