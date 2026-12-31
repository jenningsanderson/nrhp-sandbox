---
nrhp_ref: '11000530'
name: La Armeria de Santa Fe
state: new-mexico
county: santa_fe
city: Santa Fe
address: 1050 Old Pecos Tr.
gers_id: 64c0ab85-caf8-46c4-b9b1-fa8beff1de5e
overture_version: 2
status: finished
held_reason: null
lon: -105.937107172
lat: 35.673462196
eave_height_m: 6.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000530.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000530.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000530
sculpt: sculpt.py
anchor:
  lon: -105.937107172
  lat: 35.673462196
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a000000eab53412fc7b5ac00141ca9937d641408aecdee5fd7b5ac078b9e3a837d641401fdac70afe7b5ac06ed51aef33d641400d9a4ccbfe7b5ac0c806770c34d6414072d586d4fe7b5ac058e13bd631d64140ba9e8d01fe7b5ac0e16822c731d641401fdac70afe7b5ac08f62cad12dd6414026ff93bffb7b5ac0a17197b32dd6414026ff93bffb7b5ac0ca7443ae2fd6414058923cd7f77b5ac08352b4722fd6414058923cd7f77b5ac030b6b52a2ed64140db8d999ff67b5ac006dbe3e02dd64140ad40e378f47b5ac0a72ecf392ed641403b6ef8ddf47b5ac04015376e31d641406560d339f57b5ac04015376e31d641406b37b00bf57b5ac062c5049035d641408e69b7a7f57b5ac062c5049035d64140292e7d9ef57b5ac07e761b2f38d641400555fe10f67b5ac0193be12538d6414034492c29f77b5ac09085e81038d6414034492c29f77b5ac05a9a006839d6414004328518f97b5ac00097b66e39d641402cd67091fb7b5ac0d1121a7739d641409111ab9afb7b5ac054ddc8e138d64140eab53412fc7b5ac054ddc8e138d64140eab53412fc7b5ac00141ca9937d64140
  bbox:
  - -105.9374286
  - 35.6732697
  - -105.9367964
  - 35.6736287
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000530 — La Armeria de Santa Fe

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1938-40 WPA armory, one-and-a-half-story Spanish Pueblo Revival, steps down to one story east/north/southeast entrances, brick/hollow-clay tile light-brown stucco, flat roof, rounded parapets, decorative buttresses, wood canales, east front to Old Pecos Trail with four evenly spaced 6/6 steel windows south end and recessed portal entrance north end with paired wood doors and viga ceiling, secondary NE entrance, 1992 north theater portal. Photos PDF not digitized; plates described in text.

Nomination availability: Text digitized and read (Section 7); Photos PDF not digitized (placeholder page). Mapillary not used.

## Match decision

Chosen GERS `64c0ab85-caf8-46c4-b9b1-fa8beff1de5e` v2, score 31.8, dist 8.2 m,
area 1738 m², sources OpenStreetMap, Microsoft ML Buildings.
Chosen top/nearest GERS, score 31.8, dist 8.2m (assumptive nearest <=25m), 1738m2, east side on Old Pecos Trail as documented; NRHP point just NE of footprint. Anchor unverified.
Anchor = footprint ring vertex-mean (-105.937107172, 35.673462196), never the NRHP point
(-105.93679560799995, 35.673631930000056).

## Model / stages / palette / heights

1. Massing: One-and-a-half-story armory block, one-story entrance steps. Envelope 35.7×51.5 m at -90° in footprint frame, centre offset (1.4,-0.5) from anchor.
2. Openings/features: 6/6 steel windows, recessed portal entry.
3. Refinement: Portal posts, canales, parapet.

Heights eave 6.8 m / total 7.4 m: One-and-a-half-story main / one-story entrances from Section 7; Overture height 5.04m between the two.
Gaps/inference: Drill-hall interior not modelled; greenhouse/stage additions omitted; buttresses simplified to parapet/canale detail.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Stepped decorative buttresses on front and sides, rounded parapet mass, recessed portal rebuilt at scale (posts, beam, viga ceiling, paired doors), window lintels; pale flat roof.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: raised drill-hall roof field + parapet step + clerestory slots breaking plain slab, canales row, deeper buttresses, recessed portal bay; assumptive nearest trace unchanged.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 11000530 La Armeria de Santa Fe (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`11000530-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: Decorative buttresses, rounded parapets and recessed portal are token ticks on a plain slab
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
One-and-a-half-story armory mass stepping down at entrances and east-front window rhythm are broadly right on the nearest 1738 m2 trace (8.2 m, assumptive). WPA Spanish Pueblo detail — buttresses, canales, viga-ceiling portal, paired doors — barely registers; Photos PDF not digitized.

## Re-judge (stage 5)
Candidate == stage-5; render vs Text (Photos not digitized). Stepped buttresses, rounded parapet, recessed portal with posts/beam/vigas/paired doors and lintels now read (az35). Assumptive nearest trace; plain roof slab dominates.
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Assumptive nearest footprint; armory detail small under roof slab
footprintProblem: none

## Re-judge (stage 6)
Candidate == stage-6; render vs Text (Photos not digitized). Raised drill-hall roof field/parapet step/clerestory slots, canales row, deeper buttresses and recessed portal break plain slab (az35/215); assumptive nearest trace unchanged.
Re-judge scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Assumptive nearest footprint; anchor unverified
footprintProblem: none
