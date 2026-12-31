---
nrhp_ref: '83003456'
name: Concrete Block House
state: arizona
county: maricopa
city: Phoenix
address: 640 N. 6th Ave.
gers_id: 4d5920cd-cec3-4e25-9c8d-704744b637b3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.08167748
lat: 33.4561541
eave_height_m: 3.7
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003456.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003456.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003456
sculpt: sculpt.py
anchor:
  lon: -112.08167748
  lat: 33.4561541
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b2f336363b055cc02d46b82462ba40409c7521b138055cc02d46b82462ba40409c7521b138055cc05b62c0ed64ba4040b2f336363b055cc05b62c0ed64ba4040b2f336363b055cc02d46b82462ba4040
  bbox:
  - -112.081739
  - 33.4561201
  - -112.0815852
  - 33.4562051
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83003456 — Concrete Block House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

Inventory form in Photos PDF Section 7 + inset photo (Text not digitized). Vernacular Neoclassical concrete-block cottage square plan, cut-away porch, asphalt-shingled hipped roof bellcast eaves, bellcast hipped dormer pair louvered ventilators flanking boarded light, wood-shingle dormer face, 1/1 double-hung concrete lintels/sills, porch concrete-block pillar SE corner + cast Tuscan columns corners/centre front, rear sleeping porch enclosed wood siding, rear + NE additions wood siding.

## Match decision

Chosen GERS `4d5920cd-cec3-4e25-9c8d-704744b637b3` v2, score 28.7, dist 11.3 m,
area 134.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest <=25m assumptive score28.7 dist11.3 area134 square-plan convergence. identity_held.
Anchor = footprint ring vertex-mean (-112.08167748, 33.45615410), never the NRHP point
(-112.08146366199998, 33.456110204000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -6.1..9.0,
   v -4.2..6.0 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: hip roof now over square main cottage only; NE wood-siding extension differentiated (trim walls, own lower hip) and cut-away porch gets its own shed roof. Dormer per cache text is ONE bellcast hipped dormer with a PAIR of louvered ventilators flanking a boarded light — modelled as wide dormer with two louver panels + boarded (non-glass) centre light, not two dormers. Identity cap unchanged.

Palette WALL [0.81, 0.77, 0.69, 1] / ROOF [0.4, 0.35, 0.3, 1] / ACCENT dark glass [0.17, 0.19, 0.21, 1], TEXTURE ashlar,
from documented materials above. Heights eave 3.7 m / total 6.3 m:
Eave 3.7/total 6.3m cottage + hipped roof/dormer. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 83003456 Concrete Block House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: only one bellcast hipped dormer modelled versus the documented dormer pair flanking a boarded light, and the hip roof stretches over the NE addition making a long rectangle of a square-plan cottage
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Cut-away porch with SE concrete-block pillar and Tuscan columns, bellcast eaves, rear enclosed sleeping porch and NE extension are present. Openings regular with concrete lintel/sill rhythm implied by trim. Assumptive nearest (score 28.7, 11.3 m, square-plan convergence) caps footprint at 2.5.

## Regression / detail check
Regression/detail: windows regular, porch columns seated deck-to-roof, chimney seated; missing second dormer is a silhouette detail loss.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity assumptive nearest caps footprint fit; concrete-block material still generic ashlar
footprintProblem: none
Critique: Hip roof now over square main cottage only, NE wood-siding extension differentiated with own lower hip, cut-away porch shed roof, and the single wide bellcast dormer correctly carries a pair of louver panels flanking a boarded centre light (cache text) rather than two dormers. SE block pillar/Tuscan columns retained. Assumptive nearest (score 28.7, 11.3 m) caps footprint at 2.5.
Regression/detail check: vs stage-3: roof separation restores square plan without new irregular openings; porch columns seated, chimney within total.
