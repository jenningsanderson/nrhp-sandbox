---
nrhp_ref: '80003250'
name: First Methodist Church Building
state: oklahoma
county: atoka
city: Atoka
address: 105 W. 1st St.
gers_id: 1277e7fc-82be-462d-8211-a8d52e991ac8
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held fragmented footprint, placement
  from NRHP point
lon: -96.12811368
lat: 34.38516441
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003250.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003250.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003250
sculpt: sculpt.py
anchor:
  lon: -96.12811368
  lat: 34.38516441
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bc41b456340858c06dd5647c4e314140f271b735330858c002ddf2ec4d3141402de68ccd330858c0863d48aa4a3141402815e86e320858c02d54a3fc49314140bd789a27320858c0b0d062844b314140b7cfcf79320858c02d7c7dad4b314140f8aaf0c2310858c019479b994f314140cef45cf0330858c0f43c6eae50314140bc41b456340858c06dd5647c4e314140
  bbox:
  - -96.1281945
  - 34.3850704
  - -96.1280372
  - 34.3852747
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held fragmented footprint, placement
    from NRHP point
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003250 — First Methodist Church Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): Palladian stained-glass windows (arched centre + side lights) N/S, arched E windows, wing windows, SE entry door, entablature, enlarged dome/drum, dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/3/3/3/2 = 2.8, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (frontal west, oblique with dome). 1915 modified Palladian/Greek Classic Revival buff-brick church 63x78ft two-storey with balcony, dome, Doric columns, Palladian stained-glass windows, circular entry facing southeast, gabled roof, 1954 educational wing 27ft wide attached west entered from south. Modelled main block + west wing, circular SE entry drum with columns, central dome on drum.

## Match decision

Chosen GERS `1277e7fc-82be-462d-8211-a8d52e991ac8` v4, score 31.3, dist 8.7 m,
area 179.2 m², sources Microsoft ML Buildings. nearest cand0 score 31.3 dist 8.7m area 179m2 fragment; candidates are ML fragments around point (408m2 S, 214m2 NE), none is whole 457m2 church. Modelled documented block centred on NRHP point in cand0 frame, identity_held fragmented footprint.
Anchor = footprint ring vertex-mean (-96.12811368, 34.38516441), never the NRHP point
(-96.12796003699998, 34.38518223500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -16°,
   u -6.0..13.2 m, v -11.9..11.9 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 7.6 m / total 10.6 m from nomination form and photo
proportion. Palette WALL [0.76, 0.64, 0.46, 1] / ROOF [0.38, 0.36, 0.34, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 80003250 First Methodist Church Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: fragmented ML footprint (179m2 fragment vs 63x78ft church) identity_held; dome is small/flat and Palladian stained-glass windows barely read
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Main block plus west wing, circular SE entry drum with Doric columns and central dome present, buff brick suggested. Footprint fragmentation keeps held.
Regression/detail check: Palladian windows regular where coded, dome present not spire, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3.5/3/2 = 3.00
Verdict: HELD
Largest discrepancy: fragmented ML footprint (179m2 fragment vs 63x78ft church) identity_held; dome is small/flat and Palladian stained-glass windows barely read
footprintProblem: complex
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): Palladian stained-glass windows (arched centre + side lights) N/S, arched E windows, wing windows, SE entry door, entablature, enlarged dome/drum, dark glass; addressing judge lar…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
