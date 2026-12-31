---
nrhp_ref: '05000420'
name: Wyatt, Arthur D. and Emma J., House
state: vermont
county: Windham
city: Brattleboro
address: 125 Putney Rd.
gers_id: b29c1769-865c-4697-93b6-4852615ff6fc
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Cross-gambrel plan,
  dominant street wing, recessed 2-bay porch, polygonal bay, flared skirt and brown shingle texture address
  stage 3 on Sec.7 evidence. Still held: roof planes render as plain steep gables with no gambrel profile,
  dormer rhythm differs from the documented paired/shed dormers, and the footprint is reassigned.'
lon: -72.55835615
lat: 42.8589901
eave_height_m: 5.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000420
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Cross-gambrel
    plan, dominant street wing, recessed 2-bay porch, polygonal bay, flared skirt and brown shingle texture
    address stage 3 on Sec.7 evidence. Still held: roof planes render as plain steep gables with no gambrel
    profile, dormer rhythm differs from the documented paired/shed dormers, and the footprint is reassigned.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: 'reassigned: NRHP point 235m north in 43m2 fragment; chosen footprint at published
  125 Putney Rd coordinates, size/form convergence (10x14m); garage separate'
sculpt: sculpt.py
anchor:
  lon: -72.55835615
  lat: 42.8589901
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000035bee5a0ba2352c0ee5d83bef46d4540bdf44075bd2352c0dc7cc800f56d45406924f895bd2352c08ab8ef07f26d4540e2ed9cc1ba2352c09c99aac5f16d454035bee5a0ba2352c0ee5d83bef46d4540
  bbox:
  - -72.5584464
  - 42.8589408
  - -72.5582659
  - 42.8590394
publishable: false
---

# 05000420 — Wyatt, Arthur D. and Emma J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1893-94 Shingle Style house 23x42ft, 2 stories+attic, brown shingles, asphalt cross-gambrel roof with dominant street gambrel, recessed 2-bay porch, gambrel/shed dormers, bay window, flared walls, brick chimneys. Photos PDF not digitized.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen b29c1769 score 0.0, dist 0.0m, area 139m2; evidence ['reassigned: NRHP point 235m north in 43m2 fragment; chosen footprint at published 125 Putney Rd coordinates, size/form convergence (10x14m); garage separate']. Rejected neighbours: 5240ea38 (90, 0m), ddcb2b65 (30, 10m), b29cedfd (25, 15m). Anchor = footprint ring vertex-mean (-72.55835615, 42.8589901), never
the NRHP point ([-72.55823160399996, 42.86100355700006]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned: NRHP point 235m north in 43m2 fragment; chosen footprint at published 125 Putney Rd coordinates, size/form convergence (10x14m); garage separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 176°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 4 side bays, window bands [(1.0, 2.8), (3.9, 5.4)].
3. Materials/refinement: clapboard texture, wall [0.45, 0.34, 0.26], roof [0.36, 0.3, 0.26];
   eave 5.6 m, roof ridge 10.2 m, overall 10.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.6, HELD): Photos not digitized, judged on Sec.7: gambrel massing and dormers/chimneys read and plan size fits, but cross-gambrel with dominant street gambrel becomes a single longitudinal gambrel, recessed 2-bay porch is an applied slab porch (duplicated on side), bay window/flared walls absent, brown shingles modelled as clapboard texture; identity reassigned so footprint fit cannot pass.

Fix applied: Cross-gambrel restored: dominant street gambrel wing projecting to the south front crossing the longitudinal gambrel; recessed 2-bay porch (deck, columns, rail, own roof, not duplicated on side), polygonal bay window, flared base skirt, solid brown shingle texture instead of clapboard lines.
