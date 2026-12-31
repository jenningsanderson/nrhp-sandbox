---
nrhp_ref: '83001395'
name: Green Mansion
state: delaware
county: new_castle
city: Newark
address: 94-96 E. Main St.
gers_id: ddca5fa7-cea6-4d8d-a0cc-1df641bc42c6
overture_version: 2
status: held
lon: -75.74950164285714
lat: 39.68346399285714
eave_height_m: 10.8
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001395.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001395.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001395
anchor:
  lon: -75.74950164285714
  lat: 39.68346399285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000001d0afa66f6ef52c0df0a17a87bd743404ceabaa6f6ef52c02b12b81a7ed74340da2b3de4f7ef52c0ae388bcd7dd7434033cd2a22f9ef52c0c61e35817dd743406323b5f5f8ef52c0de3829cc7bd74340b04a3327f9ef52c0bbbe6ac07bd743401b745314f9ef52c0a99b30067bd74340e66091baf8ef52c098022db87ad743403f08b76bf8ef52c09d352ed27ad743404be48233f8ef52c0624b8fa67ad7434064b6bf0ef7ef52c0d3eccbe37ad74340c9acdee1f6ef52c0df52ce177bd743407c6e579ef6ef52c0df52ce177bd74340825c3d82f6ef52c097169a907bd743401d0afa66f6ef52c0df0a17a87bd74340
  bbox:
  - -75.7495821
  - 39.6834305
  - -75.7494142
  - 39.6835359
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001395 — Green Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text D: 'oblong, three-story, brick building with a flat roofline'; 'green serpentine facade'; 'two-story bay window at each end, joined in the center by an ornate two-tiered porch featuring paneled columns, jigsawn railing'; 'pair of doors with round-arched molded panels'; windows 1/1, floor-to-ceiling first floor, progressively shorter above; 'molded box cornice with scroll brackets outlines the roofline of the facade only'; side elevations 7-course common bond with 2-story rear bay; 'three-story brick addition obscures the rear'. Photo SW elevation confirms. Later history (web): rear demolished 2019-22, front ~34 ft retained and incorporated into Hyatt Place hotel behind — footprint is that retained front; hotel not modelled.

## Match decision

REASSIGNED: top candidates (unnamed, score 38.1/37.0, dist 1.9/3.0 m from NRHP point) rejected — NRHP point is ~71 m west of the building. Chosen 5th candidate exact name 'Green Mansion' gers ddca5fa7, score 25.0, dist 70.7 m from (wrong) NRHP point, area 135.1 m2, at 94-96 E. Main St (coords 39.68361,-75.74944 corroborate). Footprint ANG-9 u-7.6..7.4 v-4.2..8.9 = retained front portion only; depth truncated by hotel incorporation.
Identity confidence: confident identity (exact name + address); footprint is partial (retained front). Chosen GERS ddca5fa7-cea6-4d8d-a0cc-1df641bc42c6 v2,
score 25.0, dist 70.7 m, area 135.1 m2,
Overture height 3.4973130226135254, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Green Mansion",
evidence ["name-sim 1.00 'Green Mansion'"]. NRHP point [-75.75039711299996, 39.683433914000034] (never the anchor).
Anchor = footprint ring vertex-mean (-75.74950164285714, 39.68346399285714), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   cornices/buttresses/chimneys/dormers as documented; lettering not modelled.

Heights: eave 10.8 m, total 11.4 m. Eave 10.8/cornice 11.4 m (3-story, Photo p.1); flat roofline per text.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix (HELD, judge NJ24)
Modelled the documented full building beyond the retained-front footprint,
anchored on the same footprint origin and flagged inferred (no numeric
depth is documented): main oblong block extended from v6.6 to v12.8
(15.1 m deep vs 13.7 m facade width), two-story side bays toward the rear
on both sides (west serpentine-faced per text), regular side-bay rhythm
with documented side doors, and a three-story rear addition v12.8..17.6
(eave 9.9 m, flat roof, regular 3-bay rear windows shortening upward)
obscuring the rear elevation. Also added the documented one-story east
wing with serpentine facing, and restricted the molded box cornice to the
facade only (no longer wrapped). Brick side elevations still share the
serpentine wall material (single wall palette in sculpt_lib) — flagged,
unchanged. Candidate re-run no-args, copied to `rounds/stage-5.gltf`
(cmp identical), rendered and viewed from both azimuths: full oblong depth,
side-rear bay and lower rear addition read clearly behind the facade.
JUDGE.md/index untouched; HELD pending re-judge.

