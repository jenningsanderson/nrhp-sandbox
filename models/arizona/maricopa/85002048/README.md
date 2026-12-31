---
nrhp_ref: '85002048'
name: Bayless, J. B., Store No. 7
state: arizona
county: maricopa
city: Phoenix
address: 825 N. 7th St.
gers_id: 54e68324-00c9-4906-b1fe-f95b63c99b28
overture_version: 1
status: finished
held_reason: null
lon: -112.06478199
lat: 33.45733579
eave_height_m: 5.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002048.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002048.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002048
sculpt: sculpt.py
anchor:
  lon: -112.06478199
  lat: 33.45733579
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000fd2a65be28045cc0c1e677f585ba4040d795856522045cc044696ff085ba4040ad16d86322045cc02afb534f8bba40402fdb4e5b23045cc02afb534f8bba40409b1b785a23045cc0295140248dba4040094c4cbc28045cc0110f72288dba4040686b8ebd28045cc0ae9d280989ba4040fd2a65be28045cc0c1e677f585ba4040
  bbox:
  - -112.0649868
  - 33.4572125
  - -112.064599
  - 33.4574328
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002048 — Bayless, J. B., Store No. 7

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1928 1-story wire-cut brick grocery 120x100ft, flat rolled roof, decorative/stepped brick parapet, concrete lintels/finials on pilasters, signage tablets, 3 storefront bays large glass, multilight clerestories, 2 original doors N/W. Text PDF not digitized; form+photo in Photos PDF read/viewed. Mapillary not used.

## Match decision

Chosen GERS `54e68324-00c9-4906-b1fe-f95b63c99b28` v1, score 90.0, dist 0.0 m,
area 840.0 m², height 6.9, sources ['OpenStreetMap', 'USGS Lidar'].
identity confident point-in-footprint; L footprint modelled as two joined rects. Anchor = footprint ring vertex-mean (-112.06478199, 33.45733579),
never the NRHP point (-112.06472464999996, 33.45726525900005).

## Model / stages / palette / heights

1. Massing: explicit rects [(-18.8, 16.8, -13.4, 4.3, 5.6, 6.2, 'flat'), (-18.8, 11.3, 4.3, 10.5, 5.6, 6.2, 'flat')] (u=east, v=north, metres from anchor) within footprint bbox; roof form per evidence, pale inset flat roofs where flat.
2. Openings: regular dark strip-panel rhythm on all modelled elevations incl. secondary, storefront/loading glazing on front face, no bay overlap.
3. Refinement: parapet/bands, pilasters/canopies/marquee/portal/tower as documented in sculpt.py; lettering not modelled; no invented chimneys (photo chimney only where flagged).

Palette wall [0.55, 0.32, 0.24, 1] roof [0.78, 0.76, 0.7, 1] accent dark glass only, texture brick.
Heights eave 5.6 m / total 6.2 m from stories/form + photo proportion.
Gaps/inference flagged in held_reason and evidence above.

## Judge reviews

# Judge — 85002048 (Arizona az8-8, Maricopa)

Scores: 4/3/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Generic clerestory panels on every elevation and signage band overlapping storefront glazing; stepped parapet/finials only approximated
footprintProblem: none

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex/inferred README flags cap footprint below pass.

## Critique
1-story L flat-roof brick grocery massing, 3 N storefront bays, clerestories, pilaster finials and signage tablet are present; identity confident point-in-footprint, L modelled as two rects. Brick palette correct in README (wall texture renders pale in PNG renderer, judged from palette).

Evidence checked: nomination Section 7/form and photos from cache-az8-8, README palette/held_reason, sculpt.py openings/features, front and opposite renders of candidate.gltf (wall texture renders pale in the PNG renderer; materials judged from README palette/glTF materials).

## Regression / detail check
Window/opening regularity: panels are regular in spacing but generic bowtie/X-shaped dark panels are repeated on secondary/rear elevations and in places overlap storefront glazing — complexity without elevation-specific evidence, a regression/detail defect. Bay rhythm is therefore only approximate. Silhouette detail: parapet/canopy/marquee/tower/portal/chimney elements noted in critique were checked against form/photo; no statue-vs-spire confusion except tower/beacon and portal simplifications where flagged; signage lettering is not modelled (sign panels/bands only, acceptable if panel placement is right); no invented chimneys except photo-flagged chimney where present; dormers are not documented and none should be added.
