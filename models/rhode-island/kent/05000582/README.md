---
nrhp_ref: 05000582
name: Centreville Mill
state: rhode-island
county: Kent
city: West Warwick
address: 3 Bridal Ave.
gers_id: 142db43b-1c68-485d-b0f4-63dbcf2a3234
overture_version: 3
status: held
lon: -71.5202845325
lat: 41.69744165
eave_height_m: 17.0
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000582.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000582.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000582
sculpt: sculpt.py
anchor:
  lon: -71.5202845325
  lat: 41.69744165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000029000000cfe1b5a654e151c09b92077d44d94440cfe1b5a654e151c01b08139040d94440ed73c64153e151c01b08139040d94440ed73c64153e151c039b12c3d3fd944408d3743bb54e151c039b12c3d3fd944400a9e42ae54e151c00bc336983cd94440996c979155e151c0e2010a9a3bd944408110244a56e151c071a884cc3ad94440c16f438c57e151c0069ca56439d94440cedb7d3356e151c09648580a37d9444029475c5b53e151c00c87ef0e3ad94440a6c4646053e151c07cf4e1b43bd9444053848a6052e151c023f197bb3bd94440d606825b52e151c047437c163ad94440011cd6af4fe151c035d252793bd94440011cd6af4fe151c03f5af7ea3ed94440bde3141d49e151c03f5af7ea3ed94440bde3141d49e151c0fe70a13c3dd94440d0b3fe3b47e151c0fe70a13c3dd94440d0b3fe3b47e151c03f5af7ea3ed9444064daed693de151c03f5af7ea3ed9444064daed693de151c083eedcc545d9444041a08e2246e151c083eedcc545d9444041a08e2246e151c08729dbd149d94440a7caf78c44e151c08729dbd149d94440a7caf78c44e151c0d5e940d653d94440e8548db946e151c0d5e940d653d94440e8548db946e151c09f888f9955d94440ade3535b45e151c09f888f9955d94440ade3535b45e151c054beb1b15cd9444023c6c61748e151c054beb1b15cd9444023c6c61748e151c09f888f9955d944404d5f196547e151c09f888f9955d944404d5f196547e151c0d5e940d653d94440394778d649e151c0d5e940d653d94440394778d649e151c08729dbd149d94440a58a3d0f49e151c08729dbd149d94440a58a3d0f49e151c083eedcc545d94440ade9301551e151c083eedcc545d94440ade9301551e151c09b92077d44d94440cfe1b5a654e151c09b92077d44d94440
  bbox:
  - -71.5209685
  - 41.6969922
  - -71.5193734
  - 41.6981413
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

# 05000582 — Centreville Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- Centreville Mill: parged rubblestone granite/shale, granite quoins/lintels/sills, corbeled brick cornices with machicolations, subtly pitched flat mill roofs, regular tall windows, diamond beam anchors.
- Building 1 (1873) largest: 5-story, 286x70ft, 19 bays, south/Bridal Ave, stair towers; Building 4/4A 4-story west (4A 68x33ft at 45deg); Building 2/3 north wing 5-story connector/tower. Photo 1 viewed: long 5-story south block, round-capped stair tower, white 1-story modern addition in front (not modelled as historic).
- One contributing building of connected components - main Building 1 + attached west/north masses within chosen footprint; dam/headrace/tailrace structures unmodelled.

## Match decision

Chosen 142db43b score 54.5 dist 70.3m area 4605m2 name 'Centreville Mill' name-sim 1.00, polygon-overlap 0.98; no rival. Identity: convergent name+polygon; T-shaped merged footprint.
Chosen GERS 142db43b-1c68-485d-b0f4-63dbcf2a3234 (Overture version 3, score 54.5,
dist 70.3m, area 4605.0m2). Anchor = footprint ring vertex-mean
(-71.5202845325, 41.69744165), never the NRHP point (-71.52024415472033, 41.698753876864885).

## Stages

- Stage 1: footprint-locked massing/roof/towers as specified in `sculpt.py`.
- Stage 2: identity openings/bays/doors from Section 7 + photos.
- Stage 3: materials/refinement bands, cornices, chimneys/caps; candidate.
- Heights: Eave 17.0m (5 stories)/stair tower 19.5m from photo; Overture height 9.57m rejected as ML under-read of 5-story block.

