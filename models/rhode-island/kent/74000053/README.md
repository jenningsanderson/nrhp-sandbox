---
nrhp_ref: '74000053'
name: Lippitt Mill
state: rhode-island
county: Kent
city: West Warwick
address: 825 Main St.
gers_id: 4335e7a2-423c-44d2-8ed9-ddc11c5143b5
overture_version: 4
status: held
lon: -71.52673166999999
lat: 41.71992707333334
eave_height_m: 11.0
total_height_m: 17.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000053
sculpt: sculpt.py
anchor:
  lon: -71.52673166999999
  lat: 41.71992707333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f0000002b4aae07b8e151c003e89c4429dc4440e530f378b5e151c004368c2727dc44409bd145f9b8e151c09deba0b71ddc4440fd193966b4e151c0b14e95ef19dc4440740580cfb4e151c0c41be3d418dc44407a3b1d23b4e151c0eee2474618dc444074da09e5b3e151c0a0cf36ed18dc4440a185048caee151c05544978114dc444090204bd5ace151c01776622019dc44407511f0b5b1e151c033f32e281ddc444076cf70b9b0e151c0499f56d11fdc4440bcce86fcb3e151c0c586b88322dc44409341a495b1e151c02d0b26fe28dc44408ceec5bcb3e151c0de67a6c52adc4440fdeb2642b4e151c0745bc75d29dc4440f6984869b6e151c025b847252bdc4440697407b1b3e151c0b7cfcf7932dc44404a6c2d82b5e151c0fd8f02fa33dc444031c802cbb6e151c0768a558330dc44402b926577b7e151c0b7031a1131dc44406cf420f3b7e151c0532a3cc32fdc4440a8e15b58b7e151c05faae3422fdc4440ad84ee92b8e151c09611cdf22bdc444078cab447b9e151c013471e882cdc44404e90227cb9e151c0678d30fb2bdc44406b5bde66bbe151c036035c902ddc4440d5c67d50bce151c097fd5f1a2bdc444053bdeb22bbe151c07f7912222adc44408e1ab8a8bbe151c0156d33ba28dc4440dda9ca08b9e151c03402e08e26dc44402b4aae07b8e151c003e89c4429dc4440
  bbox:
  - -71.5271188
  - 41.7193758
  - -71.5261739
  - 41.7203362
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

# 74000053 — Lippitt Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1809-10 original 106x34ft, designed two stories+basement+attic, third story added in construction; wood-framed, wood shingles exterior, gable roof with continuously-windowed clerestory on NW/SE elevations, bell cupola above main entrance centre of NE elevation facing Main St, stair tower midway NW elevation.
- Later asphalt/asbestos shingles; much added on southern half: No.2 Mill, boiler/cloth/engine/wheel houses, picker/elevator tower (brick, western corner NW elevation), water-closet tower (brick, southern corner SE), office along Main NW of original.
- Photos: NE gable end shingled with cupola (square base, octagonal belfry, spire), sign band plain, long SE elevation regular windows + clerestory, brick tower at far end. Lettering not modelled.

## Match decision

Chosen 4335e7a2 score 90.0 point-in-footprint dist 0 area 2516.7m2 (>=34); outline is original mill + southern additions + office merged. Identity: certain, footprint merged; original block modelled dominant, additions subordinate.
Chosen GERS 4335e7a2-423c-44d2-8ed9-ddc11c5143b5 (Overture version 4, score 90.0,
dist 0.0m, area 2516.7m2). Anchor = footprint ring vertex-mean
(-71.52673166999999, 41.71992707333334), never the NRHP point (-71.52673696399995, 41.72009710700007).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Original eave 11.0m (3 storeys+basement) ridge 14.6m cupola total 17.8m from photos; additions 7-9m, brick elevator tower 15m; Overture height 6.87m is merged average.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands, not modelled text.
5. Stage-5 fix (independent judge mean 2.40, FAIL, merged footprint):
original 106x34 ft block made dominant by subordinating southern
additions/office (eaves 5.2-7.0 m vs original 11.0 m); cupola enlarged and
raised above the NE entrance (square base, trim cornice, octagonal belfry,
spire to ~20.4 m — front-matter total_height_m 17.8 now stale, left
untouched per instructions); clerestory now a continuously-windowed band on
the long NW/SE elevations only, not wrapped around all sides; fenestration
densified to regular ~2.65 m bays; brick picker/elevator tower and added
brick water-closet tower at the SE corner in brick accent material distinct
from shingle walls (texture clapboard -> shingle); plain sign band kept, no
lettering. Regression: window rhythm regular, cupola spire is the documented
detail type at readable scale. Candidate = rounds/stage-5.gltf, rebuilt
`uv run python sculpt.py` exit 0, render.png stage-5. Awaiting independent
re-judge; held/publishable unchanged.

## Judge reviews

# Independent judge — 74000053 Lippitt Mill

Final scores: massing 2.5, openings 2.5, features 2.5, materials 2.5, footprint 2.0, mean 2.40
Verdict: FAIL (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Merged additions dominate and the original 106x34 ft mill does not read as dominant: cupola (square base/octagonal belfry/spire in code) is buried/tiny in the roof valley in render, clerestory is a dark band wrapped around all sides instead of continuously-windowed NW/SE bands, fenestration is sparse/tiny, and brick elevator/water-closet towers share the shingle-brown wall colour.
footprintProblem: merged

## Justification
Identity certain (point-in-footprint) but footprint merged original+additions+office, so footprint fit demoted. Regression/detail: stage-3 = candidate; cupola spire is correct detail type but scale/placement fails; windows regular in code.
Judged independently from README/sculpt.py, cache-kent-3 nomination text/photos, and judge-render.png rendered from candidate.gltf for this review; sculptor render.png also compared where it shows the candidate.

## Fixes
Make original block dominant and cupola prominent above NE entrance as in photos; clerestory only on long elevations as windowed band; densify regular windows; brick material for picker/elevator and water-closet towers; subordinate southern additions/office; sign band plain is correct (no lettering).

## Re-judge (stage-5) — independent

Final scores: massing 3.0, openings 3.0, features 3.0, materials 3.0, footprint 2.5, mean 2.90
Verdict: FAIL (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Original block is taller and brick towers/clerestory-only-on-long-elevations/denser bays are in code, but in render the cupola still reads tiny and buried behind the original roof rather than prominent above the NE entrance as in both photos, the clerestory is not readable on the visible long elevation, and southern additions/office still sprawl across the merged footprint.
footprintProblem: merged

Regression: candidate = rounds/stage-5.gltf (md5 match); window rhythm regular, plain sign band correctly unlettered, cupola spire is documented type (scale/placement, not type, fails); no irregular openings. Front-matter total_height_m 17.8 stale vs ~20.4 m cupola (README-flagged).
Judged independently from prior JUDGE/README/sculpt.py, cache-kent-3 nomination text/photos (sheet viewed), and judge-render-stage5.png rendered from candidate.gltf for this re-judge; candidate hash-checked against rounds/stage-5.gltf.
