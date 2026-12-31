---
nrhp_ref: '82000355'
name: Lewiston City Hall
state: idaho
county: nez-perce
city: Lewiston
address: 207 3rd. St.
gers_id: 8d2f8814-69ce-4e65-a7a7-00c39949ce1a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-big
lon: -117.02980017142856
lat: 46.42226954285714
eave_height_m: 7.6
total_height_m: 8.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000355
sculpt: sculpt.py
anchor:
  lon: -117.02980017142856
  lat: 46.42226954285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000046dfeef6ea415dc0e1b54b1b0e36474076919d12eb415dc05f6dd62a0b364740906f4ad4e6415dc0959a3dd00a36474085573783e4415dc04873bf9e0a36474002902452e4415dc09374289e0e364740d03b5ffde9415dc06fb2b2220f3647405ff64608ea415dc0abfead090e36474046dfeef6ea415dc0e1b54b1b0e364740
  bbox:
  - -117.0299727
  - 46.4221991
  - -117.0295606
  - 46.4223369
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000355 — Lewiston City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate, stage-6 fix).
Status held: stage-6 fix awaiting independent re-judge; stage-5 judge scores below, no pass claimed.
Match confidence: high (point-in-footprint, merged row).

## Evidence (Section 7 read; Photos PDF viewed)

1909 two-story commercial city hall 42x85 ft (12.8x25.9 m), two shades finish brick street side, two large bays corner+central pilasters rosy orange brick, stepped metal cornice, corbel tables contrasting brick, upper pair double-hung sash per bay denticulated pale surrounds/lintels, recessed pale panels below sills; street level wooden fronts, left double display windows plate glass + mezzanine lights + recessed entry, right bay similar 1920s fire-dept remodel. Photos from southeast/east-southeast (POLICE sign, fire engine).

## Match decision

Chosen 8d2f8814 v1 (score 90, point-in-footprint) but footprint 31.6x15.2 m is merged row segment; historic building inset at documented 25.9x13.5 m, east remainder demoted. Rejected parallel strip segments 0e8bb6df/a9955d5b north/south (segmented grouping).
Anchor = footprint ring vertex-mean (-117.02980017142856, 46.42226954285714), never the NRHP point
(-117.02975070299999, 46.42225741300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.9x13.5 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.6 m / total 8.75 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.60, 0.32, 0.20, 1], roof [0.30, 0.28, 0.26, 1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture brick.
Gaps: Facade taken south long side per photo; remainder demoted placeholder. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Merged cap honest: city hall inset at documented scale, demoted east remainder articulated (sash/door/pilasters/parapet, plainer tone) not blank; two-shade brick via wall-tone pilasters/cornice vs dark corbel table, stepped cornice centre/corners raised, recessed pale panels below upper sills, mezzanine lights and fire-dept bay opening distinct. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Stage 6 fix (2026-12-30)

Stage-5 independent re-judge (JUDGE.md): 3/4/3/2/2 = 2.80 (materials regression), HELD, footprintProblem: too-big. Largest discrepancy: roof slab in wall material, two-shade brick indistinct, materials 2.

Material regression fixed: wall-material roof slab replaced by dark roof-material slab inset behind brick parapet with pale stepped cornice; corbel band and cornice steps in pale trim, pale recessed panels enlarged below sills and added on pilasters, rosy-orange wall saturated so the two brick shades read apart; demoted east remainder in brick with dark roof. Too-big (merged row) cap stands; documented 25.9x13.5 m inset unchanged.

Plain dark-glazing sash/arch/disc openings retained (no X/star muntins), FOOTPRINTS/anchor unchanged, sculpt.py clean standalone with no stage parameter. Stage-6 = candidate, verified no-arg run (`uv run python sculpt.py`, PATH=$HOME/.local/bin:$PATH); `rounds/stage-6.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 82000355

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged row footprint: documented 25.9x13.5m city hall inset with a blank 5.4m demoted east remainder; two-shade brick, stepped cornice and recessed pale panels are not distinct.
footprintProblem: merged

Two large street bays with corner/central pilasters, paired upper sash, display windows, recessed entries and bands/brackets match photos; mezzanine lights and fire-dept bay detail are simplified.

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

Final scores: 3/4/3/2/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged row footprint: documented 25.9x13.5m city hall inset with an articulated but demoted 5.4m east remainder; roof slab is in wall material so roof and walls read as one orange-red mass and the two-shade brick is not distinct.
footprintProblem: too-big

Regression check vs stage-3 (3.00): materials regression. Two street bays with pilasters, paired upper sash, recessed pale panels, stepped cornice, mezzanine lights and distinct fire-dept bay are present, but cornice/cornice-step and two-shade brick detailing do not read.

## Final independent re-judge — stage-6

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-6.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus README;
regression-checked against stage-5. Painter ordering clips some openings, so
openings/materials cross-checked against geometry/palette; plain dark sash/
arch/disc only, no X/star muntins found. Pass bar: mean>=3.5, no category<3,
footprint>=3; too-big/unsure-match footprints capped below 3. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit.
Regression: improved vs stage-5 2.80; wall-material roof-slab regression fixed with dark slab and pale stepped cornice, too-big cap stands.

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged row footprint: documented 25.9x13.5m city hall inset with demoted 5.4m east remainder; two-shade brick still reads mainly as rosy wall vs pale trim.
footprintProblem: too-big
