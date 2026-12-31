---
nrhp_ref: 83000254
name: Kilauea School
state: hawaii
county: Kauai
city: Kilauea
address: Kolo Rd.
gers_id: fb4d7dd8-b824-46bc-8746-9bf1eb32a3c2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; fragmented ML footprint (281.8m2) far smaller than nine-room
  U-shaped admin building; model scaled to fragment
lon: -159.40953316666665
lat: 22.2081695
eave_height_m: 4.3
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000254.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000254.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000254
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
    iteration continues; fragmented ML footprint (281.8m2) far smaller than nine-room
    U-shaped admin building; model scaled to fragment
  sculptor_agent: f7263cb5-3bae-4093-9023-4409a8e3f1db
  judge_agent: 7a02a3cc-9ed3-4c5b-8160-4ef76f6c122b
  fix_agent: 54ab0c24-175b-46dc-a89e-569a23764dac
  rejudge_agent: 7747475d-7935-48aa-8bbd-b0fafa741b25
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -159.40953316666665
  lat: 22.2081695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000040db6ad619ed63c05ccccf0d4d35364010b056ed1aed63c03526c45c5235364039d0436d1bed63c079e57adb4c353640b1a71dfe1aed63c0c2f9d4b14a35364039d0436d1bed63c0ee5c18e945353640fe4465c31aed63c02bf702b34235364040db6ad619ed63c05ccccf0d4d353640
  bbox:
  - -159.409598
  - 22.208049
  - -159.409404
  - 22.208288
publishable: false
---

# 83000254 — Kilauea School (administration-classroom building)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf` plus `stage-5.gltf` (judge fix round;
no stage-4, judge gate). Stage-5 = candidate, hash-identical to a fresh
no-arg run. Judge review in `JUDGE.md` (HELD, see below).

## Evidence (Section 7 read; Photos PDF pp.1–6 viewed, 1981 SHPO)

- "single story, nine-room, U-shaped, double wall, board and batten structure
  with a red gable roof of corrugated metal" (built 1922)
- "A lanai, sheltered by the overhanging eaves of the roof, fronts on the
  courtyard. Pairs of posts support the lanai's roof and a simple balustrade
  runs the length of the lanai."
- "A prominent, pediment-like, gablet accentuates the central entry and
  contains a rectangular louver and a sign proclaiming 'Kilauea School.' The
  ends of the buildings feature more modest gablets."
- "All rooms are entered off the lanai through single doors with five panels"
  with louver transoms; rooms feature "a group of six 6x6 double-hung windows
  sited in the wall opposite the entry."
- "All the buildings are sand-painted in a cream color and stand on raised
  posts with lattice work. The eaves … feature exposed rafters."
- Photo 1 (looking NE): U opening toward lawn/circular drive, central gablet,
  flagpole in courtyard (site feature, not modelled). Photo 2: central entry
  detail, sign, louver, steps, board-and-batten. Photo 3: teacher cottage.

Complex: cafeteria (1940, NW, covered walkway) and former teacher's cottage
(1932, E, red hipped roof) are separate contributing buildings — **not
modelled**; matched admin building only.

## Match decision / footprint flag (held-candidate)

Chosen GERS `fb4d7dd8-b824-46bc-8746-9bf1eb32a3c2` (Microsoft ML, 281.8 m²,
29.5 m from NRHP point, 6 verts, extent 20.0×26.4 m, edges at −33°/56°).
Rejected `a1fce1a4…` (175.2 m², 38.5 m) as smaller/farther fragment. The
campus footprint cluster is fragmented ML geometry: the chosen polygon is
only part of the real U (nine rooms), so the U form is rooted in the
fragment's axes (frame u at −33°, courtyard opening SW); stage 5 widened
it toward Photo 1 proportions (26.0×17.5 m, plan ~266 m² vs fragment
281.8 m²) but absolute size/proportions remain provisional. Anchor = footprint ring vertex-mean
(−159.40953316666665, 22.2081695), never the NRHP point (42.7 m south).
Footprint fit should be scored against that caveat honestly.

## Model / stages / palette / heights

1. Massing: U plan (main bar + two wings), raised lattice base, red gable
   roofs, central entry projection + gablet.