## Judge reviews

# Judge review — 83001395 Green Mansion (NJ24, separate critical judge, did not sculpt)

Final scores: 3.5/3.5/3.5/3.0/2.5 = 3.2
Verdict: HELD
Largest discrepancy: The footprint is only the retained front portion after rear demolition/hotel incorporation, so the model presents a truncated ~10.7 m-deep block as the complete oblong building, with the documented side/rear two-story bays and three-story rear addition absent.
footprintProblem: too-small

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident — exact Overture name "Green Mansion" at 94-96 E. Main St.; the NRHP point ~71 m west was correctly rejected as erroneous.

Justification: Cached nomination text and Photo 58 (SW elevation) in cache-NC23 checked; candidate rendered to judge-scratch-NJ24/render-83001395.png and viewed. Massing 3.5: three-story flat-roofed block, two-story end bays and central two-tier porch match the facade composition, but depth is truncated. Openings 3.5: paired center doors, end-bay windows and progressively shorter upper windows are regular; side elevations get an invented regular three bays and no rear bay. Features 3.5: porch columns, upper railing, bracketed cornice and steps present; the cornice band wraps all sides although the text limits the molded box cornice to the facade, and jigsawn/paneled porch ornament is crude. Materials 3.0: green serpentine ashlar palette is right for the facade (renderer shows wall texture as beige; palette judged from sculpt.py), but the same green stone is applied to the brick side elevations. Footprint 2.5: 135.1 m2 retained-front outline does not represent the historic building's full plan, so footprint fit is below the pass bar despite correct identity and placement.

## Re-judge NR19 (separate judge, did not sculpt/fix; stage-5)

Re-judge scores: 3.5/3.5/3.5/3.0/3.0 = 3.3
Verdict: HELD
Largest discrepancy: The green serpentine wall palette is applied to every elevation, although only the facade (plus west rear-bay and east-wing facing) is serpentine and the side elevations and three-story rear addition are documented brick.
footprintProblem: too-small

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Identity confidence: confident — exact Overture name "Green Mansion" at 94-96 E. Main St.; the NRHP point about 71 m west was correctly rejected as erroneous, and the footprint is the retained front portion only. Candidate (= rounds/stage-5.gltf, cmp-identical) rendered to judge-scratch-NR19/render-83001395.png and compared with cache-NC23 nomination text/Photo 58 and the stage-3 render. Regression check: stage 5 is a real improvement with regular openings retained — the truncated block now reads as the documented oblong three-story building with full inferred depth, two-story side bays toward the rear, side doors, a lower three-story rear addition obscuring the rear, the one-story east wing, and the molded box cornice restricted to the facade only; end bays, central two-tier porch, paired doors and progressively shorter upper windows remain. It is held because the materials error is unchanged and now covers more modelled surface: palette judged from sculpt.py (renderer shows textured walls as beige) is green serpentine WALL [0.42, 0.52, 0.38] with "ashlar" texture, dark ROOF [0.28, 0.28, 0.30] and dark ACCENT [0.15, 0.18, 0.20], so the brick sides/rear addition need a brick palette rather than serpentine; shutters documented/photographed are also absent and porch jigsaw/paneled ornament remains crude. Footprint fit rises to 3.0 because the historic full plan is now modelled from the retained-front anchor, but the extension beyond the too-small footprint is inferred with no documented numeric depth, so it cannot score higher. Below the pass bar (mean 3.3 < 3.5) despite no category below 3.
