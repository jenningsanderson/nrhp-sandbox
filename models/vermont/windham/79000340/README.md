---
nrhp_ref: '79000340'
name: Old Brick Church
state: vermont
county: Windham
city: Athens
address: Off VT 35
gers_id: fcbd4f5b-5dc5-43e2-bdb0-e88c40a6dc1e
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Tower truncated
  with flat cap/cornice projecting from 3-bay front, semi-elliptical arched doorways, regular 6-bay sides
  with 12/12 sash, nave cut to documented 39ft and red clapboard rear distinguished from Flemish-bond
  brick. Still held: tower front is a blank beige slab with arches barely legible, brick/clapboard distinction
  is weak in render, and roof reads hipped.'
lon: -72.5781099
lat: 43.12233880625
eave_height_m: 7.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000340
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Tower truncated
    with flat cap/cornice projecting from 3-bay front, semi-elliptical arched doorways, regular 6-bay
    sides with 12/12 sash, nave cut to documented 39ft and red clapboard rear distinguished from Flemish-bond
    brick. Still held: tower front is a blank beige slab with arches barely legible, brick/clapboard distinction
    is weak in render, and roof reads hipped.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
footprint_problem: none; point-in footprint
sculpt: sculpt.py
anchor:
  lon: -72.5781099
  lat: 43.12233880625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000006098a7cefe2452c0e05c0d9aa78f454024c511b5fe2452c033b78ce5a78f45406cfea902ff2452c003194ba2a88f45406c184f4efe2452c080208a13a98f45403c91161dff2452c0c0a78306ac8f45403c91161dff2452c0e954432cac8f4540b96a436aff2452c0900942c3ac8f45403b2982ee012552c05b86ee48ab8f454029aa23ec002552c0754af6bea78f4540e2708b9e002552c04b9d3699a78f4540acd0f69e002552c0754af6bea78f45402ac4c837002552c09ef7b5e4a78f4540e28a30eaff2452c0ce95f727a78f4540e28a30eaff2452c0a5e83702a78f4540a18499b6ff2452c0a5e83702a78f4540a18499b6ff2452c0ce95f727a78f45406098a7cefe2452c0e05c0d9aa78f4540
  bbox:
  - -72.5782429
  - 43.1222842
  - -72.5780216
  - 43.1224598
publishable: false
---

# 79000340 — Old Brick Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Old Brick Church Athens: 39x58ft 2.5-story, Flemish-bond brick public elevations, clapboard rear painted red, slate gable roof, truncated central tower projecting from 3-bay south front, semi-elliptical arched doorways, 12/12 sash, 6-bay sides.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen fcbd4f5b score 90.0, dist 0.0m, area 212m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: ba7a6034 (0, 292m), 57751842 (0, 289m). Anchor = footprint ring vertex-mean (-72.5781099, 43.12233880625), never
the NRHP point ([-72.57815500499999, 43.122383908000074]). Identity: confident.
Footprint problem: none; point-in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 112°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 6 side bays, window bands [(1.1, 3.6), (4.8, 6.7)].
3. Materials/refinement: brick texture, wall [0.62, 0.32, 0.24], roof [0.32, 0.34, 0.38];
   eave 7.0 m, roof ridge 11.2 m, overall 12.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.6, HELD): Brick gable mass and projecting front tower are present, but tower is capped with a pyramid instead of truncated, semi-elliptical arched doorways and 12/12 sash become generic arches, 6-bay sides are sparse/clustered, Flemish-bond front vs red clapboard rear distinction absent.

Fix applied: Tower truncated with flat cap and cornice (pyramid removed), projecting from the 3-bay front; semi-elliptical arched doorways on tower faces, regular 6-bay sides with 12/12 sash, nave width cut to documented 39ft, red clapboard rear gable panel distinguished from Flemish-bond brick.
