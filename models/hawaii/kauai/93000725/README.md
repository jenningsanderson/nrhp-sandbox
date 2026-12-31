---
nrhp_ref: 93000725
name: Wilcox, Albert Spencer, Beach House
state: hawaii
county: Kauai
city: Hanalei
address: Weke Rd.
gers_id: 13b50fad-8a7e-42e2-ac08-d5f7d24654f5
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity questionable: parcel-overlap assumptive match 13b50fad,
  rival bf68abed (616.9m2) not excluded'
lon: -159.49523785714285
lat: 22.211235785714287
eave_height_m: 4.3
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000725.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000725.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000725
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity questionable: parcel-overlap assumptive match
    13b50fad, rival bf68abed (616.9m2) not excluded'
  sculptor_agent: f7263cb5-3bae-4093-9023-4409a8e3f1db
  judge_agent: 7a02a3cc-9ed3-4c5b-8160-4ef76f6c122b
  fix_agent: 54ab0c24-175b-46dc-a89e-569a23764dac
  rejudge_agent: 7747475d-7935-48aa-8bbd-b0fafa741b25
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.49523785714285
  lat: 22.211235785714287
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000faa70afcd7ef63c02971c2291836364069858ec2daef63c0c784f3041d36364090696d1adbef63c080e3214212363640a6304a2bd9ef63c05814c0de0e3636408c59e5f8d7ef63c06b9f8ec70c363640321180c9d7ef63c0fcbc4e8f12363640acf3b924d8ef63c09d6c5e3013363640faa70afcd7ef63c02971c22918363640
  bbox:
  - -159.495496
  - 22.2111325
  - -159.4950912
  - 22.2113803
publishable: false
---

# 93000725 — Wilcox, Albert Spencer, Beach House (main house only)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf` plus `stage-5.gltf` (judge fix round).
Stage-5 = candidate, hash-identical to a fresh no-arg run. Judge review
in `JUDGE.md` (HELD, see below).

## Evidence (Section 7 + continuation read; Photos PDF viewed, 1987 Franzen)

- "The main house is a rambling single story building. The numerous rooms are
  connected by a roofed lanai. The house has shiplap siding and a gable roof
  with a hip roof over the lanai."
- "living/dining room with a lateral wing with bedrooms to the left. A
  separate kitchen is to the rear" (butler's pantry, pantry, kitchen, cook's
  quarters); rear "additional bedroom and sitting room wing… rear enclosed
  lanai… moved and joined to the main house in the 1930s"
- "All windows are two over two, double hung sash"; living/dining "coffered
  eleven foot ceiling"
- "lanai roof is supported by chamfered posts and a frieze. Gingerbread
  brackets… balustrade of 1x1 rails… Concrete steps… front and side of the
  living/dining room, at the rear courtyard, and on the far side of the
  bedroom wing. Three sets of double sliding doors" to living/dining.
- Front photo: long low rambling facade, wraparound lanai with posts,
  central gablet in roof, bedroom wing windows, expansive lawn in front.
- Complex also: three garages, boathouse, two servants' quarters, gardener's
  residence, caretaker's cottage — **not modelled**; main house only.

## Match decision / assumptive flag (held-candidate)

All candidates are parcel-polygon overlaps (22-acre nomination boundary), so
no candidate is point-identified. Chosen GERS
`13b50fad-8a7e-42e2-ac08-d5f7d24654f5` (OSM, 716.4 m², 41.7×27.4 m extent,
7-vertex rambling outline, 46.5 m from parcel point): the only footprint
whose size and rambling plan fit the described main house. Rejected
`a62abd0c…` (242.1 m², 91.8 m) and `81bc7950…` (93.8 m², 70.6 m) as
cottage/garage scale. **Rival not excluded:** `bf68abed…` (Microsoft ML,
616.9 m², west within parcel) is also main-house scale; candidates alone
cannot prove which mass is the Wilcox house, so identity is flagged
assumptive, not asserted. Anchor = chosen footprint ring vertex-mean
(−159.49523785714285, 22.211235785714287), never the parcel/NRHP point.
Frame u at −13° along front, v NNE toward Weke Rd/bay. Stage-5 built
plan: u −20.9…18.5, v −11.25…11.75 (39.4×23.0 m), blocks ~523 m²,
~684 m² incl. lanai decks, vs footprint 41.7×27.4 m / 716.4 m².

## Model / stages / palette / heights

1. Massing: living/dining block, lateral bedroom wing, rear
   kitchen block, rear bedroom/sitting wing; gable roofs.
2. Openings/features: front+west roofed lanai (hip roof), chamfered posts
   (round approx.), roofed kitchen link, three double sliding doors, 2/2 sash
   throughout, enclosed-lanai glazing rear.
