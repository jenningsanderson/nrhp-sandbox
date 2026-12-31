---
nrhp_ref: '84000173'
name: Hayden, C. T., House
state: arizona
county: maricopa
city: Tempe
address: 3 W. 1st St.
gers_id: 4949b2f9-d281-4fc8-9054-f69d32fd240c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.94052319
lat: 33.42926169
eave_height_m: 4.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000173
sculpt: sculpt.py
anchor:
  lon: -111.94052319
  lat: 33.42926169
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000aa7a9ee433fc5bc0c17bfdffeeb640405bb164332cfc5bc086bf70f8eeb640409c72e0302cfc5bc0d68b46e3f5b6404015037f5333fc5bc07c88fce9f5b640407522c15433fc5bc0195932c7f2b640404b5b5ce333fc5bc0195932c7f2b64040aa7a9ee433fc5bc0c17bfdffeeb64040
  bbox:
  - -111.9406673
  - 33.4291678
  - -111.9401972
  - 33.4293797
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000173 — Hayden, C. T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

NPS inventory Section 7 + Photos 1 viewed (Monti's sign, adobe row). Single-story adobe L row house 80ft Mill Ave x 120ft First St, 13 rooms pre-1883 Mexican format, four 20ft-square rooms front Mill, zaguan main entry + flanking rooms west along First, courtyard enclosed west high wall, later second stories removed in 1924 restoration, restaurant use.

## Match decision

Chosen GERS `4949b2f9-d281-4fc8-9054-f69d32fd240c` v1, score 20.0, dist 20.0 m,
area 984.4 m², sources OpenStreetMap.
REASSIGNED: named Hayden Flour Mill + silos rejected; chosen 984m2 h4.3 L-bounding footprint west/south score20.0 dist20.0, documented 24.4x36.6m L convergence, modelled L shrunk within merged footprint. identity_held.
Anchor = footprint ring vertex-mean (-111.94052319, 33.42926169), never the NRHP point
(-111.93998233199994, 33.429322042000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled bounds u -13.8..30.7,
   v -10.8..13.4 m, u at 0°, roof/massing per nomination.
2. Openings/features: panelized (<=1.6 m) flat dark openings with proud trim
   backing on modelled walls only, denser regular rhythm incl. secondary
   elevations, doors/porches/bays as documented.
3. Refinement: bands/cornices/parapets, chimneys seated within total height,
   dormers/balconies/columns seated, signs lettering not modelled.

5. Stage-5 fix: pale flat roof slabs replaced by dark-earth flat roofs behind raised parapets with coping; curvilinear parapets on courtyard west wall and west end wall (documented); openings regularised to 20-ft room rhythm (four Mill Ave rooms, one opening per First St room, zaguan retained) with room-division pilasters; viga ends in roof material; blank sign panel, no lettering. Merged-footprint cap unchanged.

Palette WALL [0.84, 0.76, 0.62, 1] / ROOF [0.58, 0.5, 0.42, 1] / ACCENT dark glass [0.2, 0.18, 0.16, 1], TEXTURE stucco,
from documented materials above. Heights eave 4.2 m / total 5.4 m:
Eave 4.2/total 5.4m single-story adobe + parapet/vigas. Gaps/inference flagged in held_reason and match decision; unseen
elevations follow documented rhythm. Mapillary not used — NPS text/photos
(or cited substitute where flagged) were sufficient for massing/openings.

## Judge reviews

# Judge review — 84000173 Hayden, C. T., House

Independent judge (did not sculpt), Arizona tranche az8-6 (Maricopa). Evidence: cache-az8-6 Section 7 text + photos where digitized; README identity flags govern footprint caps (assumptive/reassigned/merged/thin-margin/complex/inferred capped below pass). Front and opposite renders of candidate.gltf compared with evidence and sculpt.py palette; renderer ignores wall texture, so materials judged from palette/texture choice in sculpt.py, openings checked visible in renders.

Scores: 3.5/3/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: modelled L shrunk within a merged 984 m2 footprint (reassigned, score 20.0, 20.0 m) with pale flat roof slabs over the adobe row wings
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Single-story adobe L along Mill Ave / First St, zaguan arch entry, courtyard west wall, parapet coping and viga ends match the documented 80x120 ft Mexican-format row house. Openings are sparse/small, Monti's signage lettering absent, and roof treatment is generic slab. Reassignment from the named flour mill/silos plus merged shrink caps footprint at 2.

## Regression / detail check
Regression/detail: opening rhythm regular, vigas seated in east wall, chimney seated; courtyard wall is a thin slab, no second-story remnants invented.

## Re-judge (stage-5, separate re-judge, az8-6)
Evidence: cache-az8-6 Section 7/photos, front+opposite renders of candidate.gltf (= rounds/stage-5.gltf), README palette/identity flags, sculpt.py openings/palette, stage-3 regression check. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps footprint below pass as before.
Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: modelled L shrunk within merged 984 m2 footprint (reassigned, score 20.0, 20.0 m) caps footprint fit
footprintProblem: merged
Critique: Dark-earth flat roofs behind raised parapets with coping replace pale slabs; curvilinear parapets on courtyard west/west end walls, openings regularised to 20-ft room rhythm with division pilasters, zaguan retained, viga ends in roof material, blank sign panel. Single-story adobe L matches 80x120 ft Mexican-format evidence. Merged/reassigned identity caps footprint at 2.
Regression/detail check: vs stage-3: room-rhythm regularisation is evidence-based, vigas seated, no second-story remnants invented; signage lettering absent.
