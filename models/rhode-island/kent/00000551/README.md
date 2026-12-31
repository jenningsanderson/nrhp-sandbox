---
nrhp_ref: '00000551'
name: Rice City Historic District (Boundary Increase)
state: rhode-island
county: Kent
city: Coventry
address: 2172 Plainfield Pike
gers_id: 172b016d-4ff7-4120-ac50-8ab25620d19c
overture_version: 4
status: held
lon: -71.78136866
lat: 41.70147543
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000551
sculpt: sculpt.py
anchor:
  lon: -71.78136866
  lat: 41.70147543
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000880be5e901f251c0e15dd328c9d944403bcd5da601f251c03476d377c8d94440fa6d3e6400f251c0512d228ac9d9444071427cbb00f251c075bb4d6ecad94440b9f479d6fff151c0eb19c231cbd944407da87eef00f251c0a2ebc20fced94440ce52b29c04f251c0aafc21eccad9444099709ea003f251c0db44775ac8d9444028452bf702f251c0dbfcbfeac8d9444070dd83c602f251c011fc146cc8d94440880be5e901f251c0e15dd328c9d94440
  bbox:
  - -71.7815315
  - 41.7014268
  - -71.7812401
  - 41.701601
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; assumptive/reassigned/merged-or-partial-complex identity per
  README match decision; ships held with quality noted
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; assumptive/reassigned/merged-or-partial-complex identity
    per README match decision; ships held with quality noted
  sculptor_agent: f93402c3-ccc6-4471-8dd1-97ac49d476b0
  judge_agent: 43bb7e8f-3ce8-41bc-bb4f-fb52b7aeb601
  fix_agent: a5f41357-beeb-4a22-8a5d-2b2642cb8d86
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000551 — Rice City Historic District (Boundary Increase)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- William Carpenter Farm c.1845: 1.5-story, 5-bay, flank-gabled, center-chimney Greek Revival house, wood weatherboard, stone foundation, asphalt roof; two 1-story side additions.
- Entrance Greek Revival frame, narrow sidelights, paired Victorian brackets; east ell full-width porch with oversize scrolled brackets; west ell repeats main roofline/detailing. Photo 1 south side viewed: white clapboard, dark shingle roofs, centre door, lower ell left, porch right.

## Match decision

Chosen 172b016d score 25.7 dist 14.3m area 262m2, nearest footprint <=25m on Plainfield Pike frontage, flagged assumptive; merged house+ells outline. Rejected 06d13d18 (46.8m) etc. as farm/neighbour buildings. Identity: assumptive, provisional.
Chosen GERS 172b016d-4ff7-4120-ac50-8ab25620d19c (Overture version 4, score 25.7,
dist 14.3m, area 261.7m2). Anchor = footprint ring vertex-mean
(-71.78136866, 41.70147543), never the NRHP point (-71.78116677099996, 41.70167824200007).

## Stages

- Stage 1: footprint-locked massing/roof/towers as specified in `sculpt.py`.
- Stage 2: identity openings/bays/doors from Section 7 + photos.
- Stage 3: materials/refinement bands, cornices, chimneys/caps; candidate.
- Heights: Eave 3.4m/ridge 6.2m from 1.5 stories in photo; Overture height 4.73m is ML mid-roof read.

