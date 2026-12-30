---
nrhp_ref: 96000398
name: Yamase Building
state: hawaii
county: Kauai
city: Waimea
address: 4493 Moana Rd.
gers_id: 1dd4c419-8cdb-4479-9b16-37c70120bbf3
status: held
held_reason: 'identity assumptive: nearest footprint 30.2m, isolated (next 284m+),
  rounded corner not in footprint'
lon: -159.66911729999998
lat: 21.957437925
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000398.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000398.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000398
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: 'identity assumptive: nearest footprint 30.2m, isolated (next 284m+),
    rounded corner not in footprint'
  sculptor_agent: d1450ceb-3594-4fe6-a9ee-abc3c54b365c
  judge_agent: 7278b82d-11cd-421b-bfde-cd514a4d664b
  fix_agent: 94e2b300-ae62-498e-9fdf-68c5e47cb629
  rejudge_agent: 3b1815fb-5f6e-4a86-88c1-887b8446f0c1
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.66911729999998
  lat: 21.957437925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f42e83d668f563c05d8c81751cf5354038407ad469f563c06ec328081ef5354011fddafa69f563c0acd914d918f53540cdebe3fc68f563c07123c04417f53540f42e83d668f563c05d8c81751cf53540
  bbox:
  - -159.669187
  - 21.9573863
  - -159.6690476
  - 21.9574895
publishable: false
---

# 96000398 — Yamase Building

Hand-sculpted individually from nomination Section 7 + photos (cached NPS
PDFs; no re-fetch). `sculpt.py` is clean and standalone: no arguments, no
stage parameter, writes `candidate.gltf` beside itself, footprint embedded
via `footprint_from_wkb` about the vertex-mean anchor (never the NRHP
locator point). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement);
final script builds stage 5 exactly (candidate 329829 bytes, sha256
`ae35fae976bb2365cd4079693c2e89ac5f81401b6fa88e2fceebab47ed5e68ac`, verified equal to `rounds/stage-5.gltf`). Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination photos;
renderer painter-sorting artifacts on large quads are not geometry.

## Match decision

Nearest candidate 1dd4c419, 30.2 m from NRHP point, 114.6 m2 plain rectangle 12.8x9.0 m (min-rect), next candidate 284 m+ away, isolated. Size/position converge with a two-story corner commercial block and nothing else is near, so accepted as assumptive-flagged. The rectangle does not capture the rounded corner; the rounded balcony block and cantilevered roof are sculpted over it per nomination/photos, so model projection intentionally departs from the footprint at the corner.

## Evidence (Section 7)

- "form of the building follows the curvature of the corner, creating a rounded two-story block, topped by a rectangular wood shingle gable roof with small hip ends, cantilevering approximately 20 feet from the first floor supporting wall at the corner"
- "tongue-and-groove gable end walls feature wood louvered vents"
- "balcony... cantilevered approximately 6 feet... Thin wood posts and railing are suspended from the large roof overhang... in the same manner as the verandah of a Japanese home"
- "six-over-six windows and paned sliding doors reminiscent of Japanese shoji doors"
- "commercial level features two over two double hung windows and double doors to two different commercial spaces"

Photos PDF pp.1,3,5 viewed (3 photos): rounded corner balcony with white railing and thin posts to deep eave, gable louver vent, storefront double doors/windows, exterior stair on side street, side extension. Balcony deck is at the upper floor in photos (text wording differs); photos followed.

## Stages

