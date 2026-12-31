---
nrhp_ref: '85001648'
name: Slocum, Joseph, House
state: rhode-island
county: Washington
city: North Kingstown
address: Slocum Rd.
gers_id: f6553b21-6939-456d-8a18-7d81d10f1e0a
overture_version: 1
status: held
lon: -71.5169874
lat: 41.527321475
eave_height_m: 3.1
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001648.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001648.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001648
sculpt: sculpt.py
anchor:
  lon: -71.5169874
  lat: 41.527321475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003622180717e151c09d5d08837cc344406639bf1715e151c043e4f4f57cc34440a2968b9d15e151c017ddd50682c34440717fe48c17e151c00516c09481c344403622180717e151c09d5d08837cc34440
  bbox:
  - -71.5170624
  - 41.5272373
  - -71.5169124
  - 41.5274056
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
review_status: stage-7 fix round applied per JUDGE.md stage-5 re-judge; awaiting independent
  re-judge; no score claimed
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e26ff035-60f1-4a50-910a-7453d9559172
  judge_agent: 60d3e22d-f2c7-40f9-9681-fcce2b84390e
  fix_agent: 1e2fe4d7-3374-4cd2-89ae-d9df5eaa676c
  rejudge_agent: 964b8291-84bd-4442-9f26-91dda58e00ee
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001648 — Slocum, Joseph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Mid-18th-century plain five-bay 1.5-storey gable-roofed farmhouse, oriented south, Slocum Road west, central-chimney plan around massive stone centre chimney; clapboard except east wall shingled, enclosed porch west, shed-roofed extension north, 2/2 sash (Section 7).
- Photo p.1 viewed: steep roof, large central chimney, west enclosed porch with many lights, south front windows, weathered siding.

## Match decision

All candidates score 0.0, nearest 87.7m: chosen f6553b21 area 170.2m2 as only house-scale footprint whose 10m south front fits five bays with north shed extension making 18.7m depth; rejected 18c9a335 (122.1m2, 8m front), 6ccf7451 (131.3m2, 18m front) and small sheds. NRHP point ~88m south, identity weak/assumptive, held.
Chosen GERS f6553b21-6939-456d-8a18-7d81d10f1e0a (Overture version 1, score 0.0,
dist 87.7m, area 170.2m2). Anchor = footprint ring vertex-mean
(-71.51698740000, 41.52732147500), never the NRHP point (-71.51728857999996, 41.52647062600005).
Mapillary panorama search around the NRHP point returned no coverage, so no
Mapillary imagery was used and no Mapillary attribution applies.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.1m/ridge 6.0m from 1.5 storeys and steep roof in photo; Overture ML height 3.73m under-reads ridge.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering, if any, is a plain band, not modelled text.

## Stage-5 fix round (per JUDGE.md concrete fixes)

North shed extension shrunk/lowered with proper shed pitch and clapboard
walls, subordinate to main block; west porch rebuilt as many-light glazed
enclosure under low shed roof; chimney bulk reduced, concrete-stabilised
stone grey; east wall differentiated as dark shingle. Judge fix 4 (ground/
aerial identity re-verification of the ~88 m offset match) not done - no
ground/aerial evidence in cache; identity remains unverified, held.
Tranche-wide: long walls/roof slopes segmented into bays and opening planes
offset proud of walls so regular sash no longer bowtie-triangulates in
painter-sorted renders; accent colour no longer misused for chimneys/
foundations (glazing uses roof-dark). Verified: `uv run python sculpt.py`
exit 0, `rounds/stage-5.gltf` hash matches `candidate.gltf`, `render.png`
(z-buffer, principal facade) viewed against nomination photo. Status held,
publishable false, no scores.

## Stage-7 fix round (per JUDGE.md stage-5 re-judge)

East shingle wall lightened from roof-dark to accent weathered-shingle
grey, still distinct from the light clapboard faces; no geometry, footprint,
GERS or anchor change. Identity remains the weak/assumptive ~88 m offset
match, unverified on ground/aerial, held — this round does not resolve it.
Stage-5 panelization, opening offsets and base colours otherwise kept.
Verified: `uv run python sculpt.py` exit 0, `rounds/stage-7.gltf` hash
matches `candidate.gltf`, `render.png` (z-buffer, principal facade) viewed
against nomination photo. Status held, publishable false, no scores.

## Judge reviews

