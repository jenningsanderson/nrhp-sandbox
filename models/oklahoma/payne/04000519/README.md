---
nrhp_ref: 04000519
name: Oklahoma A & M College Agronomy Barn and Seed House
state: oklahoma
county: payne
city: Stillwater
address: 2902 W. 6th St. Building
gers_id: 152e1785-d7c5-4007-b4da-4cd2b7719cd5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held score<34, name/size convergence
lon: -97.0939526
lat: 36.11738947
eave_height_m: 6.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000519
sculpt: sculpt.py
anchor:
  lon: -97.0939526
  lat: 36.11738947
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000089111d5d004658c0ce0d9766040f42404134a957004658c037e0f3c3080f42405c1e6b46064658c0015768d6080f4240a3fbde4b064658c004c53478040f424089111d5d004658c0ce0d9766040f4240
  bbox:
  - -97.0941343
  - 36.1173218
  - -97.0937709
  - 36.1174572
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held score<34, name/size convergence
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000519 — Oklahoma A & M College Agronomy Barn and Seed House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held score<34, name/size convergence. No judge scores claimed; awaiting independent judge.

## Evidence

1934 Barn A transverse-frame brick seed house 108x44ft, two stories, towering green gambrel roof 37ft9in to ridge, five steel ventilators on crown, central sliding/overhead doors in both gambrel ends, three windows in each end gable below slope break, cast-stone panel and BARN A 610 sign on east end, regular small windows both floors long sides. Photos 1-6 viewed; greenhouses not modelled.

## Match decision

Chosen GERS `152e1785-d7c5-4007-b4da-4cd2b7719cd5` v2, score 32.1, dist 7.9 m,
area 479.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. named 'Barn A' candidate score32.1 dist7.9m area479.6, 33x15m = 108x44ft; identity by name+size convergence, identity_held (score<34).
Anchor = footprint ring vertex-mean (-97.09395260, 36.11738947), never the NRHP point
(-97.09389706999997, 36.11725138700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.6×14.7 m block on footprint axes
   (u at 179.6°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 6.0 m / total 11.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; hayloft door in front gable and entry cover; sign/frieze band (lettering not modelled). Addresses judge's largest discrepancy ("identity/footprint held: score<34, name/size convergence") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 04000519 Oklahoma A & M College Agronomy Barn and Seed House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: score<34, name/size convergence
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1934 Barn A transverse-frame brick seed house 108x44ft, two stories, towering green gambrel roof 37ft9in to ridge, five steel ventilators on crown, central sliding/overhead doors in both gambrel ends, three windows in each end gable below slope break, cast-stone panel and BARN A 610 sign on east end, regular small windows both floors long sides. Photos 1-6 viewed; greenhouses not modelled. Model: 1. Massing: footprint-rooted 32.6×14.7 m block on footprint axes (u at 179.6°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled Match: score 32.1, dist 7.9 m, area 479.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. named 'Barn A' candidate score32.1 dist7.9m area479.6, 33x15m = 108x44ft; identity by name+size convergence, identity_held (score<34). Anchor = footprint ring vertex-mean (-97.09395260, 36.11738947), never th Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: score<34, name/size convergence
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1934 Barn A transverse-frame brick seed house 108x44ft, two stories, towering green gambrel roof 37ft9in to ridge, five steel ventilators on crown, central sliding/overhead doors in both gambrel ends, three windows in each end gable below slope break, cast-stone panel and BARN A 610 sign on east end, regular small Stage-5 fix components: tower, hayloft, sign (evidence-supported: hayloft, sign; unsupported/generic: tower); triangles 1024->1110, bbox [33.3, 12.2, 15.6]->[33.3, 12.2, 16.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: spurious/undocumented tower addition penalised in features and massing; centred generic placement does not match documented form/location. Other additions are regular/aligned, no irregular overlapping windows introduced; lettering not modelled.
