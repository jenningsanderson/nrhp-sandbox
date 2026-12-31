---
nrhp_ref: '07000761'
name: Harris Mill
state: rhode-island
county: Kent
city: Coventry
address: 618 Main St.
gers_id: a0294b44-4e87-4d0a-a701-4345277fecb6
overture_version: 1
status: held
lon: -71.53590473333334
lat: 41.725320555555555
eave_height_m: 11.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000761.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000761.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000761
sculpt: sculpt.py
anchor:
  lon: -71.53590473333334
  lat: 41.725320555555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002e00000092c8e30e40e251c07dde9e31dddc4440f53cc96743e251c09f2f078bd4dc4440593be52c47e251c05c902dcbd7dc44408e7f55e446e251c06eb36785d8dc44402fb99bf147e251c079ffc46dd9dc44408877cab447e251c05b70500cdadc4440bd9b5dad49e251c019d7aebfdbdc444051fc732c4ae251c0c63ab077dadc444003fa33724ce251c071c0536ddcdc444067182df64de251c0af74e382d8dc4440eff89bf54ee251c09746825fd9dc44403e12e5c14ce251c0e16fc50fdfdc4440f09f13e74de251c0e1b1440ce0dc44408bee0f4a4ee251c02e07d561e0dc444072bd12ed4fe251c030a3b327dcdc44403c7606fc50e251c0d0aee710dddc4440f17739364ce251c029876066e9dc4440dd2b4e1050e251c0b15efbb8ecdc4440533cd3f052e251c085549b49e5dc4440e2e24d2352e251c0d86c9b98e4dc44400bbe1f6d52e251c0df8b2fdae3dc4440e88b18d151e251c0440f2153e3dc4440c339347653e251c0356e2013dfdc44408d203aa954e251c0ede9341ce0dc44405794128255e251c08e01d9ebdddc4440edfa607454e251c083b57b03dddc444021a92ad956e251c0dacbb6d3d6dc444052da763554e251c05e6e8b8dd4dc44409f15623f55e251c0ca445bdfd1dc4440d1c54bdc4fe251c0f6d5b03acddc444067d311c04de251c0f9dc64afd2dc444044d2b8814ce251c0dc25169dd1dc4440c76e55c84be251c0d576137cd3dc4440e074dc3a49e251c024905c48d1dc44400a95c9ba49e251c0a774b0fecfdc44400b1467fb46e251c0e42208a1cddc4440e23895b146e251c0de03745fcedc444006cdf80846e251c0498c54cecddc4440760cd98a47e251c0997dc3e9c9dc44407032607f48e251c0865451bccadc4440634dc00a4be251c0421c9029c4dc44404b6d4eca49e251c06726bd14c3dc44407b50ab4349e251c04278b471c4dc44400119952f43e251c09ed55d34bfdc44407754ebb339e251c0689a0bb7d7dc444092c8e30e40e251c07dde9e31dddc4440
  bbox:
  - -71.5365508
  - 41.7245851
  - -71.5347719
  - 41.7259742
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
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

# 07000761 — Harris Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- Harris Mill Main Mill (1850): 3.5-story, 172ft N-S x 48ft E-W, 21 bays, parged rubblestone, granite lintels/sills, diamond anchor washers, moderate gable roof with full-length clerestory monitor (asphalt shingles), 4.5-story west stair tower with shallow pyramidal roof (former belfry gone), east toilet tower.
- South elevation granite '1850' date block; 16/12 sash; fire escape south. Photos PDF is placeholder (no photos); text only.
- Complex of 10 connected contributing buildings - MAIN MILL (1850) ONLY modelled, north addition/spinning/weave/boiler etc. flagged unmodelled; chosen footprint merges whole complex.

## Match decision

Chosen a0294b44 score 138.0 dist 0.0 point-in-footprint, polygon-overlap 0.95, name 'Harris Mill Lofts' name-sim 0.79; no rival. Identity: convergent; footprint merged complex, main building only.
Chosen GERS a0294b44-4e87-4d0a-a701-4345277fecb6 (Overture version 1, score 138.0,
dist 0.0m, area 7968.0m2). Anchor = footprint ring vertex-mean
(-71.53590473333334, 41.725320555555555), never the NRHP point (-71.53590235247782, 41.72531922727793).

## Stages

- Stage 1: footprint-locked massing/roof/towers as specified in `sculpt.py`.
- Stage 2: identity openings/bays/doors from Section 7 + photos.
- Stage 3: materials/refinement bands, cornices, chimneys/caps; candidate.
- Heights: Eave 11.5m (3.5 stories)/monitor ridge 15.5m, stair tower 16.5m from text storeys; no Overture height.