1 massing: ground commercial block, upper block with rounded corner set back for balcony, balcony deck, rectangular gable roof with small hip ends cantilevering over corner. 2 openings/features: balcony posts + railing, two commercial double doors + 2/2 windows, shoji-like sliding doors, 6/6 windows, louvered gable vents. 3 materials/refinement: exterior side stair, story band, concrete footing band. 4 judge gate: HELD 3.20 (3.5/3.0/4.0/3.0/2.5) - roof cantilever an oversized slab (17.8x13.9 m extent) obscuring the rounded balcony, balcony wrap partial, upper bays uneven (see JUDGE.md). 5 fix: roof pulled back to the photo eave depth (eave rectangle 14.05x10.25 m in plan, ~0.6 m past walls/deck on every side; deep cantilever only diagonally at the rounded corner, ~4.6 m from curved upper wall to rectangular roof corner, not a full slab); upper walls inset 1.85 m (6 ft) behind the deck edge on both street faces so the balcony wrap and rounded corner read on both faces, with balustrade, evenly spaced thin posts to the eave, and even upper bays (four shoji-like doors on the long face, two on the gable-end face, 6/6 windows on the arc chords); ground corner rounded to the deck outline with a corner storefront door. Model world extent now 15.9x13.0 m (incl. side stair) vs 17.8x13.9 m at stage 3 and 14.4x11.4 m footprint extent.

## Palette / heights

Tongue-and-groove wood walls (clapboard texture, warm grey), wood-shingle roof (dark brown-grey), white balcony railing/posts (trim), dark glazing. B&W photos; wall hue inference. Eave 6.6 m, total 9.2 m.

## Gaps / inference

Assumptive match + footprint mismatch flagged above; rounded-corner radius, balcony wrap sides, and roof cantilever scaled from photos/text (6 ft balcony modelled; the text's ~20 ft corner cantilever is not literally reachable within the footprint and is represented by the diagonal corner projection at photo eave depth), not surveyed; side extension in photo 3 of 3 explicitly not separately modelled (judge allowed noting the omission); heights from two-story photo proportion. Pending independent re-judge of stage 5.

## Judge reviews

# Independent Judge — 96000398 Yamase Building

- Sculptor agent: d1450ceb-3594-4fe6-a9ee-abc3c54b365c
- Judge agent: 7278b82d-11cd-421b-bfde-cd514a4d664b (independent)
- Method: Section 7 read first (text PDF continuation p.1: two-story
  tongue-and-groove, rounded corner block, rectangular wood-shingle gable
  roof with small hip ends cantilevering ~20 ft at corner, balcony
  cantilevered ~6 ft on thin posts + railing suspended from roof overhang,
  louvered gable vents, 6/6 windows + shoji-like sliding doors, commercial
  2/2 windows + double doors to two spaces); photos PDF pp.1,3,5 viewed
  (rounded balcony with white railing/thin posts, gable vent, storefronts,
  exterior side stair, side extension); candidate rendered with
  pipeline/render_gltf_png.py vs photos; footprint vs candidates.json
  (1dd4c419, 30.2 m, 114.6 m2, extent 14.4x11.4 m, 4-vert rectangle);
  README read last.

## Assessment
- Massing: two-story block, rounded corner, balcony deck and cantilevered
  gable/hip roof all present, but the roof is an oversized triangular slab
  (model extent 17.8x13.9 m vs 14.4x11.4 m footprint) that swamps the upper
  story and balcony in render; photo eave is deep but proportionate.
- Openings: storefront double doors, 2/2 and 6/6 windows, shoji-like doors
  present but dark/irregular; upper windows partly hidden behind balcony
  and roof slab.
- Features: rounded-corner balcony with railing + thin posts is the
  signature element and is modelled, though wrap reads partial from the
  render angle; louvered gable vents and exterior stair present; side
  extension (photo 3) not separately modelled.
- Materials: tongue-and-groove walls, dark shingle roof, white railing —
  plausible from B&W photos; wall hue inferred.
- Footprint fit: plain rectangle does not capture the rounded corner, so
  the model intentionally departs from it at the corner — architecturally
  right, but combined with the roof overshoot the projection is well
  outside the footprint on multiple sides.

## Regression / detail check
Rounded-corner silhouette present but under-reads against the roof slab;
balcony posts/railing correct in kind (thin, suspended) — keep; window
regularity uneven vs the photo's even upper bays; no false front (correct —
nomination stresses this building is NOT false-front style).

