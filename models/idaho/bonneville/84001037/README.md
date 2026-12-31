---
nrhp_ref: '84001037'
name: Farmers and Merchants Bank Building
state: idaho
county: bonneville
city: Idaho Falls
address: 383 W. A St.
gers_id: 3e370fd2-fc30-477c-88fc-b50905a4d142
overture_version: 2
status: finished
held_reason: null
lon: -112.0408794
lat: 43.4920568
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001037
sculpt: sculpt.py
anchor:
  lon: -112.0408794
  lat: 43.4920568
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000090a740c1a0025cc061b8848dfcbe4540331070ad9b025cc0b07be184f8be454004615dcb9a025cc04a4edce0fabe4540855be3d89f025cc0fb8a7fe9febe454090a740c1a0025cc061b8848dfcbe4540
  bbox:
  - -112.0410617
  - 43.4919592
  - -112.0406979
  - 43.4921543
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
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

# 84001037 — Farmers and Merchants Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1896-97, remodelled 1911-21, two-story brick (cream to dark burnt red), concrete cap/cornice painted dark, second-story 1/1 sash row, three bays north five west, brick pilasters between window sets, street display windows, double-door entries. Photo from north (corner).

## Match decision

Point-in-footprint score90 dist0; adjacent unnamed/Yummy House candidates 0.9/3.3m rejected as neighbouring storefront blocks, point lies in chosen 28.5x9.3m block. North 90ft lot matches long dimension.
Candidate score 90.0, dist 0.0m, area 258.8m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-112.0408794, 43.4920568), never the NRHP point [-112.04078273699997, 43.49198043000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 28.4x9.3 m on footprint axes (u at 151deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 7.8 m / total 8.6 m from nomination stories/dimensions and photo proportion.
Wall [0.45, 0.25, 0.18, 1], roof [0.26, 0.24, 0.22, 1], accent [0.72, 0.62, 0.5, 1], texture brick — documented material colours, wall baseColorFactor readable.
Gaps: Mezzanine sign band plain; pilasters as shallow boxes on long faces. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 84001037 Farmers and Merchants Bank Building

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Second-story windows are single sash where the photo shows paired/grouped sash between pilasters, and the north long face has upper windows only with no storefront.
footprintProblem: none

Long two-story dark burnt-red brick block (28.4x9.3 m, point-in-footprint) with five long-face bays, three-bay end, display windows, pilaster strips and concrete cap/cornice bands reads as the corner bank in the north photo.