- Stage 5 (judge HELD 3.1, largest first): connected complex masses modelled filling the merged footprint — North Addition (91×71ft, 3-storey) + freight elevator tower, Spinning Mill (175×75ft, 2-storey, segmental-arch bays), brick Weave Shed (322×122ft, 3-storey, arch-bay elevations), Boiler House No.4 (91×27ft, box monitor, 100ft/30.5m chimney; sculpt TOTAL now 30.5, front matter not edited), Boiler No.5/Engine House, Picker/Waste Houses, Pump Room. Long walls and bands segmented (stage-3 triangular band face eliminated) with explicit-offset window panels: all 21 Main Mill bays both faces, south gable windows + attic, toilet-tower tall narrow windows east/south, monitor sash evenly spaced with no clamped duplicates. South double-switchback fire escape, diamond anchor washers, trim lintel/sill frames, legible plain 1850 date block centred on south elevation. Regression vs stage-3: Main Mill dimensions, monitor, pyramidal stair-tower roof (belfry absent) and regular bay rhythm retained, no over-complication; masses are in the existing uv frame so complex corners approximate the merged outline. Render compared stage-3 vs stage-5; awaiting re-judge, no new score claimed. Candidate = `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 07000761 Harris Mill

Judge did not sculpt. Evidence: README/sculpt.py, nomination Text §7 in cache-kent-1 (Photos PDF is a placeholder — text only), candidate render `judge-render.png` (candidate = stage-3, hash-verified). Pass bar: mean ≥3.5, none <3, footprint ≥3. Scores are massing/openings/features/materials/footprint.

Final scores: 4/3/3/3.5/2 = 3.1
Verdict: HELD
Largest discrepancy: Only the 1850 Main Mill (≈52×15 m) is modelled inside a 7,968 m² merged complex footprint — roughly a tenth of the footprint — so on the map the model cannot fill or explain its GERS outline.
footprintProblem: merged

## Justification
- Massing 4: Main Mill is dimensionally exact (172×48 ft ≈ 52.4×14.6 m modelled 52×15 m), 3.5-storey gable with full-length clerestory monitor, 4.5-storey west stair tower with shallow pyramidal roof (belfry correctly absent) and east toilet tower all present; the other nine connected contributing buildings are omitted.
- Openings 3: 21 bays × 3 floors at regular 2.45 m rhythm matches §7 in code, but the render shows only part of one elevation — a huge triangular wall/band face swallows the southern bays, the south gable elevation reads blank, monitor windows clump at the ends (clamped parameter), and the toilet tower is blank where §7 gives tall narrow windows. Bay rhythm must survive rendering, not just code.
- Features 3: Monitor, pyramidal tower roof and a date-block box are present; no fire escape, diamond anchor washers, granite lintel/sill emphasis, cornice returns or monitor sash banding, and the 1850 date block is not legible/placed on the south elevation in the render.
- Materials 3.5: Parged-rubblestone tone and asphalt-shingle roof/monitor colours are plausible; stucco texture is generic and no brick/granite contrast is shown.
- Footprint 2: Identity is convergent (point-in-footprint, name match) but footprint fit is partial-by-design: main building only inside a merged whole-complex outline, anchor unverified. That alone fails the footprint ≥3 gate.

## Regression / detail pass
Stage-3 accent bands introduced the render-dominating triangular face across the facade — complexity added in stage 3 made the elevation read worse than the regular stage-2 bay grid; segment long walls/bands. Silhouette details (monitor, pyramid vs former belfry) are correct; no spire/statue-type error.

## Concrete fixes
1. Either model the connected complex masses filling the footprint or split/reassign the footprint to the Main Mill alone; do not pass a main-only model on a merged outline.
2. Segment long walls and bands so all 21 bays, south gable windows and toilet-tower windows render; fix monitor-window spacing (no clamped duplicates).
3. Add fire escape, anchor washers, granite lintels/sills and a legible south 1850 date block.

## Independent re-judge — stage-5 (judge did not sculpt; candidate = rounds/stage-5.gltf, hash-verified; render rejudge-render.png vs cache-kent-1 Text, text-only/no photos)

Re-judge scores: 4/3.5/3.5/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Brick Weave Shed reads detached in the foreground and complex corners only approximate the merged outline in the uv frame; some secondary masses are generic.
footprintProblem: merged

Justification: Massing 4 — Main Mill at documented dimensions with clerestory monitor and pyramidal stair-tower roof (belfry absent), plus North Addition, Spinning Mill, Weave Shed, boiler/engine/picker/waste/pump houses and 30.5m chimney filling the complex. Openings 3.5 — all 21 Main Mill bays both faces, south gable/attic and toilet-tower windows, segmental-arch complex rhythms; monitor sash evenly spaced. Features 3.5 — fire escape, diamond anchors, trim frames, legible 1850 date block. Materials 3.5 — parged rubblestone vs brick weave shed contrast correct in principle. Footprint 3.5 — merged outline substantially filled versus stage-3 main-only. Regression vs stage-3: triangular band face eliminated, bay regularity retained, no invented silhouette.
