---
nrhp_ref: '85002083'
name: Dawson Couty Jail
state: georgia
county: dawson
city: Dawsonville
address: HW 53
gers_id: 36b3c652-c1ea-4757-be59-46c5b80a3113
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; exact-name candidate chosen over nearest unnamed
lon: -84.11994883
lat: 34.4215903
eave_height_m: 6.1
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002083
sculpt: sculpt.py
anchor:
  lon: -84.11994883
  lat: 34.4215903
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a86219d1ac0755c0f827a72cf935414095360b6aae0755c009658632f93541409b520372ae0755c04e524fd5f335414090ad1d7bac0755c01296c2cdf3354140dd8f8076ac0755c016bd5301f7354140fb6074d4ac0755c0403c0103f7354140a86219d1ac0755c0f827a72cf9354140
  bbox:
  - -84.1200223
  - 34.4215028
  - -84.1199013
  - 34.4216674
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; exact-name candidate chosen over nearest unnamed
  sculptor_agent: f06ec53f-1097-44e6-ad82-463ea9ae87f6
  judge_agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002083 — Dawson Couty Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`,
`rounds/stage-5.gltf` (= candidate, fix round after judge).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1881 Italianate jail: red brick two-story 33x26ft, 20ft to wall top, hipped roof 8ft rise (asbestos, orig pine shingle), brick pilasters 4 front/back 3 sides, brackets under overhang, flat-arched lintels, 6/6 sash stone sills, iron grates upper (3 front/back,2 sides), front porch rebuilt 1979 (orig 4 Doric columns), transom/sidelight door, 1931 rear frame rooms, 1974 east one-story wing, chimneys removed. Photo 1 viewed.

## Match decision

REJECT nearest 0.9m/288.7m2 unnamed long block; chosen exact-name 'Old Dawson County Jail' 19.8m score42 area184.2 (core+porch/wings). Identity by name, identity_held. Chosen GERS `36b3c652-c1ea-4757-be59-46c5b80a3113` v2, score 42.0,
dist 19.8 m, area 184.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-84.11994883, 34.42159030), never the NRHP point
(-84.12021857599996, 34.42142857400006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) (-5, 5, -4, 4) (u0,u1,v0,v1) on footprint axes
   (u at -90.6°, front at +v inferred), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower/sign
   bands as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): east/rear wings shrunk and lowered so the two-story jail core dominates, with shed roofs and their own windows; brick pilasters on all four elevations, brackets under the overhang all round, flat-arched lintel/sill trim on the front upper windows.
   Regression check vs stage-3: no added complexity without evidence;
   unchanged massing/palette except as stated in this stage-5 note.

Heights eave 6.1 m / total 8.6 m from nomination form and
photo proportion. Palette wall [0.52, 0.26, 0.2, 1] roof [0.42, 0.4, 0.38, 1] accent [0.82, 0.79, 0.72, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS evidence
used as labelled above (text-only where photos not digitized).

## Judge reviews

# Judge review — georgia/dawson/85002083

Independent judge agent: 3c130870-5ee9-442d-a481-1cfcd2a11bce (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), rendered candidate.gltf with pipeline/render_gltf_png.py, compared render vs evidence. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: east/rear wings are oversize blank boxes that overwhelm the 33x26 ft two-story jail core, and bracketed eaves, pilasters and flat-arched lintels are only weakly readable
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Evidence: Section 7/survey text + photo 1 viewed. Hipped-roof red-brick core at documented plan size, upper iron-grated windows (three front), stone sills in kind, and one-story front porch on four columns are credible; ground-floor sparsity partly reflects documented alterations. Exact-name 'Old Dawson County Jail' candidate at 19.8 m, score 42, identity_held noted; footprint includes porch/wings. Regression/detail: upper windows regular, side window diamond-clipped by roof; chimneys correctly removed, no invented signage.

## Re-judge (stage 5, rj-ga5)
Independent re-judge agent: e2087cff-72cf-4041-b3e2-b403065d3ca4 (separate from sculptor f06ec53f-1097-44e6-ad82-463ea9ae87f6 and first judge 3c130870-5ee9-442d-a481-1cfcd2a11bce). LOCAL ONLY.
Method: read nomination Section 7/description and photos from cache-ga5 (text-only where Photos PDF not digitized), viewed stage5-renders/contact.png and per-ref stage-5 render vs nomination photo, verified candidate.gltf hash equals rounds/stage-5.gltf and differs from stage-3. Wall texture renders beige in that PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: steep oversize hipped/pyramid roof with deep eaves still overwhelms the 33x26 ft two-story jail core, and east/rear wings remain blank-ish boxes despite shrinking
footprintProblem: none

Section 7/survey text + photo 1: brick core, three upper front windows, pilasters, brackets, lintel trim and one-story porch on columns are readable and improved over stage 3; wings lowered with own windows. Red-brick/light-trim palette plausible in spec. Regression/detail: upper windows regular; side openings diamond-clipped by roof, chimneys correctly absent, no invented signage.
