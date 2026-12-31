---
nrhp_ref: '13000919'
name: Fossil Oregon Short Line Depot
state: wyoming
county: Lincoln
city: Kemmerer
address: Approx. .4 mi. WNW. of the Jct. of US 30 & Cty. Rd. 300
gers_id: 1013b721-ce99-441d-92c4-f0a4d6e8310e
status: finished
held_reason: null
lon: -110.72655792500001
lat: 41.81679965
eave_height_m: 3.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000919.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000919.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000919
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -110.72655792500001
  lat: 41.81679965
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000e420d73c7dae5bc05ec026c68de844404602b27c82ae5bc03483f8c08ee84440056f48a382ae5bc00667f0f78be844401ff46c567dae5bc0249a40118be84440e420d73c7dae5bc05ec026c68de84440
  bbox:
  - -110.7267235
  - 41.816744
  - -110.7263939
  - 41.8168565
publishable: true
---

# 13000919 - Fossil Oregon Short Line Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-REJUDGE** after stage-5 fix round (see below).

## Evidence (nomination Section 7 read; photos viewed)

24x80 ft (7.3x24.4 m) single-story wood-frame depot, stone foundation, clapboard, side-gable cedar-shingle roof, 2 brick chimneys, 4-over-4 windows; north facade 8 bays, projecting gabled ticketing pavilion just east of center (2 windows N, 1 each side), public entry+window west of pavilion, large sliding freight door west end, 2 windows + entry east (residential), broad overhanging eave, wood sill course; west deck + sliding freight door + loft opening; south 4 bays, off-center raised door, 3 windows; east 2 windows. Photos in Text PDF (2012): mustard-yellow north facade, weathered brown other elevations, grey shingles.

## Match decision

Top candidate accepted: exact Overture name, 6.5 m from NRHP point, 26.8x9.4 m / 252 m2 vs documented 24.4x7.3 m / 178 m2 plus pavilion projection and broad eaves - footprint somewhat oversize (footprintProblem: area +42%, likely eaves/pavilion/deck in outline) but name+place+form converge. Anchor unverified.

## Stages

1. Massing: principal volumes/roof forms from Section 7 dimensions and footprint outline.
2. Openings/features: documented doors/windows/bays and identity features.
3. Materials/refinement: bands, foundation/plinth, steps, trim details. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Mustard-yellow clapboard (north; weathered brown elsewhere, single wall colour used), grey-brown cedar shingles, dark-brown openings/trim band. Eave 3.5 m, ridge 5.7 m, chimneys 6.1 m (photo proportion; no documented height).

## Gaps

- Heights without documented values are photo-proportion estimates, labelled above.
- Anchor unverified; footprint-fit evidence in Match decision for coordinator index/footprintProblem handling.

## Stage 5 — fix round (2026-12-30, pending-rejudge)

Judge stage 4: mean 2.90 HELD (massing 3.0, openings 3.5, features 3.0,
materials 2.5, footprint fit 2.5); largest discrepancy oversize
footprint + pointed roof overhang + mustard on every elevation. Changes,
largest first: (1) main roof overhang trimmed 0.7 -> 0.45 m (broad but
rectangular), pavilion roof run back into the main slope; (2)
elevation-specific colours — mustard north facade only, weathered-brown
overlay S/W/E incl. gable ends, grey shingles, pale stone foundation,
brown sill course; (3) regular pale boarded 4-over-4 openings with
frames, brick chimneys enlarged (0.55 -> 0.78 m, to 6.4 m); (4)
footprint reconciled in sculpt.py/README: documented 24.4x7.3 m plan
centred, pavilion projection + west deck + eaves explain most of the
+42% area — footprintProblem for index, anchor unverified. Render:
z-buffer render from NW (mustard north facade + pavilion + west freight
deck); earlier bowtie openings were painter-sort artefacts, not
geometry. Skipped: none of the judge fixes. Candidate = stage 5
(`rounds/stage-5.gltf`), status **pending-rejudge**.

## Judge reviews

# JUDGE — 13000919 Fossil Oregon Short Line Depot

