---
nrhp_ref: '100003126'
name: Camp Verde Grammar School
state: arizona
county: yavapai
city: Camp Verde
address: 435 S Main St.
gers_id: c408e6a6-3f93-4961-9d46-74fdf6141960
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.85368569
lat: 34.56327093
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003126
sculpt: sculpt.py
anchor:
  lon: -111.85368569
  lat: 34.56327093
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000b8342328a3f65bc0e2c4fc8117484140761c3f549af65bc0f80ec86f1b4841403a460d019bf65bc03101648d1f4841408f8aff3ba2f65bc0b05cca541c4841404e6d5ff6a1f65bc081b053ac1a484140b2b96a9ea3f65bc0b14e95ef19484140a6c695c4a3f65bc07bd976da1a484140f315eea6a5f65bc0a544b7031a48414052d90b60a5f65bc03bdcb353184841403a0a6bbea5f65bc02971c22918484140828bba7ba5f65bc0307ce992164841404c4ae6fda4f65bc08fe046ca16484140a60815c1a4f65bc0bf982d5915484140fab083efa2f65bc05a71602816484140b8342328a3f65bc0e2c4fc8117484140
  bbox:
  - -111.8538662
  - 34.5631515
  - -111.8531695
  - 34.5634629
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003126 — Camp Verde Grammar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting re-judge; complex cruciform+additions simplified within footprint. No judge scores claimed.

## Evidence

1915 quarried-limestone grammar school, cruciform original plan, cross-hipped shingle roof with front-gabled foyer; c.1940/1966 shed-roof additions SE, 1950 rectangular classroom/cafeteria addition 133x30ft with front-gabled roof extending as covered porch along its length; multi-light steel casements. Text summary read; Photos PDF is placeholder, photos embedded in Text PDF.

## Match decision

Chosen GERS `c408e6a6-3f93-4961-9d46-74fdf6141960` v2, score 90.0, dist 0.0 m,
area 874.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 90 point-in-footprint 874.8m2 complex footprint; modelled original+1950 addition massing within footprint extent, identity held for complex plan simplification.
Anchor = footprint ring vertex-mean (-111.85368569, 34.56327093), never the NRHP point [-111.85354399999994, 34.56329400000004].

## Model / stages / palette / heights

1. Massing: modelled 58×24 m block on footprint axes (u at 15°, front at +v, centre offset 0,0 m), roof form per evidence; cross-gables kept distinct where documented.
2. Openings/features: bay rhythm, doors/windows placed on the modelled walls (never the merged-footprint bbox), porches attached to and legible on the front wall where documented; no unevidenced chimneys/dormers.
3. Refinement: bands, porch columns/rails, chimneys/dormers/signage only as documented; lettering not modelled. Palette wall [0.78, 0.72, 0.6, 1], roof [0.42, 0.38, 0.34, 1], accent [0.2, 0.26, 0.28, 1], texture stone — from evidence, not generic tan.

Heights eave 4.2 m / total 6.4 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

5. Fix round (stage-5, awaiting re-judge): cruciform rear arm added, 1950 addition roof lowered below the limestone original, foyer door moved onto the foyer wall, regular multi-light casement rhythm on original/addition front, rear and end walls (no openings on non-existent walls), covered-porch beam and thicker columns.

## Judge reviews

# Judge — 100003126 (Yavapai, Arizona tranche az5-0, independent judge, not sculptor)

Scores: 2.5/2/2/3.5/3 = 2.60
Verdict: HELD
Largest discrepancy: cruciform limestone original, front-gabled foyer and 1950 covered-porch addition collapse into undifferentiated huge roof planes with almost no openings
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

## Critique
Footprint is point-in (score 90) and stone palette is apt, but complex plan is over-simplified: cross-hipped roof, foyer, shed additions and multi-light casement rhythm are not identifiable. Needs bay/opening pass before identity reads.

Evidence: nomination text/photos in cache-az5-0 (placeholder/not-digitized cases noted above), README evidence/match, candidate.gltf render via pipeline/render_gltf_png.py. Renderer ignores wall texture (tan default), so materials judged from sculpt palette/texture type, not render wall colour; painter's-algorithm triangle artefacts not scored as geometry.

## Regression / detail check
Window/opening regularity, silhouette details (chimneys, dormers, signage, finials/statue-vs-spire) checked against nomination/photos above; no complexity-without-evidence regression credited. Fix round should address largest discrepancy first, then re-judge.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3/2.5/2.5/3.5/3 = 2.90
Verdict: HELD
Largest discrepancy: complex cruciform-plus-additions plan still collapses under undifferentiated huge roof planes; multi-light casements and covered porch barely legible
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf and compared with rounds/stage-3.gltf renders (pipeline/render_gltf_png.py) against cached nomination Section 7 text/photos in cache-az5-0. Renderer is tan/texture-blind, so materials judged from README palette/texture; painter's-algorithm triangle artefacts not scored as geometry except where noted as overlapping bay geometry.

Critique / regression / detail check: Cruciform arm, lowered addition roof and foyer-door relocation improve stage-3, openings regular where visible, but identity-defining limestone school rhythm is not readable. No unevidenced dormers/chimneys credited.
