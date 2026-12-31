---
nrhp_ref: '16000369'
name: Dunbar School
state: oklahoma
county: atoka
city: Atoka
address: NE. corner of OK 3 and S. Dunbar St.
gers_id: 019e0b0e-9143-4e31-93ae-bd8106443d83
overture_version: 2
status: finished
held_reason: null
lon: -96.1261132
lat: 34.37510903
eave_height_m: 4.0
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000369
sculpt: sculpt.py
anchor:
  lon: -96.1261132
  lat: 34.37510903
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f0390bd6130858c038b8191307304140fc71fbe5130858c0be6c962600304140159227a4100858c036b79d1100304140095a3794100858c044c2f7fe06304140f0390bd6130858c038b8191307304140
  bbox:
  - -96.1262145
  - 34.3750021
  - -96.1260119
  - 34.3752159
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000369 — Dunbar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 read; Photos PDF not digitized, Text-embedded photos viewed (south facade, entry). Dunbar School rectangular 54ft facade x 77ft sides, one storey crawl space, eave 13ft, pitched roof 23ft, gable ends facade/back, natural sandstone random veneer, all window openings infilled painted block with cast-stone sills, south facade thirds with 3x6ft windows flanking wood canopy on thin metal columns over concrete porch/2 steps, pair metal doors inset 4.5ft under 11ft arch with infilled transom, attic vents below gable peaks, west/east banks of windows (24ft openings) infilled plus 3x6ft rear windows, north blank with centred door/4 steps.

## Match decision

Chosen GERS `019e0b0e-9143-4e31-93ae-bd8106443d83` v2, score 90.0, dist 0.0 m,
area 426.8 m², sources OpenStreetMap, Microsoft ML Buildings. score 90 point-in-footprint area 427m2; outline 18.6x23.6m vs documented 16.5x23.5m (facade incl canopy/porch).
Anchor = footprint ring vertex-mean (-96.12611320, 34.37510903), never the NRHP point
(-96.12614299999996, 34.37511000000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -9.0..9.0 m, v -11.8..11.8 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 4.0 m / total 7.0 m from nomination form and photo
proportion. Palette WALL [0.62, 0.48, 0.36, 1] / ROOF [0.42, 0.4, 0.38, 1] / ACCENT [0.85, 0.82, 0.76, 1],
texture stone. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 16000369 Dunbar School
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: natural sandstone random veneer renders pale and infilled window banks are blank; attic vents/cast-stone sills simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): One-storey gable-end school 54x77ft with pitched roof, south entry canopy/porch, arched inset doors and infilled windows matches Text-embedded photos; point-in footprint score 90.
Regression/detail check: Windows regular infilled, canopy present, no spurious dormers/chimney/spire.
