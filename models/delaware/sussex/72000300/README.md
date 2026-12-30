---
nrhp_ref: '72000300'
name: Abbott's Mill
state: delaware
county: sussex
city: Milford
address: SW of Milford
gers_id: 718ba1b1-35ae-4aca-9a8f-ade922827f51
overture_version: 4
status: held
lon: -75.47621385
lat: 38.8860739
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000300.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000300.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000300
anchor:
  lon: -75.47621385
  lat: 38.8860739
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000e61a17b7bde52c04d744ccc6971434086b1e0d979de52c0caafd5d4687143406f72ae1779de52c087e2e9f06b714340f7216fb97ade52c00aa760e86c7143400e61a17b7bde52c04d744ccc69714340
  bbox:
  - -75.4762868
  - 38.8860117
  - -75.4761409
  - 38.8861361
publishable: false
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity provisional: ML segmentation splits mill complex;
  boundary-increase 79003788 shares candidates'
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity provisional: ML segmentation splits mill
    complex; boundary-increase 79003788 shares candidates'
  sculptor_agent: bd9b7b32-1de3-4488-a350-306b6976d918
  judge_agent: 3b092d74-7a16-433c-a136-56942da6cb17
  fix_agent: f100c7d2-0b0b-406f-bdd9-ca8f88a0987b
  rejudge_agent: a712c76b-ce2c-4beb-b17a-42d31ba9ec90
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000300 — Abbott's Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence
Section 7: "rambling frame structure", main building 2-1/2 stories "with wings on three sides", concrete-faced foundations, metal roof/walls. Exterior Photo p.3 (view from west): two-bay gable end with basement/attic windows, shed wing along road side, two-storey far wing, large rear dormer, chute/wheel at base. Interior machinery not modelled.
## Match decision
REASSIGNED, provisional. Top 30354f87 (36.3, 3.7 m, 37.0 m2, h1.50) too small/low for the main mill, likely shed wing. Chosen 718ba1b1 (28.8, 11.2 m, 103.6 m2, 11.2x9.2 m) as main block. Western 0e8d1bf0 (160.5 m2, 39.9 m) rejected as likely miller's house west of the mill. ML segmentation splits the rambling complex; wings are compressed inside the chosen rectangle - footprint problem flagged.
## Stages
1 massing: main gabled block + shed wing + rear wing stub. 2 openings: gable/long-side windows, dormer, door. 3 materials: pressed-metal gray walls/roof, seams, chute, wheel disc, monitor.
Uncertainties: identity/orientation provisional; wing extents beyond footprint not modelled at full size. No Mapillary used.
Heights: eave 7.0 m, total 10.2 m. Eave 7.0/ridge 10.2 m from 2.5-storey+basement photo proportion; Overture height 3.79 m is ML roof estimate, not total, not used.
Chosen footprint: 103.6 m2, score 28.8, dist 11.2 m, sources ['Microsoft ML Buildings'], name None, class None.

## Stage 5 (fix round)
Judge largest discrepancy addressed in geometry: wings modelled at full photo size beyond the too-small ML rectangle — shed wing deepened 1.2 m to 3.2 m, far two-storey wing extended from a 1.4 m sliver to 4.0 m deep with its own gable/windows/foundation. Identity/rematch still provisional (index/GERS unchanged). Also: shed-wing fenestration changed from invented regular four-window rhythm to photo's large + narrow + small far-end windows with end door; mill wheel enlarged to a 2.3 m disc with hub at the gable base; chute widened and shortened to photo height; ridge monitor removed and rear dormer consolidated into one large cross dormer with top below the main ridge; wall texture stucco -> plain sheet metal. Render viewed vs Photos p.3; candidate == rounds/stage-5.gltf verified by cmp.

## Judge reviews

# Judge review — 72000300 Abbott's Mill

Independent judge (did not sculpt). Evidence: nomination Text Section 7, Photos exterior
p.3 (view from west, Dec 1964), README/sculpt.py, own render of candidate.gltf
(judge-scratch-A3/render-72000300.png; render script ignores wall texture, so colour
judged from sculpt.py WALL/TEXTURE).

