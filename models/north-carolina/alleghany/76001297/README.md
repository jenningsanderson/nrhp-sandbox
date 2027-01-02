---
nrhp_ref: '76001297'
name: Weaver, William, House
state: north-carolina
county: alleghany
city: Piney Creek
address: SW of Piney Creek on SR 1302
gers_id: f37380b5-7550-4856-9973-2763ce5336f2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; footprint rectangle narrow (7.0m) for main+ell; plan compressed
  to footprint
lon: -81.32472765
lat: 36.50377425
eave_height_m: 6.1
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001297.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001297.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001297
  nomination_ahgs: https://www.ahgs.org/wp-content/uploads/2023/07/WilliamWeaverHouse.pdf
sculpt: sculpt.py
anchor:
  lon: -81.32472765
  lat: 36.50377425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ff902342c85454c042b0aa5e7e4042409ff87b73c95454c0e9c605b17d404240b1dcd26ac85454c0e0a0bdfa7840424011757a39c75454c0398a62a879404240ff902342c85454c042b0aa5e7e404240
  bbox:
  - -81.3247956
  - 36.503692
  - -81.3246597
  - 36.5038565
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; footprint rectangle narrow (7.0m) for main+ell; plan compressed
    to footprint
  sculptor_agent: d7f5be31-484a-474f-b514-fe9e02babc5d S2
  judge_agent: 12d297a4-f9c3-4c1a-bafb-d5e834fc749b J2 independent (did not sculpt)
  fix_agent: f822895a-9030-4139-b882-fcada65fef88 F2
  rejudge_agent: 8773f098-1db1-4d51-a71b-31ec149111a8 RJ2 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001297 — Weaver, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix applied, awaiting independent re-judge.

## Evidence

ca.1848 main block + ca.1890/1895 ell: two-story frame, weatherboards (flush horizontal sheathing front), full stone foundation, sheet-metal gable roof, three-bay front (south) with center three-panel doors both stories, two bays/story east and west elevations, 6/6 sash throughout; original rear ell one bay wide x three deep along west elevation, later extended/raised to two stories with gable roof and rebuilt center chimney; common-bond brick exterior end chimney with corbelled weatherings at east gable end; two-story shed-roof front porch ca.1895, porches also east/west (shed porch in L, west river porch). NPS PDFs not digitized; nomination PDF via AHGS Section 7 read.
Evidence quality: nomination text via AHGS (NPS not digitized); no photos viewed. Mapillary not used.

## Match decision

Chosen GERS `f37380b5-7550-4856-9973-2763ce5336f2` v4, score 37.2, dist 2.8 m,
area 117.0 m², sources Microsoft ML Buildings.
score 37.2, dist 2.8 m, area 117.0 m2 rectangle 7.0x16.9 m; margin 23.4 over 43.5 m2 outbuilding at 26 m. ML rectangle is narrow for main+ell — modelled as main block (south) + ell (north) within footprint, width flagged.
Anchor = footprint ring vertex-mean (-81.32472765, 36.50377425), never the NRHP point
(-81.32465344499997, 36.503774692000036).
Identity held: footprint rectangle narrow (7.0m) for main+ell; plan compressed to footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at 19.4°, 7.0×16.9 m frame), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porches/columns/bands/chimneys/dormers as documented; lettering not modelled.
5. Fix round (stage-5, judge HELD 3.0): main-block ridge rotated to E-W (axis u) so gable ends face east/west and the brick chimney stands at the east gable end under the apex; foundation band recoloured stone grey; second-story ell openings added both sides + north end; front porch now five bays (six posts/level). East/west porches still omitted (7.0 m footprint).

Heights eave 6.1 m / total 8.4 m inferred from documented storey
count and form (Overture height: 4.4774065017700195). Palette WALL [0.9, 0.87, 0.8, 1],
ROOF [0.55, 0.57, 0.58, 1], ACCENT [0.52, 0.3, 0.24, 1], texture wood.
Gaps/inference flagged in held_reason, match decision and sculpt.py comments;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — alleghany/76001297 (independent judge J2, tranche 3; did not sculpt)

Evidence basis: sculptor README/cache in cache-t3-s2 (NPS mostly not-digitized placeholders; substitute NC HPO/NARA/AHGS/SAH text as cited there; Brinegar NPS text+photo), sculpt.py inspection, and render of candidate.gltf via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 2.5/3.5/3/3.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Main-block ridge runs N-S (axis v) making the south front a gable end, contradicting the east gable-end chimney evidence; 7.0 m-wide rectangle compresses main+ell into a narrow bar.
footprintProblem: wrong-shape

## Critique
Massing/roof: two-story main + two-story ell in sheet-metal gable roofs present in outline, but plan is compressed and ell is one bay wide against the west side only by forcing; east/west porches absent. Openings: three-bay south front with center doors both stories and two-bay sides correct; ell windows single-story only despite raised two-story ell, five-bay front porch reduced to four posts. Features: two-story shed front porch, east brick chimney (on side, not gable end, due ridge error) and ell center chimney present; scroll brackets/chamfered posts absent. Materials: white weatherboard + grey metal roof correct; foundation band rendered brick-red accent, not stone. Footprint: score 37.2 at 2.8 m but 7.0x16.9 m ML rectangle is the wrong shape for main+ell.

## Regression / detail check
Regression/detail: window regularity good; silhouette wrong at the gable/chimney junction. Fix ridge to E-W over main block, stone-colored foundation, second-story ell openings.

## Independent re-judge RJ2 (stage-5; did not sculpt or fix)

Evidence basis: README evidence (AHGS nomination Section 7, NPS not digitized, no photos), sculpt.py inspection, footprint exactly 7.0x16.9 m rectangle in sculpt frame, candidate.gltf identical to rounds/stage-5.gltf, render via pipeline/render_gltf_png.py. Scores: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 3/4/3.5/4/2.5 = 3.4
Verdict: HELD
Largest discrepancy: The 7.0 m-wide ML rectangle still compresses main block plus ell into a narrow bar (ell only 4.7 m wide, east/west porches omitted, front porch projecting ~1.9 m beyond the footprint), so plan proportions remain wrong despite the corrected ridge.
footprintProblem: wrong-shape

Critique: Stage-5 fix verified: main ridge now E-W (axis u) with brick chimney at the east gable end under the apex, foundation band stone grey, second-story ell openings on both sides and north end, front porch five bays/six posts per level. Massing: two-story main + raised two-story ell with sheet-metal gables legible in render, but compressed and porch-incomplete. Openings: three-bay south front, centre doors both stories, two-bay sides, ell both stories -- strong. Features: two-story shed porch, both chimneys correctly placed; scroll brackets/chamfered posts and east/west porches absent. Materials: white weatherboard, grey metal roof, stone foundation correct (foundation band on main block only). Footprint: score 37.2 at 2.8 m, identity plausible, rectangle shape wrong for main+ell.
Regression check: No regression vs stage-3 -- ridge rotation, stone recolour and added ell openings/porch bay are documented improvements, windows remain regular 6/6 rhythm; chimney now correctly at gable apex (silhouette detail fixed), no complexity without evidence.
