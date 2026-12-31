---
nrhp_ref: '04000377'
name: Royal Mill Complex
state: rhode-island
county: Kent
city: West Warwick
address: 125 Providence St.
gers_id: 0d785502-d564-4826-977b-ea3b63cba01f
overture_version: 3
status: held
lon: -71.5160009586207
lat: 41.71371906896552
eave_height_m: 17.5
total_height_m: 24.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000377
sculpt: sculpt.py
anchor:
  lon: -71.5160009586207
  lat: 41.71371906896552
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e00000064f08ba60ee151c0751a0ef049db4440afc3e28112e151c0126745d444db4440e432c92313e151c03cd285fd43db444045b7031a11e151c0749593f540db4440694826f103e151c0c45675fb51db44407a7fcd8305e151c0fe7c5bb054db4440266195c107e151c0772ff7c951db444060730e9e09e151c010165ffe54db44404be4277a05e151c09dbe9eaf59db4440dfce746506e151c0602aec585bdb4440f861ce7d03e151c0b80721205fdb44401cdf28c302e151c0fa2af9d85ddb444035f680d401e151c08250830e5fdb4440c99bb28902e151c0cfe7926060db44404ac4a574fae051c046dfeef66adb4440c7fc9243fae051c00b7f86376bdb4440b0c0fcbaf8e051c0bf49d3a068db4440648b4924f6e051c00a93f30f6cdb4440ce4939a9f9e051c03d049f3072db4440a1f7c61000e151c09a6db8d969db4440a0f42ad700e151c0c98ff8156bdb4440acb3b51902e151c02970575469db4440f37cbc4601e151c071981e0368db4440176de92c0ee151c0dfcd099057db4440ecd396df0ee151c0de6badd458db4440b0b5ad1c10e151c01b2e724f57db4440697fb1080fe151c06fa8ce5955db444041d829560de151c0ac9edd6b52db4440c2d8e7d610e151c067ea1ad24ddb444064f08ba60ee151c0751a0ef049db4440
  bbox:
  - -71.5167932
  - 41.7129199
  - -71.5150233
  - 41.7144223
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: f93402c3-ccc6-4471-8dd1-97ac49d476b0
  judge_agent: 43bb7e8f-3ce8-41bc-bb4f-fb52b7aeb601
  fix_agent: a5f41357-beeb-4a22-8a5d-2b2642cb8d86
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000377 — Royal Mill Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- Royal Mill (1890/1920): 5-story, 450-ft long, 50-ft wide, coursed rubble granite, flat asphalt/gravel roof, stepped brick cornice; facade 17 bays + north tower + 36 bays + south clock tower.
- Two square crenellated towers, quoined corners, granite ashlar belt course, entrance + 3 stories rectangular windows + 5th-story round-arch window; south tower clock extension, 'Royal Mills' panel. 6/9 sash, rock-faced granite lintels/sills. Photo 1 viewed: twin stone towers over long mill, Providence St frontage.
- Complex (7 contributing buildings: middle/south extensions, boiler house+190ft chimney, office, weave shed across river, waste house, storehouse) - MAIN MILL ONLY modelled, rest flagged unmodelled; chosen footprint merges complex masses.

## Match decision

Chosen 0d785502 score 66.9 dist 20.4m area 4777m2 name 'Royal Mills', polygon-overlap 1.00, margin over 6a227446 (54.1, adjacent complex mass). Identity: convergent name+polygon; footprint merged/complex, main building only.
Chosen GERS 0d785502-d564-4826-977b-ea3b63cba01f (Overture version 3, score 66.9,
dist 20.4m, area 4776.8m2). Anchor = footprint ring vertex-mean
(-71.5160009586207, 41.71371906896552), never the NRHP point (-71.51517744504663, 41.71394702728912).

## Stages

- Stage 1: footprint-locked massing/roof/towers as specified in `sculpt.py`.
- Stage 2: identity openings/bays/doors from Section 7 + photos.
- Stage 3: materials/refinement bands, cornices, chimneys/caps; candidate.
- Heights: Eave 17.5m (5 stories)/tower 24.0m from photo proportions; Overture height 16.27m corroborates eave/tower mid-read.