- Stage 5 (judge HELD 3.2, largest first): full-length glazed box monitor added on Building 1 (trim-clad, regular sash rhythm both sides, flat cap); round cone-capped tower deleted and stair tower rebuilt square 22×22ft/6.7m at centre of south elevation, aligned with primary entrance, shallow hipped roof, corbelled machicolated brick cornice, south hoist doors, oriel top windows, plain 1871 date block, quoined corners. Building 1 north (both segments) and east elevations fenestrated, basement windows south/east; granite quoins, diamond anchor washers at floor lines, machicolation row under south cornice. Building 4A rebuilt to text size 68×33ft/20.7×10.1m at 45° with southeast/southwest fenestration; north wing split Building 2 (5-storey) / Building 3 (4-storey) / Building 13 (3-storey) with north-end windows. Segmented walls/bands + explicit-offset panels. Regression vs stage-3: Building 1 19-bay south rhythm, west/north masses and floor bands retained regular, no invented silhouette (cone gone); dam/headrace and 1965 south addition unmodelled. Sculpt TOTAL now 21.0 (tower hip; front matter not edited). Render compared stage-3 vs stage-5; awaiting re-judge, no new score claimed. Candidate = `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 05000582 Centreville Mill

Judge did not sculpt. Evidence: README/sculpt.py, nomination Text §7 + Photo 1 in cache-kent-1, candidate geometry in code (candidate = stage-3, hash-verified; render `judge-render.png` attempted repeatedly — see note). Pass bar: mean ≥3.5, none <3, footprint ≥3. Scores are massing/openings/features/materials/footprint.

Final scores: 3.5/3.5/2.5/3/3.5 = 3.2
Verdict: HELD
Largest discrepancy: Building 1's full-length glazed box monitor — its defining roof silhouette in §7 — is missing, replaced by a plain flat slab; the south stair tower is also modelled round with a cone cap at u=2 where §7/photo show a square 22×22 ft ashlar tower at the centre of the south elevation with a shallow hipped roof.
footprintProblem: merged

## Justification
- Massing 3.5: Building 1 is dimensionally right (286×70 ft ≈ 87×21 m modelled 87×23 m, 5 storeys), with 4-storey west Building 4/4A (angled prism) and north Buildings 2/3 masses giving the T-plan; missing monitor and wrong tower form flatten the silhouette, and north-wing heights are guessed.
- Openings 3.5: Correct 19-bay × 5-floor regular south rhythm with shorter top-floor windows, plus west/north-wing bays; Building 1 north/east elevations are blank, the centre south door is not aligned with the stair tower as §7 states (tower at u=2, door at centre), and no basement windows.
- Features 2.5: Corbelled-cornice bands and floor bands only; no box monitor, machicolations, granite quoins, diamond beam anchors, or ashlar stair-tower face. Identity flag: round tower + cone cap is an invented silhouette detail (cf. spire-vs-statue class of error).
- Materials 3: Parged-rubblestone tone is plausible and stucco texture suits parging better than bare stone, but brick cornices read as dark bands and granite trim is absent.
- Footprint 3.5: Model broadly fills the 4,605 m² T-shaped merged footprint (name + polygon convergence), though the south-west prism and north masses are approximate and dam/headrace structures are unmodelled.

## Regression / detail pass
Stage-3 bands are regular and evidence-based; the defect is stage-1 silhouette omission (monitor, tower form), not stage-3 over-complication. Window regularity in code is good.

## Concrete fixes
1. Add the full-length box monitor with glazed vertical sides on Building 1; rebuild the stair tower rectangular in ashlar with corbelled machicolated cornice, aligned with the primary entrance.
2. Fenestrate Building 1 north/east elevations and basement; add quoins, anchor washers and machicolation detail.
3. Verify west 4A angle/dimensions (68×33 ft at 45°) and north-wing heights against §7/photo.

Render note: pipeline renderer timed out repeatedly under load for this candidate (uv and direct python, incl. smaller retry); judging is from sculpt.py geometry + Photo 1. Re-render `judge-render.png` when load allows and amend if it contradicts the above.

## Independent re-judge — stage-5 (judge did not sculpt; candidate = rounds/stage-5.gltf, hash-verified; render rejudge-render.png vs cache-kent-1 Photo 1 + Text)

Re-judge scores: 4/4/3.5/3.5/3.5 = 3.7
Verdict: PASS
Largest discrepancy: West Building 4/4A junction reads near-detached in render and north-wing (2/3/13) heights/massing remain approximate; dam/headrace unmodelled.
footprintProblem: merged

Justification: Massing 4 — full-length glazed box monitor restored, square 22x22ft stair tower at centre south with shallow hip replaces invented round cone tower, T-plan masses present. Openings 4 — 19-bay south rhythm plus north/east/basement fenestration, entrance aligned with tower, regular in render. Features 3.5 — machicolated corbelled cornice, quoins, diamond anchors, hoist doors, oriel windows, 1871 date block. Materials 3.5 — parged rubblestone tone with brick/granite contrast plausible. Footprint 3.5 — broadly fills merged T outline; 1965 south addition/dam unmodelled. Regression vs stage-3: monitor/tower silhouette corrected with no loss of bay regularity or invented detail.
