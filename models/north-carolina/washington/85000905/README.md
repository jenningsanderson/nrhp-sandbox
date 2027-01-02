---
nrhp_ref: '85000905'
name: Perry-Spruill House
state: north-carolina
county: washington
city: Plymouth
address: 326 Washington St.
gers_id: fcb75f0c-2b33-4994-bbe3-8a07fbbce635
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -76.7487275
lat: 35.8640575
eave_height_m: 4.3
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000905.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000905.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000905
  substitute_text: https://en.wikipedia.org/wiki/Perry-Spruill_House
sculpt: sculpt.py
anchor:
  lon: -76.7487275
  lat: 35.8640575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000810871e5ec2f53c08ab0e1e995ee414064575a46ea2f53c0ee4108c897ee41403a90f5d4ea2f53c00536e7e099ee4140e292e34ee92f53c0e02bbaf59aee41408e1ebfb7e92f53c021e7fd7f9cee4140ec8a19e1ed2f53c0b1db679599ee4140810871e5ec2f53c08ab0e1e995ee4140
  bbox:
  - -76.748894
  - 35.86395
  - -76.748615
  - 35.864151
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 766e66f3-59ae-4e73-8970-e506c9c48755 S3
  judge_agent: d681e7be-0eb7-4cf6-890e-73dad5124ae6 J3 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000905 — Perry-Spruill House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence

NPS PDFs not digitized. Substitute NRHP summary + Plymouth walking tour: 1882-84 1.5-story three-bay Carpenter Gothic frame cottage, high hipped roof, intersecting cross gables with inverted fleur-de-lys sawnwork, full-width front porch, pointed Gothic windows, weatherboard. No photos viewed.

## Match decision

Point-in-footprint, score 90.0, dist 0.0 m, area 266.4 m2, margin 69.2. Hexagonal footprint includes porch/rear; model inscribed.
Anchor = footprint ring vertex-mean (-76.7487275, 35.8640575), never the NRHP point
(-76.74871960199994, 35.86401213100004).

## Model / stages / palette / heights

Stage1 cottage block, high hip + two front cross gables; stage2 Gothic windows/door, cross-gable lancets; stage3 full-width porch with shed roof/columns/rails, cornice band, chimney (inferred), steps.
Heights eave 4.3 m / total 8.6 m (basis in sculpt.py SPEC note).
Gaps/inference flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 85000905 (independent judge J3, tranche-3; not the sculptor)

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Footprint (266.4 m2 hexagon, about 13.6x25.0 m in its 23/113-degree axes) is far larger and more offset than the modelled cottage plus porch (about 13.2x13.1 m), and ANG 122.5 is ~9.5 degrees off the footprint facade axis.
footprintProblem: too-big

Order of scores: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass = mean>=3.5, none<3, footprint>=3).

Evidence: NPS PDFs are not-digitized placeholders; judged against README NRHP summary/Plymouth walking-tour substitute and render. No photos viewed.
Massing/roof 3: 1.5-story cottage under a high hip is the right type, but the two front cross gables are token intersecting prisms with no gable walls; in the render the roof reads as one large dark hip with barely legible cross gables. Openings/bays 3: three-bay front with Gothic windows/door is documented in type, side/rear Gothic rhythm invented, and cross-gable lancets float on the front wall plane above the eave with no gable behind them. Features 2: full-width porch with shed roof, columns and rails is present, but the signature inverted fleur-de-lys sawnwork is omitted (admitted) and no Carpenter Gothic trim substitutes for it; chimney inferred. Materials/color 3: weatherboard documented but cream colour, dark roof and dark-green accent are inferred. Footprint fit 2: point-in-footprint identity is strong (score 90.0), yet the hexagon includes porch/rear/other area and the centred model neither fills nor aligns with it; placement within the polygon is unverified.
Regression/detail check: front windows are regular, Gothic points are consistent, no overlapping openings; silhouette defect is floating lancets and illegible cross gables rather than spurious ornament. Fix first: align/offset model to the footprint's 113-degree axis and front edge, give cross gables real gable walls, and add at least simplified sawnwork/trim.
