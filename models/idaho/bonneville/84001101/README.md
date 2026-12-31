---
nrhp_ref: '84001101'
name: Shane Building
state: idaho
county: bonneville
city: Idaho Falls
address: 381 N. Shoup Ave.
gers_id: cb67f903-366e-4d8d-9fcb-a16b5039c75b
overture_version: 1
status: finished
held_reason: null
lon: -112.0400388
lat: 43.4920844
eave_height_m: 8.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001101
sculpt: sculpt.py
anchor:
  lon: -112.0400388
  lat: 43.4920844
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000509033a891025cc0952133bcfebe454020aa3af592025cc044d32357fbbe4540aa99b51490025cc03fee1120f9be45403f9ea74b90025cc0b07be184f8be45403acd02ed8e025cc046cb2665f7be4540878153c48e025cc0999b6f44f7be4540ca5f10478d025cc0df69d729fbbe4540a1e69ab88b025cc0e9d7d64fffbe454057afc7e990025cc06fc3de7a03bf454021263cfc90025cc06a62cb3c03bf4540d9147e5f92025cc0efdcc545ffbe4540509033a891025cc0952133bcfebe4540
  bbox:
  - -112.0402196
  - 43.491921
  - -112.0397779
  - 43.4922937
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 84001101 — Shane Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate on stage-3 geometry).
Status held: independent judge stage-3 3/3/3/4/4 = 3.40 HELD, footprintProblem: none; stage-5 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

ca.1915 two-story red/rose brick Renaissance Revival Shane Building, terra-cotta band stepped parapet pedimented east entrance section, outset pilaster columns bays two second-story windows each, 1/1 sash north/east, terra-cotta entrance entablature lion/shield (plain), denticulated cornice impressed stars (plain), terra-cotta bands/sills, remodelled storefronts. Photo from east.

## Match decision

Exact-name point-in-footprint score111.9, L footprint 29x31m modelled main block + north wing following outline. Rejected bridal/First Security neighbours.
Candidate score 111.9, dist 0.0m, area 797.2m2, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.88 'The Shane Building'"].
Anchor = footprint ring vertex-mean (-112.0400388, 43.4920844), never the NRHP point [-112.03991868099996, 43.49207833400004].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 29.3x16.1 m on footprint axes (u at 151deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 8.8 m / total 9.8 m from nomination stories/dimensions and photo proportion.
Wall [0.56, 0.34, 0.26, 1], roof [0.28, 0.26, 0.24, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture brick — documented material colours, plain write_model, wall texture coloured from WALL (no beige stage texture).
Gaps: Star/lion ornament plain; storefronts simplified. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge largest discrepancy)

Entrance, entablature, shield and pediment moved to long street facade; paired upper windows between outset pilasters on long facade, short east face windows/storefront only, north wing differentiated with paired windows/pilasters/stepped parapet, dentil brackets.

## Judge reviews

# Independent judge — 84001101 Shane Building

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Entrance and pedimented section sit on the short east face while the photo's long street facade carries the entrance entablature and paired windows between outset pilasters, which are absent; L-plan blocks are undifferentiated.
footprintProblem: none

Exact-name L footprint modelled as main block plus north wing in rose brick with terra-cotta-coloured bands, seven south and six north upper windows, storefronts and a stepped parapet element.

Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Entrance/entablature/pediment now on the long street facade with paired windows between outset pilasters; remaining gap is token pediment/entablature projection and stray horizontal bands on the blank side wall.
footprintProblem: none
