---
nrhp_ref: '83001348'
name: Allen, Charles, House
state: delaware
county: new_castle
city: Christina
address: 855 Canoe Rd.
gers_id: 42d88866-bb58-477c-aba1-0637dc92dec3
overture_version: 2
status: finished
lon: -75.677609175
lat: 39.646162825
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001348
anchor:
  lon: -75.677609175
  lat: 39.646162825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a5828aaa5feb52c055e69c8eb6d24340883bcdb85feb52c0d3dfa69ab4d243406b871ae05deb52c0c779a466b4d24340e2e82add5deb52c0daa21694b3d24340e27899bc5ceb52c057f20c75b3d243408f3523835ceb52c00d068d4fb7d2434006f0bb8e5deb52c05b2d0b81b7d243407763e6a75deb52c0d207814bb6d24340a5828aaa5feb52c055e69c8eb6d24340
  bbox:
  - -75.6777174
  - 39.6461016
  - -75.6775215
  - 39.6462251
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001348 — Allen, Charles, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text pp.1-2: 'two story, three bay, single pile, gable-roofed dwelling'; east endwall 'two story, one bay frame addition with a shed-roofed facade porch'; rear 'one story, flat-roofed, stuccoed addition'; 'seven course common bond over rubble stone foundation...raised basement'; 'rebuilt interior chimney rises between the two attic windows on the east endwall'; facade/rear symmetrical 3-bay center door, rectangular transom, 6/6 second, 3/1 first; frame wing aluminum/asbestos siding, porch 'four square posts', jigsawn brackets. Photo p.1 facade+west gable+wing; p.2 caption page.

Match decision: Top candidate: exact Overture name 'Charles Allen House', score 46.9, dist 10.2 m, area 144.7 m2; footprint cleanly splits brick main (west), frame wing+porch (east/south), rear stucco addition (north).
Identity confidence: confident - exact name + plan match. Chosen GERS 42d88866-bb58-477c-aba1-0637dc92dec3 v2,
score 46.9, dist 10.2 m, area 144.7 m2,
Overture height 3.0547659397125244, name 'Charles Allen House', evidence ['dist 10.2m', "name-sim 0.68 'Charles Allen House'"].
NRHP point [-75.67749866799994, 39.64630959100003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.677609175, 39.646162825), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: 2-story 3-bay brick gable main, lower 2-story frame east wing with shed porch, 1-story flat rear addition, stone raised basement.
1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   porches/chimneys/dormers as documented.

Heights: eave 6.4 m, total 9.4 m. Two-story brick main block: eave 6.4 m, gable ridge 9.4 m from Photo p.1 proportions; Overture height 3.05 m rejected.
Uncertainties: Rear elevation openings inferred from text symmetry; wing siding colour pale in photo modelled as trim bands only (single wall material).
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage-5 fix (judge NJ22, HELD 3.4)
Material contrast restored (text p.1): brick texture/palette now only on
the main-block facade and endwalls; the pale frame east wing, the
stucco rear addition, the stucco-covered rear wall and both stuccoed
gables use the pale trim palette (baseColorFactor [0.90,0.87,0.79],
wall baseColorFactor = brick WALL with light brick pattern, so flat
renderers also read the contrast). Raised basement now dark stone.
Related judge notes: four porch posts are square, shed porch roof pulled
inside the footprint south edge, chimney lowered to 9.8 m. Regression
check: massing, 3-bay regularity and openings unchanged.
candidate.gltf = rounds/stage-5.gltf (cmp clean), render checked:
brick main vs pale wing/rear/gables clearly distinct.

## Judge reviews

# Judge NJ22 — 83001348 Allen, Charles, House

Final scores: 3.5/4.0/3.5/2.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Single brick wall material is applied to the pale frame east wing, stucco rear addition and stuccoed gables, erasing the documented material contrast.
footprintProblem: none

Justification: Massing/roof 3.5: 2-story single-pile gable main, lower 2-story east wing and 1-story flat rear addition match photo/text, though shed porch protrudes deep south of the wing facade. Openings/bays 4.0: regular symmetrical 3-bay facade/rear, centre door, wing door/window and west sash follow evidence. Features 3.5: raised basement, four porch posts, brackets, steps and east-end chimney present; posts round not square and chimney overshoots ridge/total height. Materials/color 2.5: WALL brick palette [0.52,0.30,0.24], embedded texture averages (127,73,59) and roof baseColorFactor [0.30,0.30,0.32] suit main block only; frame siding/stucco parts wrongly share brick texture (wall has baseColorTexture, no baseColorFactor). Footprint fit 3.5: clean 144.7 m2 plan split, docked for porch extending beyond footprint line.

Identity: Confident: exact Overture name 'Charles Allen House', 10.2 m distance, and plan split converges with nomination.

## Re-judge NR17 (separate judge, did not sculpt/fix; stage-5)
Re-judge scores: 3.5/4.0/3.5/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Pale frame/stucco parts are flat trim colour without siding/stucco texture, so contrast is chromatic rather than material-textured.
footprintProblem: none
Justification: Candidate (=rounds/stage-5.gltf, cmp clean) rendered to judge-scratch-NR17 and compared with cache-NC22 photo + prior JUDGE.md. Stage-5 fix verified in render: brick main block clearly distinct from pale frame east wing, stucco rear addition/gables; square porch posts, porch pulled inside footprint, chimney lowered, dark stone basement; massing/3-bay openings unchanged (no regression). Materials palette: brick texture with wall baseColorFactor [0.52,0.30,0.24], trim [0.90,0.87,0.79] pale siding/stucco, roof [0.30,0.30,0.32]. Identity: confident (exact Overture name), as prior judge.
