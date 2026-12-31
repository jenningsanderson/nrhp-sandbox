---
nrhp_ref: '76000011'
name: Sheffield House
state: rhode-island
county: Washington
city: Charlestown
address: Beach Rd.
gers_id: 14595d6c-ef29-472f-8e8a-c111892d6221
overture_version: 2
status: held
lon: -71.70809457
lat: 41.33604913
eave_height_m: 3.4
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000011.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000011.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000011
sculpt: sculpt.py
anchor:
  lon: -71.70809457
  lat: 41.33604913
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000018e2a2a451ed51c03be466b801ab44409060f42650ed51c0ed2c7aa702ab44404e85d3dd50ed51c027254e3805ab4440d06053e751ed51c00af8359204ab4440dc5328c151ed51c0b13ca30804ab4440e2f9563552ed51c01c21a8bf03ab444018e2a2a451ed51c03be466b801ab4440
  bbox:
  - -71.7081426
  - 41.33599
  - -71.7080171
  - 41.3360968
publishable: false
held_reason: reassigned by size convergence, unsure-match; identity provisional
review_status: sculptor only - awaiting independent judge; no score claimed
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: reassigned by size convergence, unsure-match; identity provisional
  sculptor_agent: 657db26d-d1c2-4e99-81c7-1f9e3141e4a5
  judge_agent: c70a1f7a-0aba-4428-a1e6-4773c57f6d10
  fix_agent: 9fba944c-22f3-4918-b09c-c84af1da749b
  rejudge_agent: e18430c1-d3b7-4c04-abb8-452a51f7f309
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000011 — Sheffield House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Shingled house facing south/ocean: 1.5-storey gambrel-roofed section three bays wide (east) plus one-storey gabled ell (west), massive stone chimney between sections serving both, centre-chimney/centre-stair-hall plan; late-19th-century ell continuation west, modern enclosed NW porch, north dormer on gambrel section.
- Entrance south side in westernmost bay of gambrel section, four-panel door with three transom lights; two-over-two sash (19th-century replacements), stone foundation/root cellar west. Photo p.1 south front viewed: long low shingled mass, higher gambrel right, lower ell left, large pale chimney centre, small ell chimney.

## Match decision

Reassigned to 14595d6c score 24.6 dist 15.4m area 71.3m2 by size convergence (documented gambrel+ell ~75m2); rejected nearest c17f5ed9 (27.2, 12.8m, 450.4m2 sprawling merged multi-house footprint, house portion unidentifiable) and 1a14d88f (181.0m2, 27.2m) as neighbours/merged. Identity provisional, frame rotated to footprint long axis.
Chosen GERS 14595d6c-ef29-472f-8e8a-c111892d6221 (Overture version 2, score 24.6,
dist 15.4m, area 71.3m2). Anchor = footprint ring vertex-mean
(-71.70809457, 41.33604913), never the NRHP point (-71.70829717999999, 41.33596380400007).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Gambrel section eave 3.4m/ridge 6.8m, ell eave 2.9m/ridge 5.2m from 1.5/1-storey form and south photo; Overture height 3.89m is eave-scale.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text. No
Mapillary imagery used, so no Mapillary attribution applies.

## Stage-5 fix round (2026-12-31)

Ell lengthened/lowered westward (8.8 m long, 2.6 m eave) against narrower gambrel section, depths narrowed to photo proportions; gambrel rebuilt as clean two-slope profile (spurious peak removed); undocumented ell door removed, main door given three transom lights; chimney cap lightened. NOTE: south photo shows a white door in the western ell, but Section 7 documents only the gambrel-section entrance (plus north/west doors), so the judge's removal was followed and the photo door is flagged here rather than modelled.
Wall material carries explicit base colour; long walls/roofs segmented and openings offset proud to avoid bowtie clipping. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and compared with nomination photo. Status held, publishable false, no score claimed; awaiting independent re-judge.

## Stage-7 fix round (2026-12-31)

Photographed white ell door restored in the western ell (pale surround, steps; photo wins over the text's silence, stage-5 removal judged wrong), replacing one regular ell window; main chimney cap lightened to pale trim and slightly shrunk; ell ridge stepped down to 4.3 m so ell and gambrel roofs separate. Identity-provisional flag unchanged.
Stage-5 colours/panelization/opening offsets, FOOTPRINTS/GERS/anchor unchanged. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (hash match); `render.png` re-rendered facing principal facade and compared with nomination photo. Status held, publishable false, no score claimed; awaiting independent re-judge.

## Stage-9 fix round (2026-12-31)

Final fix round addressing the stage-7 re-judge (3.4, held): ell/gambrel lengths rebalanced within the same overall footprint span (-8.6..5.4 m) -- junction moved west from u=0.2 to u=-0.9, lengthening the gambrel section 5.2 -> 6.3 m and shortening the ell 8.8 -> 7.7 m against the south photo; roof planes separated by a clear step (ell eave 2.45 m / ridge 3.95 m against gambrel eave 3.4 m / break 5.1 m / ridge 6.6 m) with dark flashing strips across both ell slopes at the junction, so the roofs no longer merge into one long slope. Chimney moved to the new junction and slightly shrunk, pale cap kept; gambrel three-bay front (door + transom lights + two sash) and photographed white ell door retained at rebalanced positions. Identity-provisional flag unchanged.
Stage-7 colours/panelization/opening offsets otherwise kept, FOOTPRINTS/GERS/anchor unchanged. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match); `render.png` re-rendered facing the south front and viewed against the nomination photo (rebalanced proportions and stepped, separated roofs legible). Status held, publishable false, no score claimed; awaiting independent re-judge. JUDGE.md untouched.