2. Openings/features: courtyard lanai shed roofs, paired posts, five-panel
   doors + louver transoms, outer window groups, wing-end windows.
3. Refinement: sign board (text not modelled), gablet louver, balustrades,
   centre/end steps, exposed-rafter brackets, eave trim. Rendered with
   `pipeline/render_gltf_png.py` and compared with Photos 1–2; roof pitch
   lowered after first render (too steep vs photo).

Palette: cream sand paint walls (clapboard texture approximates
board-and-batten), red corrugated roof, dark accent. Heights: eave 4.3 m,
ridge 5.9 m — photo proportion (person at central steps) + single-story
raised-post form; no Overture height. Gaps/inference: exact U dimensions
unknown (fragment scaling), sign lettering not modelled, unseen elevations
follow text rhythm, flagpole/cafeteria/cottage excluded.

## Judge summary + stage 5

Independent judge (see `JUDGE.md`, unedited): **HELD**, scores 3.0/2.5/3.0/3.5/2.0 = 2.80.
Fix instructions applied in stage 5 as follows; no score is claimed for
stage 5 until independent re-judge.

5. Fix round (stage-5, after judge HELD 2.80): U widened to Photo 1
   proportions (26.0×17.5 m; built plan ~266 m² vs the 281.8 m² fragment —
   footprint fit stays low, fragment cap unchanged, flag kept); every outer
   window group rebuilt as six narrow tall 6/6 sash on a consistent 0.62 m
   module; modest end gablets added at both wing ends (no louver — none
   documented there) and central gablet raised/cleared as a pediment above
   the lanai shed; louver transoms over wing doors; solid base replaced by
   raised posts + lattice facing under deck slabs; exposed rafter ends run
   on outer eaves as well as courtyard. Rendered and compared with
   Photos 1–2. Awaiting independent re-judge; status held/provisional.

## Judge reviews

# Independent Judge — 83000254 Kilauea School

Sculptor agent id: f7263cb5-3bae-4093-9023-4409a8e3f1db
Judge agent: 7a02a3cc-9ed3-4c5b-8160-4ef76f6c122b (independent)

## Method / evidence

Read Section 7 first (Text PDF p.2): 1922 single-story nine-room U-shaped
board-and-batten admin building, red corrugated-metal gable roof, courtyard
lanai on paired posts with balustrade, prominent central pediment-like gablet
(rectangular louver + "Kilauea School" sign), modest end gablets, five-panel
doors off lanai with louver transoms, groups of six 6/6 double-hung windows
opposite entries, cream sand paint, raised posts with lattice, exposed
rafters. Viewed Photos PDF pp.1–6 (Photo 1 looking NE at Building #1,
Photo 2 central-entry detail, Photo 3 teacher's cottage). Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` plus a multi-azimuth
sheet and compared against Photos 1–2. Footprint fit checked against
candidates.json: chosen fb4d7dd8, Microsoft ML, 281.8 m², 29.5 m from NRHP
point, extent 20.0×26.4 m, 6 verts. README claims checked only after the
evidence/render pass.

## Scores

- Massing 3.0/5: U plan, main bar + two wings and courtyard lanai read
  correctly, but the model is near-square in plan (20.0×20.5 m uv) where
  Photo 1 shows a wide, shallow U; wing/main roof intersections are crude
  overlapping slabs and the central entry projection is swallowed by the
  main roof and lanai shed.
- Openings 2.5/5: nine doors are present and main-bar doors have transom
  slots, but wing doors lack transoms, and every "group of six 6/6
  double-hung windows" is a single wide dark panel (2.2×2.3 m, at most
  2 mullions) — the six-sash rhythm that defines these elevations is absent.
- Features 3.0/5: paired lanai posts, balustrades, centre/end steps, sign
  board and gablet louver are present; the modest end gablets are not
  modelled at all (wing gable ends are plain), the raised base is a solid
  trim block rather than posts with lattice, and exposed-rafter brackets
  appear only on one courtyard eave line, not the outer eaves.
- Materials 3.5/5: cream walls and red corrugated roof match Section 7;
  clapboard texture only approximates board-and-batten; sign is a dark
  band with no lettering (honestly noted in README).
