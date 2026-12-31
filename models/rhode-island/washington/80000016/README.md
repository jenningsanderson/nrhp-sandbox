---
nrhp_ref: '80000016'
name: District Schoolhouse No. 2
state: rhode-island
county: Washington
city: Charlestown
address: Old Post Rd.
gers_id: 091dc2fc-8ef0-45e3-a103-75661084d4a0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.65047815
lat: 41.38535696428572
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000016
sculpt: sculpt.py
anchor:
  lon: -71.65047815
  lat: 41.38535696428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000001e8a027da2e951c070383d3954b14440eec04a4fa2e951c0f408241752b14440a1f2542ca3e951c065d8727852b144406bf3ffaaa3e951c03c1d7eed4fb14440e41e01929fe951c00e43f5204eb144401a1e56139fe951c036fee9ab50b14440f6ce0df29fe951c03c8d0f0e51b14440083d9b559fe951c0347cb03154b1444067a1f88c9fe951c07c702d4954b14440790ceab69fe951c07bf42b4256b14440b97f76d1a1e951c02167abdc55b1444012b1d2eea1e951c02738503b57b14440173ac0dda3e951c09e2633de56b1444071f8eea0a3e951c0a593b60254b144401e8a027da2e951c070383d3954b14440
  bbox:
  - -71.6506266
  - 41.3851968
  - -71.6503342
  - 41.3854746
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 26ede3a7-b6a4-4a53-a66f-be93219a1f87
  judge_agent: e8814abe-073c-426b-b15c-bb38d17e31d8
  fix_agent: 92c236c4-d673-4d09-aa4e-312005c4aee2
  rejudge_agent: 6f9d8e88-916b-452d-ace8-37d5c0d03d92
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000016 — District Schoolhouse No. 2

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`,
cache render-80000016.png) and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1838 school moved 1973 to Cross Mills, faces south on Old Post Road, set back <=40 ft; 20.5 ft wide x 26 ft deep (6.25x7.92 m), clapboard, wood-shingle gable roof, rock-faced granite foundation, no cellar.
- Front (south gable) central window flanked by two doorways with three-pane transoms, four-panel doors, granite stoop/step blocks; three 6/6 windows each side, none in rear; single short slim brick chimney through peak near front; plain fascia/flat-board enframements; white walls, black doors/sash/shutters (single board-and-batten shutter per window).
- Photo 1 (view from southeast) viewed: confirms gable-front form, two doors, side windows with shutters, chimney near front.

## Match decision

Candidate 091dc2fc score 90.0, point-in-footprint, dist 0.0 m, but area ~481 m2 is ~10x the documented 49.5 m2 school: a merged ML footprint covering the library/schoolhouse/archive cluster west of Cross Mills Public Library (school west of library; 2013 archive next to school). Explicitly NOT modelled at footprint size: documented 6.25x7.92 m school inset in the southwestern part of the merged footprint, identity/position provisional, held. Rejected ed1c0de5 rectangle 64 m west (139 m2, likely the 2013 archive/museum) as too large and newer. Mapillary panorama search 300 m: 0 returned, no imagery used.
Chosen GERS 091dc2fc-8ef0-45e3-a103-75661084d4a0 (Overture version 2, area 490.3 m2,
height 4.983022689819336, sources ['OpenStreetMap', 'Microsoft ML Buildings']).
Anchor = footprint ring vertex-mean (-71.65047815, 41.38535696428572), never the NRHP
point (-71.65055654699995, 41.38540454100007). Candidates/matches from
rhode-island-matches.json + overture-ri-candidates.json (Overture 2026-12-16.0);
Block Island refs re-fetched same release (see match decision). Mapillary
panorama search checked where identity was in doubt; results in match
decision, no Mapillary imagery used, no attribution owed.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 3.4 m /
   total 5.6 m from documented storeys/form and photos
   (Overture height: 4.983022689819336).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text;
complex buildings outside the chosen footprint are flagged, not invented.

## Stage-5 fix (2026-12-31, fix agent; neither sculptor nor judge)

- Three evenly spaced 6/6 side windows each side now read (opening planes offset proud of segmented walls; outward reference set to inset school centre, not merged-footprint centroid — east windows were previously offset inside). Rear blank.
- Both front doorways equally legible: black four-panel doors, three-pane transoms, central window with single black shutter; slim brick chimney through peak near front, oversized cap removed.
- Explicit documented base colours: white clapboard walls, black doors/sash/shutters, granite foundation band.
- Judge fix 5 (separate school-only footprint) NOT applied: no school-only footprint available in cache and FOOTPRINTS/anchor must stay unchanged; documented 6.25x7.92 m school kept inset, not inflated to cluster. Remains held one-of-several.
- Verification: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Judge reviews

# Judge — 80000016 District Schoolhouse No. 2 (Rhode Island, Washington County, tranche W5)

Final scores: 4/2.5/3/3/2 = 2.90
Verdict: HELD
Largest discrepancy: The chosen footprint is a merged library/schoolhouse/archive cluster about ten times the documented school, and the model side elevation shows only two of the three documented windows.
footprintProblem: one-of-several

Independent critical judge: README match decision, nomination Section 7 text and main photo(s) in the W5 evidence cache, and render.png were compared. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Provisional/assumptive identity is flagged where the README indicates it; verdict follows the score bar.

## Justification

- Massing 4/5: Correct small gable-front block and roof pitch for the 20.5 x 26 ft school in Section 7 and Photo 1 (view from southeast); proportions read well, though eaves overhang more than in the photo.
- Openings 2.5/5: Section 7 gives a central front window flanked by two doorways and three 6/6 windows on each side, none at rear. The render shows the front window and one clear doorway (second stoop present) but only two side windows, leaving the rear half of the side wall blank where Photo 1 shows a third shuttered window.
- Features 3/5: Granite stoop/step blocks, single shutters and a chimney near the front peak are present, but the chimney is a black block with an oversized pale cap rather than the documented short, slim brick chimney, and the shutters read as oversized pale slabs.
- Materials 3/5: Dark shingle roof and dark foundation band are plausible, but walls are beige rather than the documented white clapboard with black doors, sash and shutters; rock-faced granite is not distinguished.
- Footprint 2/5: Identity/position are provisional per README: the GERS footprint (~490 m2) is a merged cluster ~10x the documented 49.5 m2 school, with the correctly-sized school merely inset in its southwestern part. That is a one-of-several footprint, not a fit.

## Regression / detail pass

No over-complication; if anything under-detailed. Silhouette error is the chimney cap, which reads as a separate slab. Regular side-window rhythm was made incomplete/irregular by omitting the third window rather than spacing three evenly.

## Concrete fixes

1. Add the third 6/6 side window with single board-and-batten shutter on each side elevation, evenly spaced as in Photo 1; keep rear wall blank.
2. Make both front doorways equally legible with three-pane transoms and black four-panel doors flanking the central window.
3. Shrink the chimney to a slim brick stack through the peak near the front and remove the oversized cap.
4. Recolour walls white clapboard, doors/sash/shutters black, foundation rock-faced granite grey.
5. Resolve the merged footprint: obtain/separate a school-only footprint or keep held as one-of-several; do not scale the model to the cluster.

## Independent re-judge — stage-5
Re-judge scores: 4.5/4.5/4/3.5/2 = 3.70
Verdict: HELD
Largest discrepancy: The merged library/schoolhouse/archive footprint is about ten times the documented 20.5x26 ft school, so the correctly sized inset school does not fill its chosen footprint.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 4.5: small gable-front block, roof pitch and slim chimney near the front match Section 7/Photo 1. Openings 4.5: fix verified — three evenly spaced 6/6 side windows, two front doorways with transoms flanking the central window, rear blank per text. Features 4: black shutters, stoops and plain enframements read; fine panel/transom detail is schematic. Materials 3.5: white clapboard and black doors/sash/shutters correct, but foundation renders brown rather than rock-faced granite and roof is flat dark brown. Footprint 2: merged cluster ~481-490 m2 vs documented ~49.5 m2 school, identity/position provisional (one-of-several). No regression vs stage-3; side-window and doorway fixes landed, footprint is the sole bar failure.
Candidate hash verified equal to rounds/stage-5.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.