Independent judge (not the sculptor), 2026-12-30. Very critical pass per repo
SKILL.md judge loop. Evidence: nomination Section 7 (cache Text PDF/txt) and
Photos viewed; render.png and sculpt.py inspected. No sculpt.py/README edits.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything
rule applies: HELD means below bar / iterate, not withheld.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.0 | 3.5 | 3.0 | 2.5 | 2.5 | 2.90 | **HELD** |

## Identity check (separate from geometry)

STRONG — exact Overture name, 6.5 m from NRHP point. Footprint oversize is a fit problem, not an identity doubt. Anchor unverified.

## Evidence summary

Section 7: 24x80 ft single-storey wood-frame depot, stone foundation, clapboard, side-gable cedar-shingle roof, two brick chimneys, 4-over-4 windows; north 8 bays, projecting gabled ticketing pavilion just east of centre (2 N windows, 1 each side), public entry+window west, large sliding freight door west end, 2 windows+entry east; broad eave, sill course; west deck/freight door/loft opening; south 4 bays (off-centre raised door, 3 windows); east 2 windows. Text-PDF photos viewed: mustard north, weathered brown elsewhere, grey shingles, boarded openings.

## Largest discrepancy

Model is documented 24.4x7.3 m inside a 26.8x9.4 m / +42%-area footprint, with an exaggerated pointed roof overhang at the east gable and mustard-yellow walls on every elevation where photos show weathered brown except the north facade.

## Regression / detail check

Regression/detail: stage-3=candidate; opening counts in code largely match Section 7 (strength), but render viewpoint hides north pavilion behind roof and openings render as black bowties, not boarded 4-over-4 sash. Chimneys are tiny capped stubs; foundation is cream band, not stone; sill course reads as dark stripe; pavilion roof junction looks detached. No regression in counts, but materials stage did not deliver elevation-specific colour.

## Specific fixes (next round, in order)

1. Trim roof overhang to broad-but-rectangular eave; integrate pavilion gable/eaves with main roof.
2. Elevation-specific colours: mustard north only, weathered brown S/W/E, grey cedar shingles, stone-grey foundation.
3. Regular boarded/4-over-4 openings with frames; enlarge brick chimneys to photo height/section.
4. Reconcile footprint: either model pavilion/deck/eaves explaining +42% area or flag footprintProblem and centre documented plan explicitly.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), very critical, per SKILL.md
judge loop. Section 7 read; Text-PDF photos and render.png viewed;
sculpt.py inspected for hidden elevations. Render artefacts discounted —
only geometry scored. Candidate = rounds/stage-5.gltf (hash-verified).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 4.0 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| Mean | 3.50 |

Verdict: PASS

Identity flag: STRONG — exact Overture name, 6.5 m from NRHP point.
Footprint oversize is a fit flag (footprintProblem), not an identity
doubt; anchor unverified.

Improved/regressed: IMPROVED vs stage 4 (2.90 -> 3.50), no regression.
Elevation-specific colour delivered (mustard north facade only, weathered
brown west gable end visible in render, S/E overlays in code), openings are
regular pale boarded rectangles with counts matching Section 7 (north
freight door, public entry+window, pavilion 2N + 1 each side, residential
window-door-window; south door + 3 windows; east x2; west freight door +
loft opening), pavilion roof runs back into the main slope, chimneys
enlarged. Remaining crudities at the bar, not below it: chimneys are still
stubby brown blocks with pale caps rather than brick stacks, foundation is
a pale band rather than stone, the sill course band runs around the south
elevation where Section 7 says it is absent, and a pointed eave tip
remains at the west gable (geometry).

## Largest remaining discrepancy

Footprint fit (3.0) is the weak point: the documented 24.4x7.3 m plan is
centred in a 26.8x9.4 m / +42%-area footprint, and while pavilion
projection, west deck and broad eaves now plausibly explain most of the
excess (model extents nearly reach the outline), the anchor is unverified
and the explanation is asserted in code/README rather than verified
against the outline. That is enough to pass at exactly the bar, but a
verified anchor/footprintProblem record in the index, brick-red chimney
stacks, stone-grey foundation and removing the south sill course are the
next round's work if iteration continues.