Final scores: 2.5/3/2.5/3.5/2 = 2.7
Verdict: HELD
Largest discrepancy: Wings are compressed inside the chosen rectangle — shed wing is only 1.2 m deep and the far two-storey wing a 1.4 m sliver, vs substantial wings on three sides in the photo; rematch/expand footprint or model wings at full size beyond it.
footprintProblem: too-small

- Massing/roof 2.5: main 2.5-storey gabled block (eave 7.0/ridge 10.2 m) is plausible, but the rambling complex of Section 7 is not: photo wings are full-depth volumes, model wings are stubs squeezed into an 11.2x9.2 m rectangle.
- Openings/bays 3: two-bay gable end with basement and attic pairs and three upper long-side windows match the photo; shed-wing fenestration is an invented regular four-window rhythm vs the photo's large window, narrow window and small far-end windows.
- Features 2.5: chute and dormer present but chute runs too tall/thin, the large spoked mill wheel at the gable base is reduced to a 0.7 m disc, and dormer plus ridge monitor muddle the single large rear-roof structure in the photo.
- Materials/color 3.5: pressed-metal grey walls with lighter metal roof and seam bands fit Section 7 (metal roof/walls, concrete-faced foundations); stucco texture is wrong for sheet metal.
- Footprint fit 2: chosen ML footprint cannot contain the documented complex; model both insets the main block and truncates wings to fit it.
- Identity: provisional/unsure — reassigned from a too-small top candidate, western footprint rejected as miller's house; ML segmentation splits the complex, so the chosen rectangle as "main block" is plausible but uncorroborated by name/class.

## Re-Judge (independent, stage-5; did not sculpt or fix)

Evidence: initial JUDGE.md, README stage-5 note, sculpt.py, nomination Text Section 7 + Photos exterior p.3 view from west (cache-A3), fresh render of candidate.gltf (candidate == rounds/stage-5.gltf verified by cmp; renderer ignores wall texture, colour judged from sculpt.py WALL/TEXTURE).

Re-Judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Chosen 103.6 m2 ML rectangle is too small for the documented rambling complex and identity remains provisional, so the full-size wings now extend beyond the footprint with placement uncorroborated.
footprintProblem: too-small

Stage-5 FIXED the initial largest discrepancy in geometry: shed wing deepened 1.2 m to 3.2 m and far two-storey wing extended from a 1.4 m sliver to 4.0 m deep with its own gable/windows/foundation, so wings are now substantial volumes as in the photo. It cannot fix the underlying too-small/provisional match (GERS/index unchanged), so footprint fit is 2.5 and the model is HELD (pass requires footprint >=3, none <3).
- Massing/roof 3.5: 2.5-storey main gabled block plus full-depth shed and far wings now read as the rambling complex of Section 7/photo; far-wing form beyond the photo view is inferred.
- Openings/bays 3.5: two-bay gable end with basement/attic pairs and three upper long-side windows match the photo; shed-wing fenestration now follows the photo (large + narrow + small far-end windows, end door) instead of an invented regular rhythm; opposite gable/rear fenestration is regularised invention.
- Features 3.5: mill wheel enlarged to a 2.3 m disc with hub at the gable base, chute widened/shortened to photo height, ridge monitor removed and rear dormer consolidated into one large cross dormer below the ridge; dormer still sits lower/smaller than the prominent near-ridge structure in the photo, wheel spokes simplified.
- Materials/color 3.5: pressed-metal grey walls, lighter metal roof, seam bands and concrete-faced foundation fit Section 7; wall texture now plain sheet metal (stucco removed).
- Footprint fit 2.5: model deliberately and correctly exceeds the too-small ML rectangle, but on the map it will not align with its GERS footprint and the reassigned identity is uncorroborated by name/class. No stage-5 regression or unevidenced complexity beyond the inferred far/rear elevations.
