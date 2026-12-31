---
nrhp_ref: 05001296
name: Pawtuxet Valley Dyeing Company
state: rhode-island
county: Kent
city: Coventry
address: 9 Howard Ave.
gers_id: ab99515e-5182-4e5e-a396-0c74d3ce7107
overture_version: 3
status: held
lon: -71.53720095294118
lat: 41.723529776470585
eave_height_m: 7.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001296.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001296.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001296
sculpt: sculpt.py
anchor:
  lon: -71.53720095294118
  lat: 41.723529776470585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000c42ba4575ee251c09deb45feaadc44408e88731e5fe251c0732a1900aadc4440a1bdfa7868e251c0a31b06989edc4440ee128bce68e251c0a363bd079edc4440d130c6d166e251c0581a9d989adc44402b3a483e65e251c0510f762f9cdc44404f2ad0dd64e251c051572d9f9bdc44403ef08c1164e251c0df5394a69cdc44405607e52263e251c09ff474649bdc4440c6d0fb1065e251c04d028a4798dc44409ee4582863e251c024d1cb2896dc44404ba71a6261e251c0d5cbef3499dc4440b76345685fe251c0dd66857d96dc44408328a95d5de251c03e1f0a0b93dc4440fc28345a58e251c0ff64428298dc44404e7743bf5be251c0c1aa7af99ddc44408682082758e251c083386ae0a2dc4440c42ba4575ee251c09deb45feaadc4440
  bbox:
  - -71.5376469
  - 41.7232374
  - -71.5366304
  - 41.7239683
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; assumptive/reassigned/merged-or-partial-complex identity per
  README match decision; ships held with quality noted
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; assumptive/reassigned/merged-or-partial-complex identity
    per README match decision; ships held with quality noted
  sculptor_agent: f93402c3-ccc6-4471-8dd1-97ac49d476b0
  judge_agent: 43bb7e8f-3ce8-41bc-bb4f-fb52b7aeb601
  fix_agent: a5f41357-beeb-4a22-8a5d-2b2642cb8d86
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001296 — Pawtuxet Valley Dyeing Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- Pawtuxet Valley Dyeing Co Mill: connected single/multi-story rubblestone, brick and frame buildings, irregular footprint, flat built-up roofs, segmental-arch brick windows (1911-22 vocabulary). Photos PDF is placeholder (no photos); text only.
- Pearce Brothers Woolen Mill (pre-1859) north end: 2-story, 84x40ft, parged rubblestone, granite quoins/lintels, 12 north bays, diamond anchor washers. Finishing Room (1921) south leg: 1-story, 165x45ft, brick, flat roof, Howard Ave elevation. Boiler house/chimney historically 70ft iron stack (gone).
- Complex of 3 contributing buildings + dam/tailrace - MAIN MILL only (Pearce + Finishing masses), pump houses/dam unmodelled.

## Match decision

