---
nrhp_ref: '72000019'
name: Pontiac Mills
state: rhode-island
county: Kent
city: Warwick
address: Knight St.
gers_id: ea2c3f55-95e8-4971-972b-a1dfbad34bfc
overture_version: 2
status: held
lon: -71.47031926666666
lat: 41.72660849444444
eave_height_m: 15.0
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000019.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000019.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000019
sculpt: sculpt.py
anchor:
  lon: -71.47031926666666
  lat: 41.72660849444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000025000000e3b6c71c15de51c0ad01a5fcffdc444012071a7d16de51c07d97ad50ffdc444029b3412619de51c0e2fac10a01dd4440f3716da818de51c0281719d302dd4440dc5d0c8a0bde51c0e399e15009dd4440d87e32c607de51c01c8ef85ff8dc4440986a662d05de51c0b6f0619bf9dc4440fc40a84107de51c0c956975302dd44403de5e2b908de51c08b822a7f08dd4440482ea4680ade51c0b6ba9c1210dd4440487c389215de51c07efc4a8c0add44401882d20616de51c047f7bd970cdd4440c49448a217de51c0001de6cb0bdd4440bf05234017de51c03079a8120add4440929f43cf1cde51c0d3d8035207dd44407ae7ab3f1dde51c0d25c024b09dd4440d7506a2f22de51c01a1538d906dd4440d106600322de51c0bbf8911106dd444033d70eeb32de51c043e158bcfddc444034958fee31de51c0b0613c39f9dc4440f2a501cd31de51c09f6c14a3f8dc4440007ad0a22dde51c0e5e48fb3fadc4440a143858f2dde51c06e10525cfadc4440e906af0221de51c0bef6cc9200dd44404397cba120de51c0954f45e0fedc4440374b6eb91fde51c03cd63153ffdc444084e5194520de51c0d2110a5bfddc4440e65ebb0f1bde51c07aec1d24fadc44403a32a0281ade51c061ccf165fddc44407d5bb05417de51c0cdb62e90fbdc444083914da816de51c0430f6be0fddc4440aeba0ed514de51c0669d96c4fedc4440a20ff16a14de51c0e4c4b2f4fcdc4440bd94151e0fde51c0486a46abffdc44402717be1910de51c02887aaf303dd44400d92996615de51c059a1ed3d01dd4440e3b6c71c15de51c0ad01a5fcffdc4440
  bbox:
  - -71.4718578
  - 41.7263298
  - -71.469066
  - 41.727053
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
footprint_problem: too-big
review_status: sculptor only, awaiting independent judge; no score claimed
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: 40fd07a2-5597-47f6-ab40-8f8f173d5d28
  judge_agent: 1b6e5026-c6a8-4a8b-86ba-ce75e9c07049
  fix_agent: 0767fcac-23d0-4074-92d1-7b6c9f21064e
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000019 — Pontiac Mills

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Stage-1 rendered with `pipeline/render_gltf_png.py` (`render.png`, candidate
render timed out at 8074 triangles under load) and massing compared with the
nomination photos; openings/materials checked in sculpt.py against photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1863 centre mill: four storeys, long rectangular dark-red brick mass, massive projecting stair tower with belfry at centre of north elevation; dentilled brick cornice between 3rd/4th floors (remnant of truncated-gable roof), tower peaked roof removed.
- Later wings east-west along Pawtuxet River consistent fenestration/proportions, stucco-faced rubble scored as random ashlar with brick accents at openings; one-storey Lombard Romanesque connector/archway; clapboard gate house; 1866 company store two storeys brick, tall mansard, segmental dormers, paired modillion course.
- Photos viewed: company store from NE, west wing stucco detail, archway within complex. Complex of 38 buildings; matched footprint is the merged mill complex, modelled as its principal masses only, subsidiary buildings flagged not modelled.

## Match decision