Final scores: 3.5/3.0/4.0/3.0/2.5 = 3.20
Largest discrepancy: roof cantilever slab is far larger than the photo's
deep-but-proportionate eave, obscuring the rounded balcony corner that is
the building's defining feature, and pushing the model well outside the
rectangular footprint.
Identity: assumptive — nearest candidate 30.2 m from the NRHP point, next
284 m+ away, size plausible for the block; isolation supports it but it is
unverified, and the rectangle's failure to show the rounded corner means
the footprint cannot corroborate identity. Identity doubt is separate from
the model-quality scores above.
Verdict: **HELD**
Fix instructions: pull the roof back to the photo eave depth (keep the
~20 ft corner cantilever only at the corner, not as a full slab), make the
balcony wrap and rounded corner read clearly on both street faces with even
upper bays, and add the side extension or explicitly note its omission.

## Independent re-judge — stage 5

- Re-judge agent: 3b1815fb-5f6e-4a86-88c1-887b8446f0c1 (independent; sculptor
  d1450ceb, stage-3 judge 7278b82d, stage-5 fixer 94e2b300 — none of these)
- Method: JUDGE.md/README stage-5 read; Section 7 text (two-story
  tongue-and-groove, rounded corner block, rectangular wood-shingle gable
  roof with small hip ends cantilevering ~20 ft at the corner, balcony
  cantilevered ~6 ft on thin posts + railing suspended from roof
  overhang, louvered gable vents, 6/6 windows + shoji-like sliding doors,
  commercial 2/2 windows + double doors to two spaces) and photos
  pp.1,3,5 viewed (rounded balcony wrap with white railing/thin posts to
  deep eave, gable vent, storefronts, exterior side stair, rear/side
  extension); candidate (= stage-5, hash-identical) and stage-3 rendered
  with pipeline/render_gltf_png.py and viewed; footprint vs
  candidates.json (1dd4c419, 30.2 m from NRHP point, 114.6 m2, extent
  14.4x11.4 m, 4-vert rectangle, next candidate 284 m+ away). Model
  extent now 15.87x12.95 m incl. stair, height 9.2 m, vs stage-3
  17.8x13.87 m.
- Massing 3.5: two-story rounded-corner block with balcony wrap on both
  street faces and roof pulled back to photo eave depth (deep cantilever
  now diagonal at the corner only, not a full slab); roof still dominates
  the isometric render but is proportionate to the photos' deep eave.
  Rear/side extension (photo p.5) still omitted, explicitly noted.
- Openings 3.5: commercial double doors + 2/2 windows, even upper bays
  of shoji-like doors and 6/6 windows on the arc, corner storefront door;
  upper glazing reads dark/oversized and partly behind posts/roof.
- Features 4.0: rounded balcony with balustrade and evenly spaced thin
  posts to the eave now reads clearly on both faces — the signature
  element; louvered gable vent and exterior side stair present.
- Materials 3.0: dark wood-shingle roof, white railing/posts, dark
  glazing match photos; wall hue inferred from B&W and renders uniform
  warm grey vs the photos' lighter siding.
- Footprint fit 3.5: ground block follows the 12.8x9.0 m rectangle with
  the corner rounded inside it; roof eave overshoots ~0.6 m and the stair
  sits outside, both architecturally justified. Rectangle cannot
  corroborate the rounded corner.

Re-judge scores: 3.5/3.5/4.0/3.0/3.5 = 3.50
Largest discrepancy: omitted rear/side extension and a roof that, while
now at photo eave depth, still visually swamps the upper story in
isometric render; the text's ~20 ft corner cantilever is represented
only by the diagonal corner projection, not literally.
Regression vs stage-3: none material — roof slab pulled back (extent
17.8x13.87 m to 15.87x12.95 m), balcony wrap/rounded corner and even
upper bays now legible, ground corner rounded to deck outline; side
extension omission unchanged and noted.
Identity: assumptive — nearest candidate 30.2 m from the NRHP point,
next 284 m+ away, size plausible and isolated, but unverified and the
plain rectangle does not show the rounded corner; identity doubt is
separate from the model-quality scores above and remains flagged.
Verdict: PASS
Remaining fix: optional polish only — model the rear/side extension from
photo p.5 and lighten wall tone toward the photos; identity verification
(address/photo match for 4493 Moana Rd.) remains open and is not a model
fix.
