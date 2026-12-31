---
nrhp_ref: '76000008'
name: Babcock House
state: rhode-island
county: Washington
city: Charlestown
address: Main St.
gers_id: d2187fa1-23ba-4628-8466-2d4fcca153ab
overture_version: 2
status: held
lon: -71.71160722
lat: 41.33766983
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000008.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000008.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000008
sculpt: sculpt.py
anchor:
  lon: -71.71160722
  lat: 41.33766983
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000538e6e298ced51c0a132593739ab44409521d8028ced51c0025b6fe536ab4440cc6e1c6789ed51c0732abe4637ab4440c6973f9589ed51c0a146c60f3aab44408315a75a8bed51c0b32781cd39ab44407df9ae528bed51c024e3625639ab4440538e6e298ced51c0a132593739ab4440
  bbox:
  - -71.7116798
  - 41.3376128
  - -71.7115114
  - 41.3377094
publishable: false
held_reason: reassigned by size/orientation convergence, unsure-match; identity provisional
review_status: sculptor only - awaiting independent judge; no score claimed
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: reassigned by size/orientation convergence, unsure-match; identity
    provisional
  sculptor_agent: 657db26d-d1c2-4e99-81c7-1f9e3141e4a5
  judge_agent: c70a1f7a-0aba-4428-a1e6-4773c57f6d10
  fix_agent: c618abfd-001a-4175-808d-a4c2b98c8a32
  rejudge_agent: 385ebb82-2cbb-4d0c-8b05-94e16685e6b8
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000008 — Babcock House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Two-and-a-half-storey gable-roofed five-bay house, framed centre door slightly off-centre on south facade, large central stone-and-brick chimney, naturally stained wooden shingles with white trim, faces south; original 3-bay east unit plus 1.5-storey west ell, enlarged several times.
- Irregular fenestration; complex cornice breaks forward at second-storey south windows; bay window above front door, triple connected windows west half of south first floor, one double dormer south and two north (1950s), east entrance door replacing window. Photo p.1 south front viewed.

## Match decision

Reassigned to d2187fa1 score 26.8 dist 13.2m area 117.7m2 (14.1x10.7m E-W long axis) by size/orientation convergence with south-facing five-bay house; rejected nearest 044c434d (31.3, 8.7m, 30.1m2 shed-scale) and 15bcb55d (27.8, 12.2m, 181.4m2, 22m N-S elongated, wrong orientation/scale) as neighbours. Identity provisional.
Chosen GERS d2187fa1-23ba-4628-8466-2d4fcca153ab (Overture version 2, score 26.8,
dist 13.2m, area 117.7m2). Anchor = footprint ring vertex-mean
(-71.71160722, 41.33766983), never the NRHP point (-71.71146831599998, 41.33751021100005).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.0m, chimney 9.4m from 2.5 storeys and south photo; candidate height 5.57m is ML eave-scale.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text. No
Mapillary imagery used, so no Mapillary attribution applies.

## Stage-5 fix round (2026-12-31)

Central chimney shrunk to photo scale (0.9 m stack, stone lower/brick upper, barely breaking ridge); second-storey south windows aligned with five cornice-break blocks; west ell modelled as distinct lower 1.5-storey mass (5.4 m eave/7.8 m ridge) against 2.5-storey east unit.
Wall material carries explicit base colour; long walls/roofs segmented and openings offset proud to avoid bowtie clipping. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and compared with nomination photo. Status held, publishable false, no score claimed; awaiting independent re-judge.

## Stage-7 fix round (2026-12-31)

Stage-5 regression reversed: west ell restored to the uniform 2.5-storey five-bay block as photographed (ell raised c.1900 with full second floor per Section 7) - single 6.2 m eave / 9.0 m ridge / south front plane; triple west window rebuilt as three lights at photo scale and bay above the door narrowed/shallowed with side lights; cornice-break blocks made flush with the uniform front/eave (no floating slabs); north dormers lowered/shrunk (peaks ~7.9 m, below ridge) so they no longer peek over as pyramid peaks; chimney cap small and pale. Identity-provisional flag unchanged.
Stage-5 colours/panelization/opening offsets, FOOTPRINTS/GERS/anchor unchanged. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (hash match); `render.png` re-rendered facing principal facade and compared with nomination photo. Status held, publishable false, no score claimed; awaiting independent re-judge.

