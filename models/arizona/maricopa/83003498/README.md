---
nrhp_ref: '83003498'
name: San Carlos Hotel
state: arizona
county: maricopa
city: Phoenix
address: 202 N. Central Ave.
gers_id: 92aa73b6-0d1d-49bf-872e-9d9670c7b1de
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07414036
lat: 33.45058003
eave_height_m: 23.5
total_height_m: 27.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003498.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003498.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003498
sculpt: sculpt.py
anchor:
  lon: -112.07414036
  lat: 33.45058003
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000026547078c1045cc08c587a23a9b9404076340ef5bb045cc0eb8ec536a9b94040419479f5bb045cc0a9296e81a9b94040b2f09afcbb045cc040129b34b2b94040931337b8be045cc0b157b329b2b9404016962eb3be045cc0d10c3dbdadb9404032755776c1045cc0fa8beabeadb9404026547078c1045cc08c587a23a9b94040
  bbox:
  - -112.0743085
  - 33.4504742
  - -112.073972
  - 33.4507509
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003498 — San Carlos Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

NPS Text Section 7 + Photos viewed. Seven-story Renaissance Revival Hotel San Carlos 1928, reinforced concrete scored as masonry, NW corner Central/Monroe, entries east Central + south Monroe recessed off-centre segmental arches, storefronts recessed entries display windows transoms cornice/canopy, entry bays pilasters/entablature 2nd-3rd, balconies above 4th on console brackets, terra-cotta floral panels below 2nd windows, pilasters three asymmetric bays to elaborate 7th, rectangular windows symmetric, terra-cotta insets between 7th windows, continuous cornice, bracketed crowning cornice dentils, original penthouse above 7th, basement/floor 98x138ft.

## Match decision

Chosen GERS `92aa73b6-0d1d-49bf-872e-9d9670c7b1de` v1, score 27.9, dist 12.1 m,
area 712.3 m², sources OpenStreetMap, USGS Lidar.
Nearest <=25m assumptive score27.9 dist12.1 area712 L-footprint (south block + NE tower, NW notch); documented 42m depth exceeds this partial/overlapping footprint, modelled dims shrunk to footprint and flagged. identity_held, merged/partial footprint.
Anchor = footprint ring vertex-mean (-112.07414036, 33.45058003), never the NRHP point
(-112.07384208399998, 33.45058458500006).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -16.0..16.0,
   v -12.1..19.3 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: inner-notch elevations populated — notch walls (north wall of south block, west wall of NE block) now carry regular openings every floor plus ground floor (win outward test pointed at notch centre; previously panels flipped inside wall, hence blank); terra-cotta insets as trim panels, penthouse openings added. Partial-footprint identity cap unchanged.

Palette WALL [0.84, 0.78, 0.68, 1] / ROOF [0.62, 0.56, 0.48, 1] / ACCENT dark glass [0.14, 0.16, 0.18, 1], TEXTURE ashlar,
from documented materials above. Heights eave 23.5 m / total 27.5 m:
Eave 23.5/total 27.5m seven stories + crowning cornice/penthouse; Overture h28.4 corroborates. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 83003498 San Carlos Hotel

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: partial/merged footprint shrinks the documented 42 m depth into an L with NW notch, and inner-notch elevations are blank in the opposite render
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Seven-story Renaissance Revival massing, storefront panels with cornice, entry-bay balconies on brackets, terra-cotta inset panels, crowning cornice and penthouse are present; height corroborated by Overture h28.4. Recessed segmental-arch entries and pilaster/entablature articulation are weak, signage lettering absent. Assumptive nearest (score 27.9, 12.1 m) on a partial footprint caps footprint at 2.

## Regression / detail check
Regression/detail: upper window grid regular with no overlap regression; balconies/cornices seated, penthouse seated on roof.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/4/3.5/3.5/2 = 3.30
Verdict: HELD
Largest discrepancy: partial/merged footprint shrinks documented 42 m depth into an L with NW notch, capping footprint fit
footprintProblem: merged
Critique: Inner-notch elevations now populated with regular openings every floor plus ground floor in opposite render; terra-cotta insets as trim panels and penthouse openings added. Seven-story Renaissance Revival massing, storefront cornice, entry-bay balconies, crowning cornice and penthouse retained; recessed segmental-arch entries/pilaster articulation still weak, signage absent. Assumptive partial footprint caps footprint at 2.
Regression/detail check: vs stage-3: notch fix is regular grid completion, no overlap regression; balconies/cornices/penthouse seated.
