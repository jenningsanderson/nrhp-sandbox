---
nrhp_ref: '79001255'
name: Sibley County Courthouse--1879
state: minnesota
county: sibley
city: Henderson
address: 6th and Main Sts.
gers_id: 3bebe843-d1d1-426d-b882-59f321f47c33
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: duplicate NRHP point with Poehler House; east
  footprint reassigned score 15.6'
lon: -93.9090775
lat: 44.52841
eave_height_m: 8.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001255.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001255.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001255
sculpt: sculpt.py
anchor:
  lon: -93.9090775
  lat: 44.52841
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000efb2ba302d7a57c0b0202812a7434640ed026f92307a57c0e7673403a6434640d6500f762f7a57c06dc08cce9e434640d8005b142c7a57c0377980dd9f434640efb2ba302d7a57c0b0202812a7434640
  bbox:
  - -93.9092146
  - 44.5282839
  - -93.9089404
  - 44.5285361
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: duplicate NRHP point with Poehler House;
    east footprint reassigned score 15.6'
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001255 — Sibley County Courthouse--1879

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1879 two-story Italianate, 48x80ft Kasota-stone foundation, yellow Henderson brick, stone arches/sills/keystones/date stone/dentillated cornice, truncated hip roof (cupola and 5 of 6 chimneys removed), attenuated 2nd-story semicircular/stilted-arch windows, symmetrical pilastered facades, low bracketed gables over central bays. Photos PDF viewed but scans washed out/faint; text is primary evidence.

## Match decision

Chosen GERS `3bebe843-d1d1-426d-b882-59f321f47c33` v2, score 15.6, dist 24.4 m,
area 420.0 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['dist 24.4m'].
REJECTED point-in GERS 60b0f0a3 (850m2, shared duplicate point, west complex = Poehler) and chose candidate[1] east of it: 16.8x24.9m rectangle (55x82ft) vs documented 48x80ft, score 15.6 dist 24.4m from the erroneous shared point; Poehler text places former courthouse EAST of Poehler House. Identity held for judge.
Anchor = footprint ring vertex-mean (-93.90907750, 44.52841000), never the NRHP point [-93.90948904399994, 44.528372121000075].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.6×24.4 m block on footprint axes (u at 180°, front at +v, centre offset 0.0,0.0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 8.0 m / total 10.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.78, 0.62, 0.38, 1], ROOF [0.32, 0.3, 0.3, 1],
texture brick. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — sibley 79001255 Sibley County Courthouse--1879

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text + faint/washed-out Photos PDF extracts in cache-mn12; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint still assumptive: east footprint reassigned from duplicate NRHP point (score 15.6, 24.4 m) and modelled 14.6 m wide inside a 16.8x24.9 m / 420 m2 outline
footprintProblem: unsure-match

Critique: Two-story block, truncated hip, regular attenuated arched windows, stone foundation/cornice bands, central-gable block and sole chimney match Section 7; cupola correctly absent (removed, not a spire/statue). Pilasters defining corners/central bays, keystones/date stone and bracketed gable detail are absent, so identity rests on massing/openings. Regression/detail: windows regular, no added complexity without evidence; chimney position inferred and flagged. Photos in cache are washed out, text primary.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