- Footprint fit 2.0/5: honestly low, as flagged. The model plan (~253 m²)
  is close to the fragment's area but does not follow the fragment's shape,
  and the fragment itself is only part of the real nine-room U, so absolute
  size and proportions are understated/wrong against the real building.
  Scaling a correct-form U to a fragment extent does not earn footprint fit.

Final scores: 3.0/2.5/3.0/3.5/2.0 = 2.80

Largest discrepancy: window groups — Section 7's groups of six 6/6
double-hung sash are rendered as single undivided dark panels on every
outer wall, so the bay rhythm of the real building is lost.

## Regression / detail pass

- Window regularity: FAIL — regular six-sash groups collapsed to single
  panels of varying width (2.2 m main, 1.9 m wings, 1.4 m ends) with no
  consistent sash module.
- Silhouette details: central gablet present but buried under main/lanai
  roofs and reads as a dark slot, not the prominent pediment of Photo 2;
  end gablets missing entirely; lanai paired posts and balustrade correct
  in kind.
- Complexity without evidence: none significant; omissions, not inventions,
  are the problem. Solid lattice base overstates enclosure vs text.

Identity: building identity is not in doubt (admin building, Building #1 in
photos); the footprint match is a fragmented ML piece, so placement/scale
are provisional — identity/footprint-questionable noted separately from the
geometry verdict, which fails on openings/features regardless.

Verdict: **HELD**

## Fix instructions for sculptor

1. Subdivide every outer window group into six narrow tall 6/6 sash in a
   row with a consistent module; do not use single wide panels.
2. Add the modest end gablets at both wing ends and raise/clear the central
   gablet so it reads as a pediment above the lanai shed, per Photo 2.
3. Add louver transoms over wing doors; replace solid base block with
   raised posts + lattice facing; run exposed rafter ends on outer eaves.
4. Widen the U relative to wing depth toward Photo 1 proportions and state
   the resulting plan area vs the 281.8 m² fragment honestly in README;
   footprint fit stays low until a non-fragment footprint exists — do not
   inflate it.

## Independent re-judge — stage 5

Re-judge agent: 7747475d-7935-48aa-8bbd-b0fafa741b25 (independent; sculpted/fixed none of this tranche)
Method: Section 7 + Photos 1-2 re-read/viewed; candidate (= stage-5, hash-identical)
rendered multi-azimuth (0/90/180/270 + high) beside stage-3; footprint vs
candidates.json fb4d7dd8 (Microsoft ML fragment, 281.8 m², 29.5 m, 20.0×26.4 m).

- Massing 3.5/5: widened shallow U (26.0×17.5 m) now matches Photo 1 proportions;
  wing/main roof intersections still crude overlapping slabs and the central
  pediment is still partly swallowed by main/lanai roofs in courtyard view.
- Openings 3.5/5: every outer group is now six narrow tall sash on a consistent
  0.62 m module and all nine doors carry louver transoms; individual 6/6
  subdivision is only a centre mullion, not true six-light sash.
- Features 3.5/5: modest end gablets added, raised posts + lattice base replace
  the solid block, rafter ends now run on outer eaves; end gablets read as small
  roof caps, sign board still unlettered.
- Materials 3.5/5: cream walls / red corrugated roof correct; clapboard texture
  only approximates board-and-batten.
- Footprint fit 2.0/5: cap unchanged and honest — plan ~266 m² is near the
  fragment's area but does not follow the fragment's shape, and the fragment is
  only part of the real nine-room U, so absolute size remains understated.

Re-judge scores: 3.5/3.5/3.5/3.5/2.0 = 3.20

Largest discrepancy: footprint — a correct-form U scaled to a fragmented ML
piece; placement/scale provisional however good the geometry now is.
Regression vs stage-3: none; window groups, end gablets, lattice base, wing
transoms and outer rafters all improved, widened plan is closer to Photo 1.
Identity: building identity secure (Building #1); footprint match fragmented/
provisional, noted separately from geometry.
Verdict: **HELD** (footprint fit 2.0 < 3 critical bar; mean 3.20 < 3.5)
Remaining fix: none geometric required for a pass on form; needs a
non-fragment footprint (or surveyed plan) to lift the footprint cap — do not
inflate FP. Optional: true 6/6 sash subdivision, sign lettering.
