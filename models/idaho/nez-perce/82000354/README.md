---
nrhp_ref: '82000354'
name: Idaho Grocery Warehouse and Annex
state: idaho
county: nez-perce
city: Lewiston
address: 1209 Main St.
gers_id: 0827ca96-86b8-4f63-a0a8-353080cfe4b8
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: unsure-match
lon: -117.01701962499999
lat: 46.418992225
eave_height_m: 11.4
total_height_m: 12.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000354.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000354.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000354
sculpt: sculpt.py
anchor:
  lon: -117.01701962499999
  lat: 46.418992225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000765089eb18415dc0b6813b50a7354740f8567fdf1a415dc0e438a6dd9e35474078a74c7b14415dc0aa9cf6949c354740fc74971f13415dc035f74663a3354740765089eb18415dc0b6813b50a7354740
  bbox:
  - -117.0172652
  - 46.418841
  - -117.0167922
  - 46.4191685
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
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

# 82000354 — Idaho Grocery Warehouse and Annex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, stage-6 fix).
Status held: stage-6 fix awaiting independent re-judge; stage-5 judge scores below, no pass claimed.
Match confidence: medium (nearest, form matches).

## Evidence (Section 7 read; Photos PDF viewed)

Contiguous matched pair three-story red brick warehouses 1907 west + 1911 east annex, Main St south of railroad. West: three first-floor segmentally-arched bays denticulated label moldings, steps to left entrance, multi-light frames; upper stories three pairs 8/8 windows, string courses/corbel tables, parapeted cornice raised corner/center. East duplicated except first floor single broad basket arch recessed loading dock. Sides parapet stepped down. Photo view from south.

## Match decision

Chosen 0827ca96 v2 (score 20.6, 19.4 m, 31.5x30.1 m axis -14deg) nearest and only warehouse-scale footprint; assumptive (no candidate >=34). Rejected small bee4f890 and distant blocks.
Anchor = footprint ring vertex-mean (-117.01701962499999, 46.418992225), never the NRHP point
(-117.01751643299997, 46.41893007200008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.0x28.0 m model on footprint axes (u at -14°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 11.4 m / total 12.1 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.52, 0.26, 0.18, 1], roof [0.28, 0.26, 0.24, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture brick.
Gaps: Depth from footprint; dock recess modeled dark broad arch; painted sign not modeled. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Unsure-match cap honest. Twin masses legible (1907 west taller, 1911 east annex lower, separate parapets, central division pier, stepped side parapets), east basket-arch dock reduced 11.5m to 5.5m with label-moulding surround, string courses/corbel table, side/rear sash both upper floors. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Stage 6 fix (2026-12-30)

Stage-5 independent re-judge (JUDGE.md): 3/4/3/3/2 = 3.00 (materials regression), HELD, footprintProblem: unsure-match. Largest discrepancy: pale trim-material flat roof slabs; deep twin mass on assumptive footprint.

Material regression fixed: pale trim roof slabs replaced by dark roof-material slabs inset behind brick parapets with thin trim caps, separately for the 1907/1911 twin masses; stepped side parapets in brick; wall/roof palette deepened; rear upper sash row added. Unsure-match identity cap stands (score 20.6, no candidate >=34); deep footprint mass not disguised.

Plain dark-glazing sash/arch/disc openings retained (no X/star muntins), FOOTPRINTS/anchor unchanged, sculpt.py clean standalone with no stage parameter. Stage-6 = candidate, verified no-arg run (`uv run python sculpt.py`, PATH=$HOME/.local/bin:$PATH); `rounds/stage-6.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 82000354

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Assumptive nearest warehouse-scale footprint (score 20.6, no candidate >=34); twin 1907/1911 buildings are one deep 31x28m mass and the east basket-arch loading dock is an oversized 11.5m arch.
footprintProblem: unsure-match

Three-storey red-brick front with three segmental ground bays, twelve upper windows per floor in pairs, string courses and parapet match the south photo; label mouldings/corbel tables and side parapet steps are simplified.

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

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Assumptive nearest warehouse-scale footprint (score 20.6, no candidate >=34); twin 1907/1911 buildings remain one deep 31x28m mass and flat roof slabs are pale trim material.
footprintProblem: unsure-match

Regression check vs stage-3 (3.20): slight regression in materials/massing legibility despite fixes. Twin masses with separate parapets, central division pier, stepped side parapets, reduced 5.5m basket-arch dock, string courses/corbel table and paired upper sash are present; side/rear openings are sparse.

## Final independent re-judge — stage-6

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-6.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus README;
regression-checked against stage-5. Painter ordering clips some openings, so
openings/materials cross-checked against geometry/palette; plain dark sash/
arch/disc only, no X/star muntins found. Pass bar: mean>=3.5, no category<3,
footprint>=3; too-big/unsure-match footprints capped below 3. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit.
Regression: improved vs stage-5 3.00; pale trim roof-slab materials regression fixed with dark inset slabs, unsure-match cap stands.

Final scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Assumptive nearest warehouse-scale footprint (score 20.6, no candidate >=34) leaves twin 1907/1911 buildings as one deep 31x28m mass; side/rear openings sparse.
footprintProblem: unsure-match