3. Refinement: 1x1 balustrade, gingerbread brackets, lanai frieze, concrete
   steps, gablet louver, eave trim. Rendered vs front photo; roof heights
   lowered after render review.

Palette: sand-painted cream shiplap (clapboard texture), metal roof in
neutral grey — **colour inferred/uncommitted** (nomination states metal
only; earlier grey-green hue removed in stage 5), dark accent. Heights: eave 4.3 m (11 ft ceiling + structure), ridge
6.4 m. Gaps/inference: wing left/right assignment from photo, exact room-wing
geometry enlarged toward footprint extent (stage 5), roof colour, chamfered posts approximated square (stage 5).

## Judge summary + stage 5

Independent judge (see `JUDGE.md`, unedited): **HELD**, scores 3.0/2.5/3.0/2.5/2.0 = 2.60.
Fix instructions applied in stage 5 as follows; no score is claimed for
stage 5 until independent re-judge.

5. Fix round (stage-5, after judge HELD 2.60): plan enlarged toward the
   chosen footprint's real extent (built u −20.9…18.5, v −11.25…11.75 =
   39.4×23.0 m vs footprint 41.7×27.4 m; blocks ~523 m², ~684 m² including
   lanai decks vs 716.4 m² footprint — previous "fitted to u −25…15,
   v −9…11" claim did not match built geometry and is corrected; rival
   `bf68abed…` still not excluded, identity flag kept prominent); gablet
   tower and invented louver removed, leaving only a small central
   cross-gable roof peak as in the photo; roof colour neutralised to
   uncommitted metal grey, labelled inferred; kitchen connected by a
   walled, roofed lanai link (no floating roof quad); rear enclosed lanai
   glazed continuously; sliding doors subdivided (two leaves, panelled
   lower/glazed upper, two-light transom), 2/2 sash evenly spaced; square
   chamfered-look posts; steps moved to documented front/side/rear-
   courtyard/far-side-of-bedroom-wing locations. Heights unchanged.
   Rendered vs front photo. Awaiting re-judge; held/provisional.

## Judge reviews

# Independent Judge — 93000725 Wilcox, Albert Spencer, Beach House

Sculptor agent id: f7263cb5-3bae-4093-9023-4409a8e3f1db
Judge agent: 7a02a3cc-9ed3-4c5b-8160-4ef76f6c122b (independent)

## Method / evidence

