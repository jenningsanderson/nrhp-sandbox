---
nrhp_ref: '79002027'
name: Clinton-Hardy House
state: oklahoma
county: tulsa
city: Tulsa
address: 1322 S. Guthrie
gers_id: 3f08759e-d69e-42e1-be42-1c5c8a813890
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity_held: score 34.9 dist 5.1m area 231 margin 8.7 - identity_held
  (thin margin over neighbour house). Awaiting independent judge.'
lon: -95.99626039
lat: 36.14281774
eave_height_m: 7.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002027
sculpt: sculpt.py
anchor:
  lon: -95.99626039
  lat: 36.14281774
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000007336d373c1ff57c05fb69db6461242409db58075c1ff57c08c14257c4a124240fc445497c2ff57c06395777a4a12424091042b98c2ff57c021729fc14b12424054fd4ae7c3ff57c062331bbf4b1242402b7e9de5c3ff57c02eb6ffb748124240a829b80ec4ff57c02eb6ffb748124240136ae10dc4ff57c00bb842b34612424049f60835c3ff57c0a07719b4461242407e969d34c3ff57c089d92670461242405bd7c3f2c2ff57c01d99fd7046124240907758f2c2ff57c0b949568f45124240f0541bf7c1ff57c04e092d9045124240bbb486f7c1ff57c0b258d471461242408bd4c5b7c1ff57c04718ab72461242408bd4c5b7c1ff57c05fb69db6461242407336d373c1ff57c05fb69db646124240
  bbox:
  - -95.9963414
  - 36.1427478
  - -95.9961824
  - 36.1429369
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity_held: score 34.9 dist 5.1m area 231 margin
    8.7 - identity_held (thin margin over neighbour house). Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002027 — Clinton-Hardy House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Clinton-Hardy House: white clapboard two-and-a-half story Colonial Revival, side-gable roof, symmetrical five-bay front, pedimented columned entrance portico with fanlight/sidelights, shuttered sash windows, small balcony above entrance, brick chimney; photos entrance detail + front.

## Match decision

Chosen GERS `3f08759e-d69e-42e1-be42-1c5c8a813890` v3, score 34.9, dist 5.1 m,
area 230.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 34.9 dist 5.1m area 231 margin 8.7 - identity_held (thin margin over neighbour house).
Anchor = footprint ring vertex-mean (-95.99626039, 36.14281774), never the NRHP point [-95.99617880399995, 36.142944140000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-13.17,7.73] v[-7.28,7.0] m on footprint axes
   (u at -89.8°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.5 m / total 10.5 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band. Addresses judge's largest discrepancy ("identity/footprint held: score 34.9 dist 5.1m area 231 margin 8.7 - identity_held (thin margin over neighbour house).") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79002027 Clinton-Hardy House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: score 34.9 dist 5.1m area 231 margin 8.7 - identity_held (thin margin over neighbour house).
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Clinton-Hardy House: white clapboard two-and-a-half story Colonial Revival, side-gable roof, symmetrical five-bay front, pedimented columned entrance portico with fanlight/sidelights, shuttered sash windows, small balcony above entrance, brick chimney; photos entrance detail + front. Model: 1. Massing: footprint-rooted rect u[-13.17,7.73] v[-7.28,7.0] m on footprint axes (u at -89.8°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 34.9, dist 5.1 m, area 230.6 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 34.9 dist 5.1m area 231 margin 8.7 - identity_held (thin margin over neighbour house). Anchor = footprint ring vertex-mean (-95.99626039, 36.14281774), never the NRHP point [-95.99617880399995, 36.14294 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: score 34.9 dist 5.1m area 231 margin 8.7 - identity_held (thin margin over neighbour house).
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Clinton-Hardy House: white clapboard two-and-a-half story Colonial Revival, side-gable roof, symmetrical five-bay front, pedimented columned entrance portico with fanlight/sidelights, shuttered sash windows, small balcony above entrance, brick chimney; photos entrance detail + Stage-5 fix components: porch_gable, balcony (evidence-supported: porch_gable, balcony; unsupported/generic: none); triangles 482->590, bbox [15.1, 11.0, 20.4]->[16.0, 11.0, 21.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
