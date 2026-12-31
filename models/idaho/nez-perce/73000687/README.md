---
nrhp_ref: '73000687'
name: Lewiston Depot
state: idaho
county: nez-perce
city: Lewiston
address: 13th and Main Sts.
gers_id: 4e45985f-a585-457c-82b0-915a94edf51f
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: unsure-match
lon: -117.01607456111111
lat: 46.4187266
eave_height_m: 4.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000687.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000687.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000687
sculpt: sculpt.py
anchor:
  lon: -117.01607456111111
  lat: 46.4187266
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000078e68af708415dc0697f564f9c354740b82231410d415dc032c280ca9d354740f3ad0feb0d415dc0871403249a354740b9d27cdf09415dc04787d1bd98354740fbaa01ef09415dc065726a6798354740c6866ef607415dc077c9eeb897354740025a041008415dc0ca0f012c97354740baaaa22e08415dc0efa3648396354740323d618907415dc066c0594a9635474079ecc26a07415dc06baba3f496354740b57a3d4e07415dc0249d81919735474057d7fc5305415dc0a1342fe296354740aabe4e4505415dc09b8b64349735474065abcb2901415dc0724001ca9535474059bb928900415dc0a647533d99354740f29e5e8404415dc040d8ce9c9a3547403349d16f04415dc0519fe40e9b3547402bed1eea08415dc0271aff999c35474078e68af708415dc0697f564f9c354740
  bbox:
  - -117.0164745
  - 46.4186337
  - -117.0156578
  - 46.4188779
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000687 — Lewiston Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, stage-6 fix).
Status held: stage-6 fix awaiting independent re-judge; stage-5 judge scores below, no pass claimed.
Match confidence: medium (nearest, form matches).

## Evidence (Section 7 read; Photos PDF viewed)

Lewiston Depot, light pressed brick, two-story central block topped by squared Dutch-character gable, flanked by long one-story wings (baggage/storage, one originally open cart shelter), brick-columned portico to street at main entrance, trackside bay ticket/telegraph offices. Photos looking northwest + ca.1915: central block with steep gable/dormer, long wings, platform canopies.

## Match decision

Chosen 4e45985f v3 (score 24.8, 15.2 m, 61.5x19.1 m axis -14deg, central outset + long wings in outline) nearest with matching depot form; rejected cc4175d8 larger merged block south and named police/fire blocks. Assumptive (no candidate >=34).
Anchor = footprint ring vertex-mean (-117.01607456111111, 46.4187266), never the NRHP point
(-117.01628006699997, 46.41857026800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 61.5x13.0 m model on footprint axes (u at -14°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 4.2 m / total 10.2 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.72, 0.54, 0.38, 1], roof [0.35, 0.3, 0.26, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture brick.
Gaps: Wing window rhythm from photos; open cart wing modeled enclosed low. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Unsure-match cap honest. Central block narrowed 23m to 15m with Dutch-gable triangles street/track, wing openings grouped with baggage doors (not regular invented rhythm), trackside ticket/telegraph bay projections with hip caps, full trackside platform canopy on columns, street portico seated, dormer/chimney seated. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Stage 6 fix (2026-12-30)

Stage-5 independent re-judge (JUDGE.md): 3/3/3/3/2 = 2.80, HELD, footprintProblem: unsure-match. Largest discrepancy: central Dutch gable low/weak against steep photo central block.

Central block raised (walls 7.8 m, ridge/total 10.2 m) with steep squared Dutch gable: wider gable triangles, stepped shoulder blocks front and rear, gable arch opening, upper sash raised, chimney reseated; light pressed-brick wall deepened. Unsure-match cap stands (no candidate >=34); 61.5 m wing mass unchanged.

Plain dark-glazing sash/arch/disc openings retained (no X/star muntins), FOOTPRINTS/anchor unchanged, sculpt.py clean standalone with no stage parameter. Stage-6 = candidate, verified no-arg run (`uv run python sculpt.py`, PATH=$HOME/.local/bin:$PATH); `rounds/stage-6.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 73000687

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Assumptive nearest footprint (no candidate >=34); central two-storey block is modelled 23m wide with messy intersecting gables and trackside bay ticket/telegraph offices and platform canopies are missing.
footprintProblem: unsure-match

Long one-storey wings flanking a raised central block, street portico, dormer and light pressed-brick palette give the depot silhouette, but wing openings are a regular invented rhythm.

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

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Assumptive nearest footprint (no candidate >=34); central block narrowed to 15m but now reads low with a weak Dutch gable against the steep central block in the photos, and the 61.5m wing mass dominates.
footprintProblem: unsure-match

Regression check vs stage-3 (2.80): flat. Trackside ticket/telegraph bays, platform canopy on columns, street portico and grouped baggage openings are added, but central massing height/gable character regressed in legibility.

## Final independent re-judge — stage-6

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-6.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus README;
regression-checked against stage-5. Painter ordering clips some openings, so
openings/materials cross-checked against geometry/palette; plain dark sash/
arch/disc only, no X/star muntins found. Pass bar: mean>=3.5, no category<3,
footprint>=3; too-big/unsure-match footprints capped below 3. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit.
Regression: flat vs stage-5 2.80; central height improved to 10.2m total but gable legibility/canopy thinness remain, unsure-match cap stands.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Assumptive nearest footprint (no candidate >=34); raised central block's squared Dutch gable still reads messy/weak amid intersecting roofs and the 61.5m wing mass dominates.
footprintProblem: unsure-match
