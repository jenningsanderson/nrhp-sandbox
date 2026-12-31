---
nrhp_ref: '95001266'
name: Weaver, Clement--Daniel Howland House
state: rhode-island
county: Kent
city: East Greenwich
address: 125 Howland Rd.
gers_id: 3313de27-0229-42f9-ae28-182626101fd5
overture_version: 2
status: finished
lon: -71.47733779
lat: 41.65913887
eave_height_m: 3.4
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001266
sculpt: sculpt.py
anchor:
  lon: -71.47733779
  lat: 41.65913887
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007df612198cde51c0c503caa65cd4444000d52e5c8cde51c09aacf6555ed44440e8da17d08bde51c094d519845ed4444012fb04508cde51c0d4e649e361d44440f9c907f38dde51c0e66be05861d44440cfa91a738dde51c0a65ab0f95dd44440a6892df38cde51c0b8c5a1235ed44440594ba6af8cde51c0b99dc7725cd444407df612198cde51c0c503caa65cd44440
  bbox:
  - -71.4774139
  - 41.6590713
  - -71.4772835
  - 41.6592373
publishable: true
held_reason: null
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: ce5584a3-10fa-4059-a2ae-4a1535f0b721
  judge_agent: 4b26c7ad-2bae-4227-8160-356a2f4b1fab
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 95001266 — Weaver, Clement--Daniel Howland House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Clement Weaver-Daniel Howland 1679: story-and-half clapboarded/shingled gable roof, large stone/brick chimney near centre, single-story south ell massive stone end chimney, faces east, asymmetrical five-bay facade, saltbox rear lean-to profile, enclosed entry porch centre east, deeper enclosed porch south corner, 6/6 or 12/12 sash. Photo ph-01 east front: white main right with big chimney, shingled south ell left with end chimney, small gabled entry porch.

## Match decision

Chosen 3313de27 score45.4 dist9.1m area115.9 name-sim 0.58 'Clement Weaver House', plan main N + ell S converges. Rejected cb20f011 (64.3m2 garage E), 91af2347 (46.4m2). Identity: confident named.
Chosen GERS 3313de27-0229-42f9-ae28-182626101fd5 (Overture version 2, score 45.4,
dist 9.1m, area 115.9m2). Anchor = footprint ring vertex-mean
(-71.47733779, 41.65913887), never the NRHP point (-71.47741192599995, 41.65901097100004).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; East eave 3.4m/ridge 6.9m story-and-half saltbox photo; Overture h7.02 approx ridge.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text.

## Judge reviews

# Judge review — 95001266 Weaver, Clement--Daniel Howland House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-kent-6 (ph-01 east front), README, `sculpt.py`,
and `judge-render.png` rendered from `candidate.gltf`
(= `rounds/stage-3.gltf`, md5 identical) with `pipeline/render_gltf_png.py`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category order:
massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3.5/3.5/3/4 = 3.50
Verdict: PASS
Largest discrepancy: The south ell is given the same pale wall colour as the main house, whereas ph-01 shows it dark shingled, and the deeper south-corner enclosed porch is absent
footprintProblem: none

## Per-category justification

- Massing/roof 3.5/5: Story-and-half main block (u -4.3..4.3, v -1.5..10.2)
  with saltbox roof (ridge offset east at u 1.2, east eave 3.4 m, ridge
  6.9 m, long west lean-to slope) and single-story south ell match the
  documented saltbox profile and ph-01. Deduction: ell (u -1.6..1.6) is
  narrow and its gable roof reads tall against the main block in the render.
- Openings/bays 3.5/5: East facade is asymmetrical five-bay as documented
  (windows at v 0.2, 1.8, entry porch, 6.2, 8.6), ell east wall has three
  windows and a door, north end and west rear walls are fenestrated.
  Deduction: no garret windows on the east slope/facade and no restored
  casements; spacing is documented-asymmetrical, not a regularity defect.
- Features 3.5/5: Large centre chimney, massive south-ell end chimney and
  small gabled enclosed entry porch are present and correctly placed.
  Deduction: deeper enclosed porch at the south corner (cellar access) is
  absent.
- Materials/color 3/5: White main house and dark shingle roof match ph-01.
  Deduction: south ell walls use the same pale colour, whereas the photo
  shows dark shingled ell walls; chimney accent is uniform brown-grey, not
  stone/brick.
- Footprint fit 4/5: Footprint (u -4.3..4.3, v -7.3..10.2, u at 12 deg) is
  decomposed almost exactly into main block + south ell; entry porch sits
  within the main rectangle. Identity is confident named match
  ('Clement Weaver House', score 45.4).

## Identity assessment

Confident named match with plan (main north + ell south) converging with text
and photo; rejected garage/neighbour candidates documented. Non-contributing
garage south of the house is correctly not modelled.

## Regression/detail check

Stage 1 saltbox/ell/porch massing -> stage 2 openings/chimneys -> stage 3
foundation/eave bands: no regression; windows stay regular rectangles, and
facade asymmetry is documented evidence, not added complexity. Silhouette:
two large chimneys and saltbox ridge correct, no spire/finial confusion.

## Concrete fix instructions (fix round)

1. Recolour south ell walls to dark shingle, distinct from the white main
   house, and chimneys to stone/brick.
2. Add the deeper south-corner enclosed porch and any garret/casement
   windows documented in Section 7.
3. Slightly lower/widen the ell roof profile if a fix round is run; no
   footprint change needed.
