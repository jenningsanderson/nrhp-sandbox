---
nrhp_ref: 80003899
name: Christensen, Paul C., House
state: utah
county: emery
city: Castle Dale
address: Off UT 10
gers_id: 0029c378-3921-4cfd-8263-616795080362
overture_version: 2
status: held
lon: -111.01922035
lat: 39.213791625
eave_height_m: 4.9
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003899.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003899.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003899
anchor:
  lon: -111.01922035
  lat: 39.213791625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fa7abe6639c15bc0e75dabf35e9b434029dce1653cc15bc0b8d90efc5e9b43407cda3c693cc15bc0efca2e185c9b43404e79196a39c15bc0b30ea2105c9b4340fa7abe6639c15bc0e75dabf35e9b4340
  bbox:
  - -111.0193122
  - 39.2137471
  - -111.0191285
  - 39.2138362
publishable: false
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 22149ed7-b996-4296-a226-e206bb9c3d8a
  judge_agent: f7fa4ac1-d8b8-441b-bdca-45f4138d63f7
  fix_agent: b67cdabb-f4f4-48ad-8174-ee9d536158e1
  rejudge_agent: 0cf56786-5d2b-461d-8f39-fd170f3317cc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 80003899 — Christensen, Paul C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Christensen House: one-and-a-half-story gable-roof brick T-plan house, beveled three-part bay on east gable facade (single sash sides, paired sash center with Victorian mullion), fish-scale shingling upper half-story, hip-roof porch with long slender Tuscan columns on north side of facade, monumental gable dormer with fishscale shingles on rear stem roof, chimneys with distinctive brick coursing at each end of T stem, one-story shed/hip rear extension. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Point-in-footprint, score 90, 154 m2, 15.8x9.8 m long E-W, east gable facade; convergent.
Anchor = footprint ring vertex-mean (-111.01922035, 39.213791625), never the NRHP
point [-111.01925708799996, 39.21382040900005]. Footprint 153.7 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-3: chosen GERS used by this model
only (see tranche-ut3.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above
   (`rounds/stage-1.gltf`).
2. Openings/features: doors/windows/bays/porches/towers per Section 7
   and photos (`rounds/stage-2.gltf`).
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/chimneys/buttresses as documented
   (`rounds/stage-3.gltf` = candidate); lettering not modelled.

Heights: eave 4.9 m, total 8.2 m. Eave 4.9/ridge 8.2 m 1.5-story photo proportion; Overture 2.7 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

east bay rebuilt as three flat faces (paired centre sash, single sash on each bevel) replacing hexagonal shard; fish-scale upper half-story as distinct dark shingle band above brick; porch deck + four Tuscan columns; monumental rear dormer enlarged; upper sash regularised. Regression/detail: bay silhouette matches photo, no irregular openings.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 80003899 Christensen, Paul C., House (emery, Utah)

Independent judge (did not sculpt this model), tranche UT-3. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` (uv) and compared with
nomination Section 7 / README evidence and cached nomination photos in
`cache-ut3/` (where digitized; text-only/inference cases noted below).
Note: the PNG renderer ignores the embedded wall texture and shows tan;
materials judged from the glTF texture type/base colours in `sculpt.py`,
not the tan render. Openings/features judged on legibility in the model.

## Scores (each /5)

- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 4/5

Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Signature beveled three-part east bay, fish-scale upper half-story, Tuscan-column hip porch and monumental rear dormer are token/distorted; openings sparse.
footprintProblem: none

## Fix instructions (next round)

- Rebuild east bay as three flat sash faces (paired center, single sides), not triangular shard.
- Add fish-scale shingle band distinct from red brick, porch columns/roof on north facade, rear gable dormer.
- Regularize window sizes/bay rhythm on all elevations.
- Re-render from nomination photo viewpoint after fixes; do not add
  complexity without evidence (regression/detail pass per SKILL.md).
- Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model),
tranche UT-3. Rendered `candidate.gltf` (verified identical to
`rounds/stage-5.gltf`) and `rounds/stage-3.gltf` with
`pipeline/render_gltf_png.py`; compared with cache-ut3 nomination
evidence/photos, README evidence, and the prior JUDGE.md above.
Materials judged from sculpt.py texture/base colours (renderer ignores
embedded wall texture). Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: Signature beveled three-part east bay reads as a flat framed box; fish-scale upper half-story, Tuscan-column hip porch and monumental rear dormer remain token.
footprintProblem: none
Regression check: Stage 5 bay framing is regular, no complexity regression; bay geometry still does not match beveled three-part evidence.
