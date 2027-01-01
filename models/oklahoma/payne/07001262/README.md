---
nrhp_ref: '07001262'
name: Berry, Luke D., House
state: oklahoma
county: payne
city: Cushing
address: 621 E. Broadway St.
gers_id: 758eddf3-a3d6-442b-b84a-0332f12a325d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.76553383
lat: 35.97967845
eave_height_m: 6.3
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001262
sculpt: sculpt.py
anchor:
  lon: -96.76553383
  lat: 35.97967845
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000084fef801fe3058c05393e00d69fd4140e31d3b03fe3058c05fe5756968fd414041c17bfdff3058c0c520b07268fd4140e8bd3104003158c0610b8b9b64fd4140f40fc75fff3058c0a3cc069964fd41401e8f7461ff3058c0e57915be63fd4140e939330bfe3058c0d33c36b863fd4140c0ba8509fe3058c091bd39b764fd41409610621dfd3058c0a9ff07b364fd41405b54d515fd3058c06bd5ae0969fd414084fef801fe3058c05393e00d69fd4140
  bbox:
  - -96.765626
  - 35.9796057
  - -96.7654471
  - 35.9797685
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07001262 — Berry, Luke D., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence

c.1925 two-story yellow-brick Italian Renaissance Revival/Craftsman house, low hipped composition roof wide eaves, balanced north facade central arched entry flanked by large window sets, full-width raised terrace with concrete balustrade, open porch east with Tuscan columns, porte-cochere west with hipped roof and columns, small brick chimney east roof slope, 5/1 windows. Photos 1-5 viewed.

## Match decision

Chosen GERS `758eddf3-a3d6-442b-b84a-0332f12a325d` v4, score 36.3, dist 3.7 m,
area 236.3 m², sources ['Microsoft ML Buildings']. score36.3 dist3.7m area236.3, margin 21.7; footprint includes porch/porte-cochere.
Anchor = footprint ring vertex-mean (-96.76553383, 35.97967845), never the NRHP point
(-96.76549723599999, 35.97980235600005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.2×19.3 m block on footprint axes
   (u at 69.0°, front at +v bearing 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 6.3 m / total 8.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: oversized flat roof overhang dominates house; windows floating/detached from walls") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 07001262 Berry, Luke D., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2.5/2.5/3/3.5/3.5 = 3.00
Verdict: HELD
Largest discrepancy: render: oversized flat roof overhang dominates house; windows floating/detached from walls
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: c.1925 two-story yellow-brick Italian Renaissance Revival/Craftsman house, low hipped composition roof wide eaves, balanced north facade central arched entry flanked by large window sets, full-width raised terrace with concrete balustrade, open porch east with Tuscan columns, porte-cochere west with hipped roof and columns, small brick chimney east roof slope, 5/1 windows. Photos 1-5 viewed. Model: 1. Massing: footprint-rooted 21.2×19.3 m block on footprint axes (u at 69.0°, front at +v bearing 0°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 36.3, dist 3.7 m, area 236.3 m², sources ['Microsoft ML Buildings']. score36.3 dist3.7m area236.3, margin 21.7; footprint includes porch/porte-cochere. Anchor = footprint ring vertex-mean (-96.76553383, 35.97967845), never the NRHP point (-96.76549723599999, 35.97980235600005). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/3/3.5/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: render: oversized flat roof overhang dominates house; windows floating/detached from walls
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: c.1925 two-story yellow-brick Italian Renaissance Revival/Craftsman house, low hipped composition roof wide eaves, balanced north facade central arched entry flanked by large window sets, full-width raised terrace with concrete balustrade, open porch east with Tuscan columns, porte-cochere west with hipped roof and Stage-5 fix components: porch_gable, arches, pilaster, transom_sill (evidence-supported: porch_gable, arches; unsupported/generic: pilaster, transom_sill); triangles 790->880, bbox [25.9, 9.2, 25.6]->[25.9, 9.2, 25.6] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