- Stage 5 (judge HELD 3.0, largest first): solid front porch block deleted; open full-width porch rebuilt on east ell only (deck, 3 columns, shed roof, oversize scrolled brackets, rail), freeing centre Greek Revival door + narrow sidelights + paired Victorian brackets + hood. Main depth shrunk 10m→8m (14×8m, 5 bays); both ell ridges rotated parallel to main ridge; walls whitened to near-white clapboard texture, foundation band stone-grey. Long walls segmented and windows are explicit-offset panels so the south rhythm survives rendering. Regression vs stage-3: massing/roof/chimney/5-bay rhythm retained, no irregular detail added; render compared stage-3 vs stage-5 (porch block gone, door/windows read). Identity remains assumptive/provisional (district boundary increase, barn/well house/shed unmodelled, match unverified) — awaiting re-judge, no new score claimed. Candidate = `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 00000551 Rice City Historic District (Boundary Increase) / William Carpenter Farm

Judge did not sculpt. Evidence: README/sculpt.py, nomination Text §7 + Photo 1 (south side) in cache-kent-1, candidate render `judge-render.png` (candidate = stage-3, hash-verified). Pass bar: mean ≥3.5, none <3, footprint ≥3. Scores are massing/openings/features/materials/footprint.

Final scores: 3/3/2.5/3.5/3 = 3.0
Verdict: HELD
Largest discrepancy: Solid porch block across the main south facade obscures the centre Greek Revival entrance and two of the five bays; the documented full-width porch belongs on the east ell, not the main house front.
footprintProblem: merged

## Justification
- Massing 3: 1.5-storey flank-gabled main block, centre chimney and two lower 1-storey side ells read correctly against Photo 1, but main block (16×10 m) is deep/long for a 5-bay house, ell roofs are gabled front-to-back whereas the photo's west ell ridge runs parallel to the main ridge, and the added front porch mass is not in the photo.
- Openings 3: Code has the correct 5-bay south rhythm (4 windows + centre door), gable-end attic windows and ell windows, regular and uncluttered; in the render only one south window and a sliver of door survive the porch block, so the identity facade does not read.
- Features 2.5: Sidelight/door-head trim boxes and steps are present, but no paired Victorian brackets, no oversize scrolled porch brackets, porch columns are buried inside a solid walled block, and the chimney cap reads as a flat slab. Identity flag: this is a district boundary increase — only the Carpenter house is modelled; contributing barn/well house/shed are unmodelled and the match itself is assumptive (score 25.7, 14.3 m), so identity is provisional.
- Materials 3.5: White/cream clapboard and dark asphalt roof match the photo; stone foundation is only a dark accent band and walls render tan rather than white.
- Footprint 3: Model extent 22×14 m broadly fills the 262 m² merged house+ells outline, but the porch projects beyond the documented plan and the assumptive match is unverified.

## Regression / detail pass
Stage-3 bands/trim did not add irregular detail, but the stage-1 porch walls (not an open porch) are a silhouette error that stage-2 columns cannot fix; long-wall triangulation also swallows facade windows in the render — segment long walls so openings survive rendering.

## Concrete fixes
1. Delete the solid front porch block; rebuild as an open full-width porch on the east ell only, with columns and scrolled brackets, freeing the centre door + sidelights.
2. Rotate ell roofs so ridges run parallel to the main ridge (west ell per Photo 1); shrink main depth toward ~8 m.
3. Add paired entrance brackets, lighten walls to white, make foundation band stone-grey; verify the assumptive footprint against the 2172 Plainfield Pike house before any pass.

## Independent re-judge — stage-5 (judge did not sculpt; candidate = rounds/stage-5.gltf, hash-verified; render rejudge-render.png vs cache-kent-1 Photo 1 + Text)

Re-judge scores: 3.5/3/3.5/3/3 = 3.2
Verdict: HELD
Largest discrepancy: South windows render as oversize dark slabs (one bay narrow) on tan-cream walls, versus the small white-trimmed sash on white weatherboard in Photo 1; the east-ell porch roof also reads as a second main roof.
footprintProblem: merged

Justification: Massing 3.5 — solid porch block deleted, main depth 8m, ell ridges parallel, centre chimney and open east porch with columns/brackets/rail now match §7/Photo 1. Openings 3 — centre door/sidelights freed and 5-bay rhythm present, but window scale/regularity in render is poor. Features 3.5 — paired brackets, hood, scrolled porch brackets present; chimney cap still slab-like. Materials 3 — dark roof/stone-grey foundation improved, walls still tan not white. Footprint 3 — fills merged house+ells outline, but match remains assumptive/unverified and district barn/well house/shed unmodelled. Regression vs stage-3: clear improvement, no over-complication; segmented walls keep facade openings visible.