Read Section 7 first (Text PDF pp.3–4): rambling single-story main house,
rooms connected by a roofed lanai, shiplap siding, gable roof with hip
roof over the lanai, living/dining room with lateral bedroom wing to the
left, separate kitchen to the rear (butler's pantry, pantry, kitchen,
cook's quarters), rear bedroom/sitting wing with rear enclosed lanai joined
in the 1930s, all windows two-over-two double-hung sash, lanai roof on
chamfered posts with frieze and gingerbread brackets, 1×1 balustrade,
concrete steps front/side/rear courtyard/bedroom wing, three sets of double
sliding doors to living/dining with panelled/glazed leaves and two-light
transoms, eleven-foot living-room ceiling. Viewed Photos PDF pp.1–2 (one
1987 Franzen front view looking east + caption). Rendered `candidate.gltf`
with `pipeline/render_gltf_png.py` plus multi-azimuth sheet vs the front
photo. Footprint fit vs candidates.json: chosen 13b50fad, OSM, 716.4 m²,
extent 41.7×27.4 m, parcel-overlap only; rival bf68abed, Microsoft ML,
616.9 m², extent 28.6×35.3 m, also main-house scale. README checked only
after evidence/render pass.

## Scores

- Massing 3.0/5: rambling blocks with front/west lanai approximate the
  described arrangement and the long low front reads against the photo,
  but the kitchen block is detached by a gap with only a roof quad linking
  it, roof planes overlap crudely, and a narrow gablet tower pokes through
  the lanai roof at the front — the photo's small central roof peak does
  not justify a 1.6 m-wide projecting tower.
- Openings 2.5/5: three double sliding doors are present in count but as
  plain door panels without the three-panel/two-pane leaves and two-light
  transoms; 2/2 sash are single tall panels with no two-over-two
  subdivision, sparsely and unevenly placed; the rear enclosed lanai is
  two windows, not glazing.
- Features 3.0/5: lanai posts, balustrade, frieze, brackets and steps are
  present in kind; posts are thin round columns, not chamfered posts, the
  gablet louver is invented (no text/photo evidence), and one set of steps
  lands on an internal bedroom-wing wall line.
- Materials 2.5/5: cream shiplap walls are right (sand-painted), but the
  grey-green metal roof colour is inferred from B/W tone — the nomination
  states metal only — and the green hue is an unsupported material claim
  across the largest visible surface.
- Footprint fit 2.0/5: even granting the chosen footprint, the model plan
  (~322 m² of blocks, extent 30.3×18.4 m) covers only ~45% of the
  716.4 m² / 41.7×27.4 m footprint; the README claim "plan fitted to
  footprint uv extent u −25…15, v −9…11" does not match the built
  geometry (u −16.3…14, v −9…9.4).

Final scores: 3.0/2.5/3.0/2.5/2.0 = 2.60

Largest discrepancy: footprint fit — the model is roughly half the area
and well inside the extent of the very footprint it claims to be fitted
to, on top of an assumptive identity (rival bf68abed not excluded).

## Regression / detail pass

- Window regularity: 2/2 sash module is uniform in size but undivided and
  irregularly spaced; bedroom-wing front rhythm does not match the even
  window row in the front photo.
- Silhouette details: hip-over-lanai plus gable main roof is the right
  silhouette family; gablet tower and detached kitchen roof quad are
  silhouette errors; lanai posts too thin to read as chamfered posts.
- Complexity without evidence: gablet louver and grey-green roof hue are
  invented detail; both should be removed or labelled and neutralised.

Identity: questionable and noted separately from geometry — all candidates
are parcel-overlap matches on a 22-acre nomination, the chosen 13b50fad is
assumptive, and rival bf68abed (616.9 m², west in parcel) cannot be
excluded from candidates alone. The geometry also fails on its own terms.

Verdict: **HELD**

## Fix instructions for sculptor

1. Either fit the plan to the chosen footprint's real extent/area or
   restate the README fit claim to match built geometry; keep the rival
   bf68abed flag prominent until identity is resolved by other evidence.
2. Remove the gablet tower/louver or reduce it to the small central roof
   peak visible in the photo with no invented louver; neutralise roof
   colour to an uncommitted metal grey and label it inferred.
3. Connect the kitchen block with a walled/roofed lanai link (no floating
   roof quad over a gap); glaze the rear enclosed lanai.
4. Subdivide sliding doors (panelled lower leaves, glazed upper, two-light
   transom) and 2/2 sash; use square chamfered-look posts; move the
   misplaced bedroom-wing steps to a documented step location.

## Independent re-judge — stage 5

Re-judge agent: 7747475d-7935-48aa-8bbd-b0fafa741b25 (independent; sculpted/fixed none of this tranche)
Method: Section 7 + 1987 front photo re-read/viewed; candidate (= stage-5,
hash-identical) rendered multi-azimuth beside stage-3; footprint vs
candidates.json 13b50fad (OSM, 716.4 m², 41.7×27.4 m, parcel-overlap) with
rival bf68abed (Microsoft ML, 616.9 m²) still in the candidate set.

- Massing 3.5/5: rambling blocks with front/west lanai and a small central
  cross-gable peak now read against the photo, kitchen joined by a walled,
  roofed link; roof planes still overlap crudely and the front lanai deck runs
  full width past the bedroom wing with a small gap at its front wall.
- Openings 3.5/5: three double sliding doors subdivided into two leaves with
  two-light transoms, 2/2 sash evenly spaced, rear enclosed lanai glazed
  continuously; sash subdivision is mullion-only, not true two-over-two.
- Features 3.5/5: square chamfered-look posts, 1x1 balustrade, frieze band,
  gingerbread brackets and steps at documented locations; invented gablet
  tower/louver removed.
- Materials 3.5/5: sand-painted cream shiplap correct; roof now neutral metal
  grey, labelled inferred/uncommitted (nomination states metal only) — the
  unsupported grey-green hue is gone.
- Footprint fit 2.5/5: improved but not pass-grade — built extent 39.4×23.0 m
  vs footprint 41.7×27.4 m and ~684 m² including lanai decks vs 716.4 m², but
  enclosed blocks are ~523 m² and the rectangular block/deck plan only loosely
  follows the 7-vertex rambling outline; fit claim is now honest, outline
  correspondence is not demonstrated.

Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30

Largest discrepancy: footprint outline correspondence — area/extent now close
to the chosen polygon, but the plan shape does not demonstrably follow it, on
top of the unresolved rival.
Regression vs stage-3: none; enlarged plan, removed gablet tower/louver,
neutral roof, walled kitchen link, rear glazing, subdivided doors/sash, square
posts and relocated steps all improved on stage-3.
Identity: questionable, separate from geometry — parcel-overlap candidates on
a 22-acre nomination, chosen 13b50fad assumptive, rival bf68abed not excluded.
Verdict: **HELD** (footprint fit 2.5 < 3 critical bar; mean 3.30 < 3.5)
Remaining fix: resolve identity against rival bf68abed with evidence beyond
candidates.json and, if 13b50fad stands, fit the plan to its actual outline
(not just extent/area); do not inflate FP to pass.
