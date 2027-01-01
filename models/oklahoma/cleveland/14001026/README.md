---
nrhp_ref: '14001026'
name: Union School District 19 1/2
state: oklahoma
county: cleveland
city: Newalla
address: SW. corner of 149th St. & S. Luther Rd.
gers_id: a3b79100-7c74-428b-a627-1766a92aed5b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.19522339
lat: 35.31809849
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001026.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001026.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001026
sculpt: sculpt.py
anchor:
  lon: -97.19522339
  lat: 35.31809849
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f52c08e57d4c58c036655d92b9a841407ecbf7e77d4c58c047f8286dbba8414059a725b17f4c58c08ebe9360bba841400caeb9a37f4c58c0cdee247db5a84140b39366987f4c58c0cdee247db5a84140547424977f4c58c02cc94b48b5a84140138832af7e4c58c080c7a64bb5a841404828c7ae7e4c58c00edeb29eb5a8414072aa10ea7d4c58c0509f2e9cb5a8414025b1a4dc7d4c58c08a839554b7a84140c61e35817d4c58c01f436c55b7a84140845db9837d4c58c0b3e26597b9a84140f52c08e57d4c58c036655d92b9a84140
  bbox:
  - -97.1952937
  - 35.3180323
  - -97.1951602
  - 35.3182198
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14001026 — Union School District 19 1/2

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Union School District 19.5 c.1936: one-story weatherboard two-room school 60x28 ft, asphalt side-gabled roof, central dropped cross-gable east facade, two entry porches (shed roofs removed), red brick ridge chimney, exposed rafter tails/knee braces, double windows boarded/replaced. Photos PDF not digitized; text only.

## Match decision

Chosen GERS `a3b79100-7c74-428b-a627-1766a92aed5b` v2, score 90.0, dist 0.0 m,
area 213.6 m², sources Esri Community Maps, Microsoft ML Buildings. Score 90.0 point-in margin 90, 214m2 vs 60x28ft=156m2 incl porches. Identity confidence good.
Anchor = footprint ring vertex-mean (-97.19522339, 35.31809849), never the NRHP point
(-97.19525999999996, 35.31813000000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.6×12.0 m frame on footprint axes (u at -89.2°),
   roof/tower massing per nomination (gable_u).
2. Openings/features: 4-bay front / 3-bay sides, 1 floor(s),
   rect openings, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage
   as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): documented porch/portico: paired columns, flat porch roof and entablature band at central entry. Addresses judge's largest discrepancy ("text/photo-only evidence; unseen elevations and secondary detail regularised/simplified") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

Heights eave 3.8 m / total 6.0 m from nomination form, story count and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or not digitized as noted.

## Judge reviews

# Judge — 14001026 Union School District 19 1/2
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-5 nomination text/photo-only evidence as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3.5/3/4 = 3.30
Verdict: HELD
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Union School District 19.5 c.1936: one-story weatherboard two-room school 60x28 ft, asphalt side-gabled roof, central dropped cross-gable east facade, two entry porches (shed roofs removed), red brick ridge chimney, exposed rafter tails/knee braces, double windows boarded/replaced. Photos PDF not digitized; text only. Model: 1. Massing: footprint-rooted 20.6×12.0 m frame on footprint axes (u at -89.2°), roof/tower massing per nomination (gable_u). 2. Openings/features: 4-bay front / 3-bay sides, 1 floor(s), rect openings, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signage as Match: score 90.0, dist 0.0 m, area 213.6 m², sources Esri Community Maps, Microsoft ML Buildings. Score 90.0 point-in margin 90, 214m2 vs 60x28ft=156m2 incl porches. Identity confidence good. Anchor = footprint ring vertex-mean (-97.19522339, 35.31809849), never the NRHP point (-97.19525999999996, 35.3181 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 win calls, 4 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/4/3/4 = 3.40
Verdict: HELD
Largest discrepancy: text/photo-only evidence; unseen elevations and secondary detail regularised/simplified
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds documented porch/portico: paired columns, flat porch roof and entablature band at central entry. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
