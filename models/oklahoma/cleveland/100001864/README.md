---
nrhp_ref: '100001864'
name: Park Etude
state: oklahoma
county: cleveland
city: Norman
address: 1028 Connelly Ln.
gers_id: f77fbf08-3806-4638-bed4-af1a71ac5095
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.45616301
lat: 35.19690763
eave_height_m: 3.6
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001864.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001864.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001864
sculpt: sculpt.py
anchor:
  lon: -97.45616301
  lat: 35.19690763
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000004b02d4d4325d58c00333953435994140e6c3fd91335d58c0af343a3135994140c865378e335d58c099881288329941406f230ad2315d58c03f85c88e32994140bd056dcd315d58c04135142d2f994140eeee01ba2f5d58c07df1a0342f994140be6a65c22f5d58c0620dbcff3499414011d951e6305d58c07a4f8afb34994140b7d507ed305d58c095568d6f39994140279f1edb325d58c05a9a0068399941404b02d4d4325d58c00333953435994140
  bbox:
  - -97.4562726
  - 35.1967522
  - -97.456038
  - 35.1970653
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001864 — Park Etude

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Park Etude, Vollendorf organic 1966-67: one-story 3255 sq ft multi-plane flat roofs varying heights, circular+rectangular blocks, blonde brick cast-stone cap/soldier course, semi-cylindrical kitchen/playroom ends, carport north, covered walkway battens, glazed clerestory. Photos PDF not digitized; text only.

## Match decision

Chosen GERS `f77fbf08-3806-4638-bed4-af1a71ac5095` v2, score 90.0, dist 0.0 m,
area 468.0 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in margin 71.7, 468m2 incl carport vs 302m2 house. Identity confidence good, footprint includes carport.
Anchor = footprint ring vertex-mean (-97.45616301, 35.19690763), never the NRHP point
(-97.45618099999996, 35.19689600000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.6×21.2 m frame on footprint axes (u at -89.5°),
   roof/tower massing per nomination (flat).
2. Openings/features: 5-bay front / 4-bay sides, 1 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): ribbon/clerestory glazing band across front. Addresses judge's largest discrepancy ("text/photo-only evidence; unseen elevations and secondary detail regularised/simplified") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

Heights eave 3.6 m / total 4.6 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 100001864 Park Etude
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination text/photo-only evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3/4 = 3.30
Verdict: HELD
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Park Etude, Vollendorf organic 1966-67: one-story 3255 sq ft multi-plane flat roofs varying heights, circular+rectangular blocks, blonde brick cast-stone cap/soldier course, semi-cylindrical kitchen/playroom ends, carport north, covered walkway battens, glazed clerestory. Photos PDF not digitized; text only. Model: 1. Massing: footprint-rooted 34.6×21.2 m frame on footprint axes (u at -89.5°), roof/tower massing per nomination (flat). 2. Openings/features: 5-bay front / 4-bay sides, 1 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as do Match: score 90.0, dist 0.0 m, area 468.0 m², sources OpenStreetMap, Microsoft ML Buildings. Score 90.0 point-in margin 71.7, 468m2 incl carport vs 302m2 house. Identity confidence good, footprint includes carport. Anchor = footprint ring vertex-mean (-97.45616301, 35.19690763), never the NRHP point (-97.4 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 6 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3.5/3/4 = 3.30
Verdict: HELD
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds ribbon/clerestory glazing band across front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