## Judge reviews

# 76000008 — Babcock House — Independent Judge

Final scores: 3.5/3.5/3/3.5/3 = 3.3
Verdict: HELD
Largest discrepancy: The central chimney is an oversized dark slab towering over the ridge, where the south photo shows only a small chimney barely breaking the roofline.
footprintProblem: unsure-match

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores are massing/openings/features/materials/footprint, 0.5 steps, 1-5. Independent judge; sculpt.py/README.md not edited. Evidence: README match decision, nomination Section 7 text and main photo(s) in cache-washington-3, render.png.

## Justification

- Massing 3.5: 2.5-storey five-bay gable block facing south with dormers matches Section 7/photo p.1; original east unit + west ell evolution is not legible as separate masses.
- Openings 3.5: off-centre door, triple window west ground floor, bay above door, double south dormer and two north dormers all present; upper south count/cornice-break alignment approximate.
- Features 3: bay window, dormers, cornice-break blocks and steps present, but chimney scale/colour dominates and complex cornice is reduced to blocks.
- Materials 3.5: naturally stained dark shingles with pale trim match text/photo.
- Footprint 3: PROVISIONAL identity — reassigned by size/orientation (13.2 m, 117.7 m2, E-W axis) rejecting shed-scale nearest and wrong-orientation larger candidate; plausible, unverified, hence unsure-match.

## Regression / detail pass

Chimney silhouette exaggerated; otherwise irregular fenestration largely preserved, triple/bay/dormer features not over-complicated.

## Concrete fixes

1. Shrink chimney to photo scale, stone-and-brick colour, set at ridge position shown.
2. Align second-storey south windows with cornice breaks and verify five-bay count against photo.
3. Model west ell as lower 1.5-storey mass distinct from east unit.

## Independent re-judge — stage-5
Re-judge scores: 3/3/3/3.5/3 = 3.1
Verdict: HELD
Largest discrepancy: The stepped-down west ell contradicts the present house in the south photo — a uniform two-and-a-half-storey five-bay block, the ell having been raised c.1900 per Section 7.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3 — five-bay south-facing gabled form is present, but modelling the west ell as a distinct lower 1.5-storey mass (the stage-3 judge's fix) is a regression against the photographed present form and Section 7's account of the ell roof being raised with a full second floor inserted c.1900; the two north dormers also peek over the ridge as spurious pyramid peaks. Openings 3 — off-centre door, triple west ground-floor window, bay above the door and double south dormer are present and second-storey south windows align in five bays, but the triple window and bay are overscaled picture-window slabs and the dormer sits on the lowered ell roof rather than the main roof as photographed. Features 3 — the chimney is shrunk to photo scale, barely breaking the ridge, fixing the stage-3 slab, but its stone/brick split is not legible, the cap is a dark slab, and the cornice-break blocks read as floating white slabs on the ell eave. Materials 3.5 — naturally stained dark shingles with pale trim match text and photo. Footprint 3 — identity remains provisional, reassigned by size/orientation rejecting shed-scale and wrong-orientation candidates, hence unsure-match.

## Independent re-judge — stage-7
Re-judge scores: 4/3.5/3.5/3.5/3 = 3.5
Verdict: PASS
Largest discrepancy: The two north dormers peek over the ridge as small spurious peaks and the cornice-break blocks read as floating pale slabs along the south eave.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 4 — the stage-5 regression is fixed: a uniform two-and-a-half-storey five-bay gable block facing south, as in the present house in photo p.1 and Section 7's account of the ell being raised, with the small central chimney barely breaking the ridge. Openings 3.5 — centre door with bay window above, horizontal triple window on the western south ground floor, five second-storey bays, double south dormer and east door are all present; sash are somewhat tall and regular for the extremely irregular fenestration described. Features 3.5 — bay, dormer, steps and chimney at photo scale are present, but the complex molded cornice is reduced to pale blocks. Materials 3.5 — naturally stained dark shingles with white trim match text and photo. Footprint 3 — identity remains provisional, reassigned by size/orientation rejecting shed-scale and wrong-orientation candidates, hence unsure-match, but at the pass threshold; no other regression versus stage-5.