- Stage 5 (judge HELD 3.4, largest first): attached complex masses modelled filling the merged footprint — middle extension (1a, 5-storey), northern ell (90×60ft), south extension (3-storey, two irregular blocks), boiler house with 190ft/58m brick chimney (machicolated cap; sculpt TOTAL now 58.0, front-matter total_height_m not edited), and 40ft-square Italianate office with hipped roof, 3-bay facades, oculus and bracketed cornice in front of the main mill. Crenellations wrap all tower sides, towers raised (22.5/24.2m), quoined corners, plain 1855/1919 inset panels + Royal Mills panel, stepped brick cornice over trim band, stone (coursed-rubble) wall texture, full 53-bay count restored (17 north + 36 south of north tower, both long facades, 5 floors). Segmented walls/bands + explicit-offset window panels. Regression vs stage-3: main bar/towers/clock/belt course retained at documented dimensions, window rhythm regular, no hipped tower roofs or spire invented; weave shed across river, waste house and storehouse remain unmodelled (outside chosen footprint). Render compared stage-3 vs stage-5; awaiting re-judge, no new score claimed. Candidate = `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 04000377 Royal Mill Complex

Judge did not sculpt. Evidence: README/sculpt.py, nomination Text §7 + Photo 1 in cache-kent-1, candidate geometry in code (candidate = stage-3, hash-verified; render `judge-render.png` attempted repeatedly — see note). Pass bar: mean ≥3.5, none <3, footprint ≥3. Scores are massing/openings/features/materials/footprint.

Final scores: 4/4/3.5/3/2.5 = 3.4
Verdict: HELD
Largest discrepancy: Main mill only (≈137×15 m bar + towers) inside a 4,777 m² merged complex footprint — middle/south extensions, northern ell, boiler house/chimney, office and weave shed are unmodelled, so the model fills well under half its GERS outline.
footprintProblem: merged

## Justification
- Massing 4: Main bar is dimensionally exact (450×50 ft ≈ 137×15.2 m), 5 storeys, flat roof, and the two square crenellated towers sit at the documented positions (north tower ≈17 bays from the north end, clock tower at the south end) as in Photo 1; towers could be taller relative to the eave and the 90×60 ft northern rear ell is missing.
- Openings 4: Regular bay rhythm at ≈2.45 m spacing over 5 floors on both long facades, tower entrances, three rectangular tower windows and fifth-storey round-arch windows match §7; bay count is slightly under the documented 17+36=53 after the tower skip, and rear-facade windows are assumed identical.
- Features 3.5: Crenellations (front/back rows only), belt course, clock disc and Royal Mills panel box are present; no quoined corners, inset date panels (1855/1919), stepped brick cornice profile or roof sign, and crenellations do not wrap the tower sides. Silhouette check: crenellated flat towers are correct — no hipped tower roofs (destroyed 1919) and no spire/finial invented.
- Materials 3: Granite-grey-brown walls and dark flat roof are plausible, but stucco texture is wrong for coursed rubble granite and the brick cornice is a dark accent band.
- Footprint 2.5: Identity is convergent (name + polygon overlap) but fit is partial-by-design on a merged outline; that fails the footprint ≥3 gate regardless of main-mill quality.

## Regression / detail pass
Stage-3 crenellation/belt/panel additions are evidence-based and regular; no window irregularity introduced. Detail risk is omission (quoins, panels, side crenellations), not over-complication.

## Concrete fixes
1. Model the attached complex masses filling the footprint (northern ell, middle/south extensions at minimum) or split the footprint; a main-only model cannot pass on this outline.
2. Wrap crenellations around all tower sides, raise towers slightly, add quoins, 1855/1919 + Royal Mills panels and stepped brick cornice.
3. Use a stone/rubble wall texture and restore the full 53-bay count.

Render note: pipeline renderer timed out repeatedly under load for this 1.5 MB candidate (uv and direct python, incl. smaller retry); judging is from sculpt.py geometry + Photo 1. Re-render `judge-render.png` when load allows and amend if it contradicts the above.

## Independent re-judge — stage-5 (judge did not sculpt; candidate = rounds/stage-5.gltf, hash-verified; render rejudge-render.png vs cache-kent-1 Photo 1 + Text)

Re-judge scores: 4/4/3.5/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Rear middle/south extensions read as a large dark slab behind the main mill and the office is underscaled in front; roof sign absent.
footprintProblem: merged

Justification: Massing 4 — 450x50ft 5-storey main mill, raised crenellated towers, northern ell, extensions, boiler house with 58m chimney and office now fill the complex. Openings 4 — full 53-bay (17+36) regular rhythm both long facades, tower entrances/round-arch windows read in render. Features 3.5 — crenellations wrap towers, quoins, 1855/1919 and Royal Mills panels, stepped brick cornice, clock present. Materials 3.5 — stone texture/brick accent plausible, walls render pale. Footprint 3.5 — merged outline now substantially filled; weave shed across river/waste house/storehouse outside chosen footprint remain unmodelled. Regression vs stage-3: main mill/towers retained at documented dimensions, no hipped tower roofs/spire invented, window regularity preserved.
