---
nrhp_ref: '83003476'
name: Humbert, William K., House
state: arizona
county: maricopa
city: Phoenix
address: 2238 N. Alvarado Rd.
gers_id: c1796410-3715-4e13-b439-415f81bc96d0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0713385
lat: 33.4727556
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003476.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003476.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003476
sculpt: sculpt.py
anchor:
  lon: -112.0713385
  lat: 33.4727556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005193cfe190045cc03e92921e86bc4040914e136c92045cc0be839f3880bc4040576aacb390045cc0d122dbf97ebc404016af68298f045cc080b56ad784bc40405193cfe190045cc03e92921e86bc4040
  bbox:
  - -112.0714369
  - 33.472625
  - -112.0712379
  - 33.472843
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003476 — Humbert, William K., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

NPS Text Section 7 + Photos 1-3 viewed (main facade looking west, entry detail, rear west sun porch). Spanish Colonial Revival by Green: white-painted brick broad walls small rectangular windows, low-pitched hipped red clay mission tile roof, dark-stained shallow overhangs heavy rounded rafter ends, two-story irregular T-plan, paired four-light casements white, pair tall narrow arched second-floor windows above arched front door, wrought-iron grilles + balconet east bedroom front, arched doorway stone jamb blocks/voussoirs parabolic extrados, heavy stained 12-panel door, French doors elsewhere, enclosed second-floor rear sun porch.

## Match decision

Chosen GERS `c1796410-3715-4e13-b439-415f81bc96d0` v2, score 38.0, dist 2.0 m,
area 230.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Score38.0 dist2.0 area231, margin only 3.3 over southern neighbour 199m2; front-east/T-plan convergence. identity_held (small margin).
Anchor = footprint ring vertex-mean (-112.07133850, 33.47275560), never the NRHP point
(-112.07130522499995, 33.472631302000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -10.4..10.4,
   v -6.8..6.8 m, u at 66°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: window density/size cut to documented broad white-brick walls with small paired four-light casements (front/sides/rear sparse, 0.42-0.6 m); arched door + tall narrow pair retained; dark overhang/balconet in roof/trim material (accent = glass only).

Palette WALL [0.92, 0.9, 0.84, 1] / ROOF [0.6, 0.3, 0.2, 1] / ACCENT dark glass [0.18, 0.2, 0.22, 1], TEXTURE brick,
from documented materials above. Heights eave 6.4 m / total 8.6 m:
Eave 6.4/total 8.6m two-story + low-pitched hip tile roof. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 83003476 Humbert, William K., House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3.5/3/3.5/4/2.5 = 3.30
Verdict: HELD
Largest discrepancy: window density and size contradict the documented broad white-brick walls with small rectangular windows; identity thin-margin (margin 3.3 over southern neighbour)
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Low-pitched hipped red mission-tile roof, white walls, T-plan rear stem/enclosed sun porch, arched front door with tall narrow arched pair above, balconet deck, dark overhang band and rafter brackets are all present and palette is the strongest in the tranche. Paired four-light casements and wrought-iron grilles are lost, and both renders are over-windowed. Thin margin caps footprint at 2.5.

## Regression / detail check
Regression/detail: openings regular but too many/large is a detail regression against evidence; arched pair and balconet seated, chimney seated.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/4/3.5/4/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity thin margin (3.3 over southern neighbour) caps footprint fit despite passing mean
footprintProblem: none
Critique: Window density/size now match documented broad white-painted brick walls with small paired four-light casements; arched door, tall narrow arched pair above, balconet, dark overhang/rafter brackets and low-pitched red mission-tile hip retained. Palette remains strongest in tranche. Thin-margin identity caps footprint at 2.5, so HELD despite mean 3.50.
Regression/detail check: vs stage-3: over-windowing regression reversed (tri count down), openings regular and sparse as documented; arched pair/balconet/chimney seated.