# Judge — 85001648 Slocum, Joseph, House

Final scores: 2.5/3/2.5/3/1.5 = 2.5
Verdict: HELD
Largest discrepancy: North shed extension is modelled as a huge near-flat black roof slab rivalling the main house, overwhelming the documented 1.5-storey five-bay farmhouse.
footprintProblem: unsure-match

Independent critical judge (did not sculpt); nomination Section 7 text and main photo(s) in cache-washington-6 viewed, render.png viewed. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Categories: massing/openings/features/materials/footprint.

## Justification
- Massing 2.5: Steep gable main block and massive centre chimney match Section 7/photo; but shed extension (8x6 m) and west porch distort plan — photo shows modest enclosed west porch and the house, not a second near-equal mass.
- Openings 3: Five-bay south front, gable windows and porch lights are coded; render angle/bowtie shading makes the five bays illegible and porch glazing is not the many-light enclosure in photo.
- Features 2.5: Centre chimney present but oversized/plain; no shingled east wall distinction, porch roof too high/flat.
- Materials 3: Weathered white clapboard/grey roof plausible; extension roof near-black and chimney brown-grey do not distinguish stone chimney/clapboard vs shingle.
- Footprint 1.5: README: all candidates score 0, chosen 87.7 m from NRHP point, weak/assumptive identity — provisional match flagged; verdict follows score bar regardless.

## Regression / detail pass
Over-complication by addition: a plain shed extension became a dominant flat-roof slab (silhouette error). Regular five-bay windows rendered irregular/bowtie.

## Concrete fixes
1. Shrink/lower north shed extension, give it a proper shed pitch and clapboard walls; subordinate it to main block.
2. Model west enclosed porch as many-light glazed enclosure under a low shed roof as in photo.
3. Reduce chimney bulk, use stone colour; differentiate shingled east wall.
4. Re-verify identity on the ground/aerial before any publish: 88 m offset match must be confirmed or replaced.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3/3/1.5 = 2.9
Verdict: HELD
Largest discrepancy: The footprint match is still weak and assumptive — chosen 87.7 m from the NRHP point with all candidates scoring 0 — so identity is unverified.
footprintProblem: unsure-match

Justification: Hash verified candidate.gltf == rounds/stage-5.gltf. Massing 3.5: steep-gabled 1.5-storey main block with massive centre chimney matches Section 7/photo, and the stage-3 dominant black shed slab is fixed — north extension shrunk, lowered and subordinated, though its roof fins still poke oddly behind the east gable in render. Openings 3.5: five-bay south front (four 2/2-type sash plus centre door) now reads regularly with bowtie shading gone; west porch is a many-light glazed enclosure under a low shed roof as in the photo. Features 3: chimney bulk reduced and concrete-stabilised stone-grey per Section 7, east wall differentiated as shingle, but that wall renders near-black, far darker than the photo's weathered shingle — a mild over-correction. Materials 3: weathered light clapboard and grey roof plausible; chimney cap speckling and the black east wall blunt the clapboard/shingle/stone distinctions. Footprint 1.5: judge fix 4 not done (no ground/aerial evidence in cache, README) — identity remains the provisional 87.7 m offset match, so HELD on footprint alone despite a much improved model. No other over-complication.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/1.5 = 3.1
Verdict: HELD
Largest discrepancy: The footprint match is still weak and assumptive — chosen 87.7 m from the NRHP point with all candidates scoring 0 — so identity is unverified.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Hash verified candidate.gltf == rounds/stage-7.gltf. Massing 3.5: steep-gabled 1.5-storey main block with massive centre chimney and subordinated north shed extension matches Section 7/photo, though extension roof fins still poke behind the east gable in render, unchanged from stage-5. Openings 3.5: five-bay south front (four sash plus centre door) reads regularly and the west porch is a many-light glazed enclosure under a low shed roof as in the photo. Features 3.5: chimney is concrete-stabilised stone-grey and the east-wall fix is verified — the shingled east wall now renders weathered grey, distinct from the light clapboard but no longer near-black; the light upper gable triangle still splits that elevation two-tone. Materials 3.5: light clapboard, grey roof, stone-grey chimney and weathered-shingle east wall now distinguish the documented materials. Footprint 1.5: identity remains the provisional 87.7 m offset match, unverified on ground/aerial (README), so HELD on footprint alone. No regression versus stage-5.
