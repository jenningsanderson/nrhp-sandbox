---
nrhp_ref: '90000123'
name: Casa Blanca
state: oklahoma
county: cleveland
city: Norman
address: 103 W. Boyd
gers_id: 27c72a18-b735-42fe-95b2-5bd96c09ff15
overture_version: 7
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: Score 32.3 dist
  7.7m margin 27.2, 364m2 L-plan. Identity_held assumptive nearest<=25m (score<34).'
lon: -97.44155928
lat: 35.2113836
eave_height_m: 7.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000123
sculpt: sculpt.py
anchor:
  lon: -97.44155928
  lat: 35.2113836
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000030f6b935445c58c087dadbd20f9b414060915f3f445c58c0b914fcdb0a9b41402b84d558425c58c0b914fcdb0a9b41402b84d558425c58c064ae0caa0d9b41400852cebc415c58c0ab88e4750e9b4140cd847016405c58c0c3cab2710e9b41407a861513405c58c08c35b79d119b41404f290a4f435c58c062b6099c119b4140d1d67734445c58c075273339109b414030f6b935445c58c087dadbd20f9b4140
  bbox:
  - -97.4416655
  - 35.2112689
  - -97.4414108
  - 35.2114751
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: Score 32.3
    dist 7.7m margin 27.2, 364m2 L-plan. Identity_held assumptive nearest<=25m (score<34).'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000123 — Casa Blanca

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Casa Blanca: two-story Mission/Spanish Colonial Revival buff stucco, two perpendicular wings central entry at 45 degrees, hipped terra-cotta tile roofs, curvilinear mission parapet arched cutout, arched doorway balcony, double/triple arched casements blue wood trim, tile-capped chimneys. Photos viewed.

## Match decision

Chosen GERS `27c72a18-b735-42fe-95b2-5bd96c09ff15` v7, score 32.3, dist 7.7 m,
area 364.1 m², sources OpenStreetMap, Microsoft ML Buildings. Score 32.3 dist 7.7m margin 27.2, 364m2 L-plan. Identity_held assumptive nearest<=25m (score<34).
Anchor = footprint ring vertex-mean (-97.44155928, 35.21138360), never the NRHP point
(-97.44146510999997, 35.21127007500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.2×22.8 m frame on footprint axes (u at 0.1°),
   roof/tower massing per nomination (hip).
2. Openings/features: 6-bay front / 5-bay sides, 2 floor(s),
   arch openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; balcony/veranda/screen railing rhythm with head band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: identity_held: Score 32.3 dist 7.7m margin 27.2, 364m2 L-plan. Identity_held assumptive nearest<=25m (score<34).") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 7.2 m / total 9.4 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 90000123 Casa Blanca
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Score 32.3 dist 7.7m margin 27.2, 364m2 L-plan. Identity_held assumptive nearest<=25m (score<34).
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Casa Blanca: two-story Mission/Spanish Colonial Revival buff stucco, two perpendicular wings central entry at 45 degrees, hipped terra-cotta tile roofs, curvilinear mission parapet arched cutout, arched doorway balcony, double/triple arched casements blue wood trim, tile-capped chimneys. Photos viewed. Model: 1. Massing: footprint-rooted 23.2×22.8 m frame on footprint axes (u at 0.1°), roof/tower massing per nomination (hip). 2. Openings/features: 6-bay front / 5-bay sides, 2 floor(s), arch openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as docum Match: score 32.3, dist 7.7 m, area 364.1 m², sources OpenStreetMap, Microsoft ML Buildings. Score 32.3 dist 7.7m margin 27.2, 364m2 L-plan. Identity_held assumptive nearest<=25m (score<34). Anchor = footprint ring vertex-mean (-97.44155928, 35.21138360), never the NRHP point (-97.44146510999997, 35.211270 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 win calls, 3 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: identity_held: Score 32.3 dist 7.7m margin 27.2, 364m2 L-plan. Identity_held assumptive nearest<=25m (score<34).
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; balcony/veranda/screen railing rhythm with head band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