Chosen ea2c3f55 score 145.0 point-in-footprint dist 0 polygon-overlap 1.00 name-sim 1.00 'Pontiac Mills' area 6464.7m2. Identity: certain, footprint merged complex.
Chosen GERS ea2c3f55-95e8-4971-972b-a1dfbad34bfc (Overture version 2, score 145.0,
dist 0.0m, area 6464.7m2). Anchor = footprint ring vertex-mean
(-71.47031926666666, 41.72660849444444), never the NRHP point (-71.46972361584166, 41.726570174325595).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Centre eave 15.0m (4 storeys) tower 17.5m; wings 12-14m, south/east additions 8-10m from storeys/photos; Overture height 8.4m/4 floors is a complex average, not centre total.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands, not modelled text.
5. Stage-5 fix (independent judge mean 2.10, FAIL, merged footprint):
projecting stair tower raised to 19.5 m with cornice slab, belfry stage
(arched openings) and pyramid cap to ~25.1 m — front-matter total_height_m
17.5 is now stale, left untouched per instructions, for judge/coordinator
to update; company store extracted from the east wing as a distinct brick
2-storey block with tall mansard (steep hip), segmental dormers and
modillion course; stucco wings in light stucco material distinct
from centre-mill/store/connector brick (archway photo); mill fenestration densified to regular
~3.2 m bays; Lombard archway modelled as a real opening (void, lintel,
piers, recessed panel) instead of a flat arch window. Subsidiary buildings
of the 38-building complex remain not modelled (merged footprint, principal
masses only). Regression: bay rhythm regular, no irregular/overlapping
openings; tower cap is a belfry pyramid, not a spire. Candidate =
rounds/stage-5.gltf, rebuilt `uv run python sculpt.py` exit 0. Awaiting
independent re-judge; held/publishable unchanged.

## Judge reviews

# Independent judge — 72000019 Pontiac Mills

Final scores: massing 2.5, openings 2.0, features 2.0, materials 2.0, footprint 2.0, mean 2.10
Verdict: FAIL (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Principal masses only from a 6,465 m2 merged complex footprint: the centre stair tower barely rises above the roof with no belfry, the company store and its tall mansard/dormers are buried inside the east wing volume, the archway connector is a flat arch window, and mill fenestration renders as sparse specks at ~6 m spacing instead of dense regular bays.
footprintProblem: merged

## Justification
Identity certain (point-in-footprint, name-sim 1.00) but footprint is the whole merged complex, so footprint fit is demoted. Regression/detail: stage-3 = candidate; shipped render.png was stage-1 massing only (candidate render timed out for sculptor) — judge-render.png is the candidate; no statue/spire-type detail, tower roof correctly not peaked but belfry missing.
Judged independently from README/sculpt.py, cache-kent-3 nomination text/photos, and judge-render.png rendered from candidate.gltf for this review; sculptor render.png also compared where it shows the candidate.

## Fixes
Raise/model the projecting stair tower + belfry as the identity feature; extract the company store as a distinct 2-storey mansard block with segmental dormers; densify regular arched bays; give stucco wings a stucco material distinct from centre-mill brick; model the Lombard archway as a real opening; label subsidiary buildings not modelled.

## Re-judge (stage-5) — independent

Final scores: massing 3.0, openings 2.5, features 3.0, materials 3.0, footprint 2.0, mean 2.70
Verdict: FAIL (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Improved (raised belfry tower, distinct mansard company store, stucco wings, real archway void) but at complex scale the belfry still reads tiny, the store is a small detached-looking block at the far east end, centre-mill fenestration is sparse specks on the visible elevation despite ~3.2 m bays in code, and the 6,465 m2 merged footprint remains principal-masses-only with subsidiary buildings unmodelled.
footprintProblem: merged

Regression: candidate = rounds/stage-5.gltf (md5 match); bay rhythm regular, no irregular/overlapping openings; belfry pyramid cap is the documented tower type, not a spire. Front-matter total_height_m 17.5 is stale vs ~25.1 m tower (README-flagged, not edited here).
Judged independently from prior JUDGE/README/sculpt.py, cache-kent-3 nomination text/photos (sheet viewed), and sculptor render.png (stage-5 candidate; independent judge render of the 2.1 MB candidate timed out at 120 s and was killed after ~9 min on retry; no judge-render-stage5.png produced); candidate hash-checked against rounds/stage-5.gltf.