REASSIGNED: top candidate b927219a score 68.9 area 270m2 rejected as small fragment/pump-house-scale piece, not the sprawling main Mill; chosen ab99515e score 67.2 dist 2.8m area 3490m2 polygon-overlap 1.00, size/plan convergence with described irregular Mill (current name Hop's Athletic Performance). Identity: reassigned with evidence, complex merged footprint.
Chosen GERS ab99515e-5182-4e5e-a396-0c74d3ce7107 (Overture version 3, score 67.2,
dist 2.8m, area 3490.3m2). Anchor = footprint ring vertex-mean
(-71.53720095294118, 41.723529776470585), never the NRHP point (-71.53742706493665, 41.72374445382347).

## Stages

- Stage 1: footprint-locked massing/roof/towers as specified in `sculpt.py`.
- Stage 2: identity openings/bays/doors from Section 7 + photos.
- Stage 3: materials/refinement bands, cornices, chimneys/caps; candidate.
- Heights: Eave 7.6m (2-story Pearce block)/9.0m parapet-tower allowance from text storeys; Overture height 6.19m corroborates low mill masses. No photos (placeholder PDF).

- Stage 5 (judge HELD 2.6, largest first): rebuilt to text dimensions — Pearce Brothers block 84×40ft/25.6×12.2m two-storey parged rubblestone with 12-bay north elevation, diamond anchor washers, granite quoins; Finishing Room 165×45ft/50.3×13.7m one-storey brick at its V skew with 6ft box monitor over ~80% of length (glazed sides), exposed rafter tails, 4 segmental-arch bays + plain date plaque on Howard Ave short elevation; invented chimney removed (70ft iron stack gone; boiler-house truncated chimney also omitted per judge fix). Skein Dye House west V leg (125ft, monitor), Old Office at V vertex (60×53ft, 5-bay Howard elevation, 1921 lintel), boiler house, Pearce east/west/south additions, and non-contributing New Warehouse parallelogram filling east lobe. Materials split: parged pale (wall/stucco) vs brick (accent), glass dark (roof), trim quoins/plaque. Segmented walls + explicit-offset panels. Regression vs stage-3: double-depth slabs and generic filler gone, window rhythm regular, no false chimney silhouette; pump houses/dam/tailrace unmodelled, no photos (placeholder PDF) so unseen elevations follow text rhythm. Render compared stage-3 vs stage-5; awaiting re-judge, no new score claimed. Candidate = `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 05001296 Pawtuxet Valley Dyeing Company

Judge did not sculpt. Evidence: README/sculpt.py, nomination Text §7 in cache-kent-1 (Photos PDF is a placeholder — text only), candidate render `judge-render.png` (candidate = stage-3, hash-verified). Pass bar: mean ≥3.5, none <3, footprint ≥3. Scores are massing/openings/features/materials/footprint.

Final scores: 2.5/3/2/2.5/3 = 2.6
Verdict: HELD
Largest discrepancy: Modelled blocks are roughly double the documented depths (Pearce block 52×24 m vs 84×40 ft ≈ 25.6×12.2 m; Finishing leg 56×28 m vs 165×45 ft ≈ 50.3×13.7 m), so the V-plan mill reads as two oversize flat slabs.
footprintProblem: merged

## Justification
- Massing 2.5: Two-storey north block + one-storey south leg + flat roofs are the right idea, but depths are ~2× the text, the narrow V-plan/skew of the 1911–22 buildings and the Finishing Room's 6-ft box monitor (≈80% of its length) are missing, and extra east/west blocks are generic filler. Identity flag: an invented 12.5 m chimney is coded although the historic 70-ft iron stack is gone — and it does not even read in the render.
- Openings 3: 12 regular north bays on the Pearce block match §7 and segmental-arch windows suit the 1921 vocabulary, but 13 arches are placed along the Finishing Room's long side whereas its exposed Howard Ave elevation is the 4-bay short end; many windows are half-buried by long-wall triangulation in the render.
- Features 2: No box monitor, date plaque, diamond anchor washers, granite quoins/lintels, exposed rafter tails or corbelling; pump houses/dam unmodelled (flagged). The chimney is a false silhouette detail.
- Materials 2.5: Single brick texture/colour for everything erases the parged-rubblestone Pearce block vs brick Finishing Room distinction that §7 stresses; walls render uniform tan.
- Footprint 3: Reassigned 3,490 m² merged footprint is broadly filled and the reassignment away from the 270 m² fragment is well evidenced, but filling it with double-depth blocks means plan fit is achieved at the wrong building scale.

## Regression / detail pass
Stage-3 bands/chimney added complexity without evidence (chimney contradicts §7); window regularity in code is good but render occlusion makes bays look irregular — segment long walls. No statue/spire-type error; the chimney-vs-gone-stack is the equivalent silhouette mistake.

## Concrete fixes
1. Rebuild to text dimensions: Pearce 25.6×12.2 m two-storey, Finishing 50.3×13.7 m one-storey at its skew/V angle, with the 80%-length box monitor.
2. Remove the chimney; put 4 segmental-arch bays + date plaque on the Howard Ave short elevation.
3. Split materials: parged rubblestone (pale) north, brick south; add quoins, anchor washers and rafter-tail cornice.

## Independent re-judge — stage-5 (judge did not sculpt; candidate = rounds/stage-5.gltf, hash-verified; render rejudge-render.png vs cache-kent-1 Text, text-only/no photos)

Re-judge scores: 3.5/3/3.5/3/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Non-contributing New Warehouse and additions dominate the V-plan in render while several elevations show sparse/irregular window panels instead of the regular segmental-arch rhythm in §7.
footprintProblem: merged

Justification: Massing 3.5 — rebuilt to text dimensions (Pearce 84x40ft, Finishing 165x45ft at V skew), monitors on Finishing/Skein legs, invented chimney removed. Openings 3 — 12-bay Pearce north and 4-bay Howard short elevation with date plaque present, but other elevations sparse/irregular in render. Features 3.5 — box monitors, quoins, diamond anchors, rafter tails, plaque present. Materials 3 — parged pale vs brick split restored, brick renders oversaturated red and roofs near-black. Footprint 3.5 — text-scale masses now fill merged outline credibly; pump houses/dam/tailrace unmodelled, text-only evidence. Regression vs stage-3: double-depth slabs and false chimney gone, major improvement, no over-complication.
