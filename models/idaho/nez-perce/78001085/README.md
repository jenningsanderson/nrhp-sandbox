---
nrhp_ref: '78001085'
name: Nave Apartments
state: idaho
county: nez-perce
city: Lewiston
address: 600 block of 8th St.
gers_id: e3c9e800-4667-4485-a55d-400520b5dbb4
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: none
lon: -117.02183945
lat: 46.413898366666665
eave_height_m: 9.2
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001085
sculpt: sculpt.py
anchor:
  lon: -117.02183945
  lat: 46.413898366666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007fabd09b65415dc0ce041e73f93447407a22e3ac63415dc0a4857071f934474050a335ab63415dc0ae69392bfd3447408f24f72a68415dc096276b2ffd3447408303102d68415dc0c29e1b3ff93447407fabd09b65415dc00360973cf93447407fabd09b65415dc0ce041e73f9344740
  bbox:
  - -117.0219834
  - 46.4138561
  - -117.0217083
  - 46.4139766
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001085 — Nave Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, stage-6 fix).
Status held: stage-6 fix awaiting independent re-judge; stage-5 judge scores below, no pass claimed.
Match confidence: high (score 39.7, dist 0.3).

## Evidence (Section 7 read; Photos PDF viewed)

Three-story stone/brick Swiss Chalet apartment block, dark brown sandstone; symmetrical facade centered second/third-story rustic wood balconies flanked by 2.5-story bays with bracketed gables, shed dormer, abbreviated left wing gabled with balconies, diamond-pattern windows flanking doors, exposed rafters overhanging eaves. Nomination dims 80x120 ft conflict with footprint 21.1x13.3 m — footprint scale governs, not overscaled. Photo front from southwest: steep gable, balconies, grouped windows, two chimneys.

## Match decision

Chosen e3c9e800 v4 (score 39.7, 0.3 m) top with margin; rejected 1c624b53 south block and small neighbors. Text/footprint dimension discrepancy flagged.
Anchor = footprint ring vertex-mean (-117.02183945, 46.413898366666665), never the NRHP point
(-117.02180877399996, 46.413979365000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.1x13.3 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 9.2 m / total 13.0 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.38, 0.27, 0.19, 1], roof [0.22, 0.19, 0.17, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture stone.
Gaps: Left wing within footprint width; diamond windows modeled as plain sash (no X/star invention). Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Asymmetry restored: full deeper 2.5-storey bay one side vs abbreviated left wing narrower/shallower/lower (two storeys, lower gable, single balcony level, upper sash omitted there); diamond disc windows flank door, centre balconies bracketed/seated, shed dormer and chimneys seated. Footprint scale governs over conflicting nomination dims. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Stage 6 fix (2026-12-30)

Stage-5 independent re-judge (JUDGE.md): 4/3/4/3/3 = 3.40, HELD, footprintProblem: none. Largest discrepancy: blank front bay faces; nomination 80x120 ft dims conflict with 21.1x13.3 m footprint.

Sash moved off the main wall behind the projections onto the projecting bay faces themselves (full 2.5-storey bay three floors, abbreviated wing two floors, plus bay side sash and eave brackets); stone wall darkened and roof darkened for material separation. Dimension conflict stands as flagged: footprint scale governs, model not overscaled to 80x120 ft.

Plain dark-glazing sash/arch/disc openings retained (no X/star muntins), FOOTPRINTS/anchor unchanged, sculpt.py clean standalone with no stage parameter. Stage-6 = candidate, verified no-arg run (`uv run python sculpt.py`, PATH=$HOME/.local/bin:$PATH); `rounds/stage-6.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 78001085

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Nomination 80x120ft dimensions conflict with the 21.1x13.3m footprint and the abbreviated left wing is modelled as a symmetric bay, losing the documented asymmetry.
footprintProblem: none

Three-storey steep-gabled stone/brick block, centred rustic balconies, bracketed 2.5-storey bays, shed dormer, brackets and two chimneys match the front photo; diamond-pattern windows and side/rear rhythm are simplified.

## Final independent re-judge — stage-5

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-5.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus the
match record in README.md; regression-checked against the stage-3 scores
above. Painter ordering in the renderer clips some openings, so openings
were cross-checked against geometry calls and materials against sculpt.py
palette/material assignments. Pass bar: mean>=3.5, no category<3,
footprint>=3; merged/complex/unsure/identity footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Nomination 80x120ft dimensions still conflict with the 21.1x13.3m footprint (footprint scale governs), and the front bay faces are largely blank dark planes with side/rear rhythm simplified.
footprintProblem: none

Regression check vs stage-3 (3.40): flat. Asymmetry restored (full 2.5-storey bay vs abbreviated lower left wing), centred rustic balconies, shed dormer, diamond disc windows, brackets and two chimneys match; stone/brick and trim remain indistinct.

## Final independent re-judge — stage-6

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-6.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus README;
regression-checked against stage-5. Painter ordering clips some openings, so
openings/materials cross-checked against geometry/palette; plain dark sash/
arch/disc only, no X/star muntins found. Pass bar: mean>=3.5, no category<3,
footprint>=3; too-big/unsure-match footprints capped below 3. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit.
Regression: flat vs stage-5 3.40; blank bay faces improved, dark stone/roof separation marginal, no regression.

Final scores: 4/3/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Bay-face sash now present but front bay/balcony rhythm and diamond windows still read weakly, side/rear openings sparse, and 80x120ft nomination dims conflict with 21.1x13.3m footprint scale.
footprintProblem: none
