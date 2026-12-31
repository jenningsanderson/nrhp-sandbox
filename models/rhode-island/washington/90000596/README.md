---
nrhp_ref: '90000596'
name: Rodman, Gen. Isaac Peace, House
state: rhode-island
county: Washington
city: South Kingstown
address: 1789 Kingstown Rd.
gers_id: 57c50771-51d3-453d-be97-076fad4fd97f
overture_version: 2
status: held
lon: -71.50921598
lat: 41.46330558
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000596.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000596.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000596
sculpt: sculpt.py
anchor:
  lon: -71.50921598
  lat: 41.46330558
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008af5fc1f96e051c072d41bff4fbb44403625b44096e051c0669c2bef4fbb44403ccbe2b496e051c08395f9fd51bb44402f76b11f98e051c0186f754a51bb444029d082ab97e051c066b6d03a4fbb44405820d50b99e051c0790d558c4ebb4440d672672698e051c08c14257c4abb4440f48b12f497e051c0fe874f954abb44409b5ab6d697e051c0224ac5104abb4440ddf6f35c95e051c027ed574b4bbb44403628507a95e051c0032be2cf4bbb44403de8233a95e051c01b9bc2ef4bbb44408af5fc1f96e051c072d41bff4fbb4440
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e574a858-5cda-444c-962a-e0957080cb66
  judge_agent: 4bcad61a-8d04-457d-971c-bb39acd60337
  fix_agent: a2225db6-ff0f-4cdf-9fee-4db827fceb33
  rejudge_agent: 67197104-1235-4834-ba47-ed417fb5ea35
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-big
---

# 90000596 — Rodman, Gen. Isaac Peace, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered `render.png` with `pipeline/render_gltf_png.py` and compared with
the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed. Held, ships with quality noted.**

## Evidence (nomination Section 7 read; photos viewed)

- 1855 2.5-story dressed-granite Italianate, roughly square main block 43x40ft, 3 bays each side, centre entry under bracketed wooden full-width south porch, wide overhanging cornice, low pyramidal hip roof, central square lantern with low hip roof and paired round-arch windows each side.
- Slightly lower 2.5-story granite service ell 23x20ft rear from east corner of north side; gabled dormers south3/east2/west2, segmental-arch 6/6 sash with arched shutters, full-height sidelight windows flanking front door, 2 brick chimneys main + 1 ell. Photos: corn-shed/stone-wall details ph-01/03, south facade through trees phx-09 viewed; outbuildings not modelled.

## Match decision

Stored candidates at NRHP point are 677-702m2 diagonal strips (neighbours/merged), rejected. Nomination UTM 19/290410/4593040 (NAD27) = (-71.50909,41.46349), ~310m south; chosen 57c50771 from overture-ri-candidates.json there, area306.2m2 vs documented main+ell ~203m2 plus porch: merged/oversize outline. Identity assumptive, held. Mapillary panoramas: none within 300m.
Chosen GERS 57c50771-51d3-453d-be97-076fad4fd97f (Overture version 2, footprint area
306.2m2, Overture height None). Anchor = footprint ring
vertex-mean (-71.50921598, 41.46330558), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 7.6m /
   total 10.6m from documented stories/form and photos.
Gaps/inference: unseen elevations follow the documented rhythm; fine
ornament is bands/blocks; lettering is plain bands, not modelled text.

## Stage-5 fix round (2026-12-31, neither sculptor nor judge)

explicit 3-bay south/east/west segmental-arch sash with shutters both stories, centre door with full-height sidelights under porch, slim brick chimneys, wide bracketed cornice, dormers S3/E2/W2 and lantern paired arches, dressed-granite base colour. Plan already ~43x40ft + 23x20ft ell, so no shrink applied.
Common: long walls/openings panelized and offset proud (triangular
shards were painter-sorted single quads), explicit documented wall
baseColorFactor via stage-5 texture. `rounds/stage-5.gltf` = candidate
(hash-verified), `render.png` faces principal facade, compared with
nomination photo. Status held, publishable false, no scores; JUDGE.md
unedited. FOOTPRINTS/GERS/anchor unchanged.

## Judge reviews

# JUDGE — 90000596 Rodman, Gen. Isaac Peace, House (independent critical judge, tranche W7)

Final scores: 3.5/2.5/3.5/2/2.5 = 2.8
Verdict: HELD
Largest discrepancy: The regular 3-bay Italianate facades do not read — most walls are blank with a single shuttered window and slit-like side windows under an oversize merged footprint.
footprintProblem: too-big

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores in 0.5 steps, 1-5 (massing/openings/features/materials/footprint).
Evidence: README match decision/identity flags, nomination Section 7 text and main photo(s) in cache-washington-7, and render.png viewed. Identity is provisional/assumptive where the README says so; verdict follows the score bar.

## Justification
- **Massing:** 3.5 — Low pyramidal hip roof, central lantern, slightly lower rear service ell and full-width south porch match Section 7 (43x40 ft main block, 23x20 ft ell; phx-09 south facade through trees); block is too long/deep from the merged outline.
- **Openings:** 2.5 — Section 7: 3 bays each side, centre entry with full-height sidelights, segmental-arch 6/6 sash with arched shutters, dormers south 3/east 2/west 2, lantern paired round-arch windows. Render shows one shuttered window, dark porch blob and narrow slits; bay rhythm and arches are lost.
- **Features:** 3.5 — Lantern with low hip roof, gabled dormers, bracketed porch posts and chimneys are present; chimneys are oversize black slabs and the wide overhanging cornice barely reads.
- **Materials:** 2 — Dressed granite block renders flat tan; brick chimneys render black-green; no granite coursing, shutter colour or asphalt-shingle distinction.
- **Footprint:** 2.5 — README: rematch at nomination UTM (~310 m from NRHP point), identity assumptive; 306.2 m2 vs documented main+ell ~203 m2 plus porch — merged/oversize.

## Regression / detail pass
Lantern/dormers are the right silhouette features (not a spire), but black chimney slabs and triangular dormer/window shards over-complicate the roof while the regular 3-bay walls are under-modelled.

## Concrete fixes
1. Lay out explicit 3-bay elevations on south/east/west with segmental-arch 6/6 sash, arched shutters and centre door with sidelights under the porch.
2. Shrink chimneys to brick stacks embedded near the centreline (2 main + 1 ell), colour them brick, and strengthen the wide overhanging cornice.
3. Correct dormer counts (south 3, east 2, west 2) and lantern paired round-arch windows per side as clean rectangles/arches.
4. Apply dressed-granite coursing/colour and pull walls in toward 43x40 ft + 23x20 ft ell within the oversize footprint.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.2
Verdict: HELD
Largest discrepancy: The assumptive merged footprint (306.2 m2 vs documented main+ell ~203 m2 plus porch) still caps an otherwise legible Italianate house.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: low pyramidal hip roof, central lantern, full-width south porch and rear service ell match Section 7/photo phx-09, though the ell reads nearly as tall/long as the main block. Openings 3.5: explicit 3-bay south/east/west segmental-arch sash with shutters, centre door/sidelights under porch, dormers S3 visible and lantern paired arches now read; panes remain shard-like. Features 3.5: bracketed cornice/porch posts and slimmed brick chimneys landed, chimneys still dark slabs. Materials 3: dressed-granite grey tone with trim distinction, but no granite coursing. Footprint 2.5: fixer declined shrink citing documented 43x40 ft + 23x20 ft ell, defensible for modelled plan dimensions, but anchor identity is assumptive and outline merged/oversize, so footprint stays below bar. Regression vs stage-3: bay rhythm, dormer count and lantern fixed; no major new error.
