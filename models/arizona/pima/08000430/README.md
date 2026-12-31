---
nrhp_ref: 08000430
name: Catalina American Baptist Church
state: arizona
county: pima
city: Tucson
address: 1900 N. Country Club Rd.
gers_id: 65af797c-60ad-4bc6-9eed-e954550730b2
overture_version: 2
status: held
held_reason: 'identity_held: NRHP point offset ~179m from named sanctuary; point-in
  candidate rejected as later complex'
lon: -110.92658851
lat: 32.24534714
eave_height_m: 9.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000430.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000430.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000430
sculpt: sculpt.py
anchor:
  lon: -110.92658851
  lat: 32.24534714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000506969134cbb5bc0429eb877681f4040de0610994dbb5bc02d7d433c6d1f4040e921bf234fbb5bc059e08673681f4040f61acc704dbb5bc091a9ccde631f4040020ea14a4dbb5bc08b8a389d641f404014d852f64cbb5bc085c7c8a3651f4040506969134cbb5bc0429eb877681f4040
  bbox:
  - -110.9267053
  - 32.2452353
  - -110.9265183
  - 32.2455211
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: 'identity_held: NRHP point offset ~179m from named sanctuary; point-in
    candidate rejected as later complex'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000430 — Catalina American Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1960-61 Catalina American Baptist sanctuary: diamond plan 108ft long N-S x 54ft wide at centre, thin-shell concrete hyperbolic-paraboloid roof from near floor at centre to >30ft at each end, exposed-aggregate concrete side walls near centre, 5 steel columns at each end, steel-framed glass window walls, small flat-roof trapezoidal auxiliaries east. Section 7 read; Photos PDF fetched, text-led.

## Match decision

Chosen GERS `65af797c-60ad-4bc6-9eed-e954550730b2` v2, score 25.0, dist 178.5 m,
area 275.2 m², sources OpenStreetMap, Overture name 'Catalina American Baptist Church'.
identity reassigned by exact name + documented diamond dimensions: chosen 'Catalina American Baptist Church' 178.5m from NRHP point, area 275.2m2, bbox 18x32m matching 108x54ft diamond (area ~272m2); point-in-footprint 529.9m2 candidate rejected as 2005 multipurpose complex/offset-point building. identity_held: NRHP point offset ~179m from named sanctuary footprint.
Anchor = footprint ring vertex-mean (-110.92658851, 32.24534714), never the NRHP point
(-110.92709210299995, 32.24708311200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 16.5×33 m on footprint axes
   (u at 0°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.78, 0.74, 0.68, 1], roof [0.82, 0.8, 0.76, 1], accent [0.35, 0.48, 0.52, 1], texture stucco —
chosen to read as documented material, not generic tan. Heights eave 9.5 m /
total 10.2 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Stage 5 fix round (az7-0)

5. Stage 5 fix (judge 4/3/3/3/4=3.40 HELD): glass window walls now panelized dark-glass segments with steel mullion columns on all four diamond edges, each panel rising to the shell height at its position, replacing the low blue prism/solid base; exposed-aggregate side walls as four centre blocks; east auxiliaries shrunk to small trapezoidal flat-roofed prisms (2.7 m) subordinate to the sanctuary; shell end rise moderated (max 9.0 m). Accent darkened to dark glass. Regression vs stage 3: diamond plan, hypar silhouette and five end columns kept; no invented cross/spire. Palette wall exposed aggregate, roof pale concrete shell, accent dark glass, trim steel.

## Judge reviews

# Judge review — 08000430 Catalina American Baptist Church (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: east auxiliary blocks are oversize blank boxes and the steel-framed glass window walls are reduced to a low blue prism, so the sanctuary reads as a pointed sail over a solid base.
footprintProblem: none

Critique: Diamond plan and hyperbolic-paraboloid shell rising to both ends are genuinely captured — the defining silhouette — on an exact-name footprint whose 18x32 m bbox matches the documented 108x54 ft diamond (point ~179 m off, identity_held, point-in candidate rightly rejected). End columns (five each) are present. Exposed-aggregate side walls, glass walls rising to the shell, and small trapezoidal auxiliaries need refinement; concrete palette is plausible, accent blue too saturated.

Regression/detail check: No window-regularity regression (glass walls are continuous as documented); detail check: no invented cross/spire/chimney, shell end points are exaggerated.

## Re-judge after stage-5 fix (az7-0, separate critical judge)

Evidence: nomination Section 7 + Photos PDF from cache-az7-0 (text-only where photos not digitized), stage-5 candidate.gltf render compared with stage-3 render, README stage-5 palette (materials scored from palette/README). Scores massing/openings/features/materials/footprint-fit.

Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: east auxiliaries remain boxy trapezoidal blocks and the dark glass walls are heavier/more solid than steel-framed glazing, slightly overwhelming the thin shell
footprintProblem: none

Critique: Stage-5 fix verified: panelized dark-glass window walls with steel mullions on all four diamond edges rise to shell height, replacing low blue prism/solid base; exposed-aggregate centre side walls, auxiliaries shrunk subordinate, shell end rise moderated. Diamond plan and hyperbolic-paraboloid silhouette remain the defining read on the exact-name footprint matching documented dimensions.

Regression/detail check: Regression vs stage 3: diamond plan, hypar silhouette and five end columns kept; detail check: continuous glass as documented, no invented cross/spire/chimney, shell points still slightly exaggerated.