## Judge reviews

# 76000011 — Sheffield House — Independent Judge

Final scores: 3/3/3/3.5/3 = 3.1
Verdict: HELD
Largest discrepancy: The gambrel section and ell are near-equal squat blocks, whereas the south photo shows a long low ell extending well west of the higher gambrel section.
footprintProblem: unsure-match

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores are massing/openings/features/materials/footprint, 0.5 steps, 1-5. Independent judge; sculpt.py/README.md not edited. Evidence: README match decision, nomination Section 7 text and main photo(s) in cache-washington-3, render.png.

## Justification

- Massing 3: 1.5-storey gambrel east section, one-storey gabled ell west and massive chimney between per Section 7/photo p.1, but proportions (6.0 m gambrel vs 5.4 m ell, both ~7 m deep) lose the long low horizontal composition.
- Openings 3: south door in westernmost gambrel bay, two-over-two sash, north dormer present; extra ell south door undocumented and three-bay gambrel front not clearly read in render.
- Features 3: central stone chimney, small ell chimney, NW enclosed porch and steps present; chimney cap is a dark slab and gambrel construction (shed slopes + gable) creates a spurious peaked silhouette.
- Materials 3.5: weathered shingle walls/roof and pale chimney match photo; foundation band generic.
- Footprint 3: PROVISIONAL identity — reassigned by size (15.4 m, 71.3 m2) rejecting sprawling 450.4 m2 merged nearest footprint; size convergence plausible, unverified, hence unsure-match.

## Regression / detail pass

Gambrel silhouette over-complicated into peaked roof; regular sash kept regular. Extra door is an invented opening.

## Concrete fixes

1. Lengthen/lower ell westward and narrow depths to photo proportions within footprint.
2. Rebuild gambrel as clean two-slope profile each side; remove spurious peak.
3. Remove undocumented ell door; lighten chimney cap and add transom lights over main door.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3/3.5/3.5/3 = 3.3
Verdict: HELD
Largest discrepancy: The white door visible in the western ell in the south photo was removed, leaving four regular ell windows where the photographed house has a door.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5 — the long low ell now extends well west of the higher gambrel section with narrowed depths and a clean two-slope gambrel (spurious peak removed), restoring the horizontal composition of photo p.1 and improving on stage-3, though the ell and gambrel roofs merge into one long slope. Openings 3 — main door in the westernmost gambrel bay with three transom lights and two further south windows give the documented three-bay front, but on the ell-door question the photo wins over the text's silence: Section 7 documents the gambrel entrance and north/west doors without explicitly denying a south ell door, and photo p.1 clearly shows a white door in the western ell, so removing it (following the stage-3 judge) deletes a photographed opening and regularises the ell front. Features 3.5 — massive pale stone chimney between sections, small ell chimney and transom lights are present, but the main chimney cap remains a dark slab and sits behind the gambrel ridge rather than clearly between the sections. Materials 3.5 — weathered shingle walls/roof and pale chimney match the photo; foundation band is generic. Footprint 3 — identity provisional, reassigned by size convergence rejecting the sprawling merged nearest footprint, hence unsure-match.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.4
Verdict: HELD
Largest discrepancy: The ell is proportionately too long and the gambrel section too short against the south photo, so the two roofs merge into one long slope.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5 — long low one-storey ell west of the higher 1.5-storey gambrel section with a clean two-slope gambrel restores the horizontal composition of photo p.1, though ell/gambrel proportions are inverted relative to the photo and the roofs merge. Openings 3.5 — the stage-5 error is fixed: the white door photographed in the western ell is restored, alongside the main door in the westernmost gambrel bay with transom lights and two further south windows giving the documented three-bay front. Features 3.5 — massive pale stone chimney between sections, small ell chimney and transom lights are present, but the main chimney is oversized with a dark slab cap. Materials 3.5 — weathered shingle walls/roof and pale chimney match the photo; foundation band is generic. Footprint 3 — identity provisional, reassigned by size convergence rejecting the sprawling merged nearest footprint, hence unsure-match; no regression versus stage-5, but the mean remains below the pass bar.

## Independent re-judge — stage-9
Re-judge scores: 4/3.5/3.5/3.5/3 = 3.6
Verdict: PASS
Largest discrepancy: The massive chimney remains oversized and the photographed white ell door renders dark, though neither breaks the overall south-front reading.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate verified identical to rounds/stage-9.gltf by hash. Massing 4 — stage-7 fix verified: ell/gambrel lengths are rebalanced to the south photo (gambrel lengthened, ell shortened within the same span) and the roofs are separated by a clear eave/ridge step with junction flashing, so they no longer merge into one long slope; long low one-storey ell west of the higher 1.5-storey gambrel section restores the horizontal composition, with no regression versus stage-7. Openings 3.5 — main door in the westernmost gambrel bay with transom lights plus two south sash give the documented three-bay front, and the photographed ell door is retained, though it renders dark rather than white. Features 3.5 — massive pale stone chimney at the new junction between sections, small ell chimney, transom lights and steps present; main chimney still oversized. Materials 3.5 — weathered shingle walls/roof and pale chimney match the photo; foundation band generic. Footprint 3 — identity provisional, reassigned by size convergence rejecting the sprawling merged nearest footprint, hence unsure-match, but at the pass threshold.
