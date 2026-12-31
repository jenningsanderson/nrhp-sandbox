---
nrhp_ref: '70000409'
name: Davey, Randall, House
state: new-mexico
county: santa_fe
city: Santa Fe
address: Upper Canyon Rd.
gers_id: a8739b57-c543-4d02-b579-a28bf08f297e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.88853927142858
lat: 35.68951722857143
eave_height_m: 6.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000409.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000409.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000409
sculpt: sculpt.py
anchor:
  lon: -105.88853927142858
  lat: 35.68951722857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000d13bbab6dc785ac01a6437d840d8414018bd0974dc785ac05456d3f544d84140b96c1915dd785ac0ef48ab1045d84140b33918fbdc785ac065bb8cac46d84140be99e2bbde785ac0235635f746d8414029363003df785ac0c088c78f42d84140c311ff0bdf785ac0914ce20742d84140702aad1adf785ac05c81d71d41d84140b2bd16f4de785ac0b584211741d841407013a408df785ac02127a7d13fd84140593332c8dd785ac0eb41f79b3fd84140be6e6cd1dd785ac015095c0d3fd84140a777f17edc785ac021e527d53ed841405a677c5fdc785ac0a3eb1dc940d84140d13bbab6dc785ac01a6437d840d84140
  bbox:
  - -105.8886172
  - 35.6894175
  - -105.8884505
  - 35.6896657
publishable: false
footprint_problem: offset
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000409 — Davey, Randall, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1847 Army sawmill converted by Randall Davey 1920: two-story main building, stone first floor (exposed inside, plastered outside today), adobe second floor flat roof, round ceiling beams/vigas, Territorial-style doors/windows, corner fireplaces, guesthouse adobe and former stables/studio clustered around (not modelled), walled courtyard to studio north. Photos viewed (exterior through trees, courtyard/studio, interiors).

Nomination availability: Text digitized and read (description); Photos digitized and viewed. Mapillary not used.

## Match decision

Chosen GERS `a8739b57-c543-4d02-b579-a28bf08f297e` v2, reassigned named footprint (see below),
area 319 m², sources OpenStreetMap.
REASSIGNED by name from Overture dump: candidates near NRHP point all >123m score 0 (point displaced ~620m SW of 1800 Upper Canyon Road); chosen named 'Randall Davey House' GERS a8739b57 v2, 319m2, from same Overture 2026-12-16.0 dump, two floors in Overture. Anchor = that footprint vertex-mean, unverified.
Anchor = footprint ring vertex-mean (-105.88853927142858, 35.68951722857143), never the NRHP point
(-105.89418710399997, 35.685951387000046).

## Model / stages / palette / heights

1. Massing: Two-story sawmill block plus low wing. Envelope 24.1×13.3 m at -90° in footprint frame, centre offset (-2.7,0.5) from anchor.
2. Openings/features: Territorial windows both floors.
3. Refinement: Stone band, parapet band, chimneys.

Heights eave 6.6 m / total 7.2 m: Two-story from nomination/Overture num_floors=2; no Overture height.
Gaps/inference: Studio/guesthouse/stables omitted; murals not modelled; stone ground floor shown as tone band only.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Stone ground floor now a proper all-round band (diagonal artifact removed), parapet mass, viga ends, Territorial lintels, walled courtyard with arched gate in front; roof cap lightened. Guesthouse/stables cluster still omitted (separate buildings, not in footprint).
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: uniform stone ground floor (trim) with course lines, demoted guesthouse + stables/studio cluster masses at courtyard (approximate positions, labelled), corner-fireplace chimneys; offset identity unchanged.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 70000409 Davey, Randall, House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`70000409-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3.5/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Guesthouse/stables-studio cluster and walled courtyard omitted; identity by named reassignment
footprintProblem: offset

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Two-story main block with regular Territorial windows and chimney reads clearly; named 'Randall Davey House' 319 m2 footprint was reassigned from a point displaced ~620 m. Stone first floor is a dark diagonal band artifact, flat roof cap is oversized/dark, and the clustered contributing buildings are absent.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact photos. Stone ground-floor band, parapet, viga ends, lintels and walled courtyard with arched gate added; roof lightened. Guesthouse/stables cluster omitted; identity by named reassignment, stone band patchy.
Re-judge scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: Contributing guesthouse/stables cluster omitted; offset identity
footprintProblem: offset

## Re-judge (stage 6)
Candidate == stage-6; render vs contact photos. Uniform stone ground floor/course lines, demoted guesthouse/stables cluster and corner chimneys now present (az125/305), but cluster positions approximate, side windows float, and offset identity unchanged.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Approximate cluster positions; offset identity unverified
footprintProblem: offset
