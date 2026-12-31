---
nrhp_ref: '80000082'
name: Greenvale Farm
state: rhode-island
county: Newport
city: Portsmouth
address: 582 Wapping Rd.
gers_id: a3c51429-1ee5-450e-ad3c-b2a142522f9b
overture_version: 2
status: finished
lon: -71.2369096
lat: 41.5336491
eave_height_m: 5.5
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000082
sculpt: sculpt.py
anchor:
  lon: -71.2369096
  lat: 41.5336491
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000eb8b29fd29cf51c05f775f3a52c444407369fcc22bcf51c0c42863d751c44440311e4a592bcf51c01ac39ca04dc444404e5fcfd72ccf51c0f6ecb94c4dc44440482ccebd2ccf51c0d3307c444cc44440e4f6cb272bcf51c07484679d4cc4444025a13e132bcf51c0b02c87cc4bc444403e004e9429cf51c0d3026a204cc444408b10c3b329cf51c0a92160634dc44440ebbcd75a29cf51c00858ab764dc44440df6dde3829cf51c05685611b4cc444400f82e90f28cf51c0afe4cf5c4cc444400f99f22128cf51c002c985144dc444404bcb48bd27cf51c0f07101c34dc44440570339cd27cf51c0baa0be654ec44440aa8bca3c28cf51c0e47b90af4ec444409260055328cf51c0318969954fc444404b9d369927cf51c01975adbd4fc444405df11eb127cf51c0f43c6eae50c44440bc0dc57828cf51c0b952cf8250c444404a0dc8b928cf51c0c4c6061c53c4444097a4d70b2acf51c09aeb34d252c44440eb8b29fd29cf51c05f775f3a52c44440
  bbox:
  - -71.237112
  - 41.5335632
  - -71.2367919
  - 41.5337863
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: bb6ce746-164c-435f-ad13-09af9a90c3cd
  judge_agent: 537bd097-ff0d-4c95-9a9f-4c2443c757eb
  fix_agent: 41ed7b37-eb52-42b1-bfab-9f89f16f4b88
  rejudge_agent: 243104d3-fb2e-44f7-92a0-212595d4d2d5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000082 — Greenvale Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate),
`stage-5.gltf` (judge fix round), `stage-7.gltf`
(re-judge fix round), `stage-9.gltf` (re-judge fix round; candidate =
stage-9, no stage-6/8 models -- re-judge gates).
Stage-9 = candidate, verified standalone rerun exit 0, sha256[:16] 37cabdc40ff791e3.
Facade render `render-facade.png` (z-buffer, Greenvale SE) compared
with nomination photos; `render.png` is the same stage-9 facade render.
**Stage-9 fix round applied; awaiting independent re-judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Greenvale main house 1864-65 John Hubbard Sturgis Stick style: nominally Gothic wood frame, very large 1.5-story cottage, asymmetrical elevations, fragmented projections, clapboard first floor, board-and-batten and mock half-timbering above, complex intersecting gables, large dormers/cross gables, tall pilastered chimney stacks, red/gray slate diaper roof brought down very low, jerkinheads, panelled vergeboards, king-post bracing, somber light/dark grey scheme; two rectangles body+ell at right angle; entrance front faces north; encircling porches removed 1918 (not modelled). Photo p5 shows steep jerkinhead/cross gables, tall chimneys, grey siding, slate roof. Stable/caretaker farmhouse not modelled.

## Match decision

Stored top a3c51429 v2 score30.0 polygon-overlap only dist146.8m from parcel point area380.5m2; pool check: 01dea628 rectangle west is vineyard-scale building at published vineyard location, rejected; a3c51429 irregular large footprint southeast toward bluff is main house, ~66m from published 41.5342,-71.2372. Provisional, one-of-several estate buildings.
Chosen GERS a3c51429-1ee5-450e-ad3c-b2a142522f9b (Overture version 2).
Anchor = footprint ring vertex-mean (-71.23690964, 41.53364910), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor palette in `sculpt.py`,
   panelized walls (1.1 m), openings proud; Eave 5.5m/ridge 10.6m (stage-9 taller wall storey, reduced roof rise; was 4.6/10.8) from outsized 1.5-story Stick house, roof brought down low, text+photo; Overture h7.22 mid-slope.
5. Stage-5 judge fixes: varied Stick cross gables (width/ridge/projection/window rhythm all differ; no identical regularised units) with jerkinhead ends, panelled vergeboards, king-post and diagonal half-timber, board-and-batten uprights, red/light slate diaper diamonds laid in the roof slopes, semi-octagonal parlor-east and dining-south bays, fenestrated formerly blank walls (south/north ell, main north/south, west end), varied dormers, pilastered brick chimneys, windows dark slate glazing (not brown; red accent reserved for slate/chimneys/doors), proud sash with glazing bars, valid clapboard texture. Identity/footprint/anchor unchanged (one-of-several retained); removed porches still omitted.
9. Stage-9 re-judge fixes (candidate): wall height/roof proportion -- eave raised 4.6->5.5 m and ridge lowered 10.8->10.6 m (ell 9.8->9.5 m, cross-gable eaves/dormers/girts/battens lifted with it) so walls no longer read squat under an oversized roof mass; WEST gable fenestrated -- off-centre projecting gabled bay with sash + attic light, varied north-half sash, paired upper sash, attic light, battens and diagonal half-timber (was near-blank broad gable); south ell ASYMMETRICAL Stick -- off-centre projecting cross gable, sash widths/heights/sills varied with a close pair east, irregular batten spacing, diagonal braces, dormer shifted (was regularised row); slate diaper IRREGULAR and subtle -- jittered position/size, ~1 in 6 diamonds omitted, tones moved close to the roof field; half-timber/trim SOMBER GREY (0.69,0.71,0.66; was stark cream) for the documented grey-on-grey scheme. Identity/footprint/anchor/GERS unchanged (one-of-several retained); removed porches still omitted.
7. Stage-7 re-judge fixes: slate diaper at subtle slate scale/tone -- small (~0.4 m) dull slate-red/light-grey diamonds on a lighter grey slate roof (was overscaled red/white polka diamonds on near-black); dormer and all glazing dark slate via material split (was red accent); unexplained red wall stripe removed (trim girt); semi-octagonal bays legible with corner boards and head/sill bands; taller pilastered chimneys; sash/door to scale (single entrance door). Identity/footprint/anchor/GERS unchanged (one-of-several retained).
Gaps/inference: unseen elevations follow documented rhythm (labelled
inference where fenestrated without photo evidence); fine ornament is
proud bands/blocks/strips at signature scale. Held, publishable false,
awaiting independent re-judge.

## Judge reviews

# JUDGE — 80000082 Greenvale Farm (Newport N8, independent judge, stage-3 gate)

Final scores: M/O/F/Mat/FP = 3.5/3/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: Regularised identical cross gables and large blank walls replace asymmetrical fragmented Stick elevations; no jerkinheads/diaper slate
footprintProblem: one-of-several

Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Method: candidate = stage-3 (c663b80a…); README + Section 7/photos read; own z-buffer renders vs photos. Judge did not sculpt this.

Identity: provisional — polygon-overlap only, 146.8 m from parcel point, ~66 m from published coordinates, irregular 380.5 m2 toward bluff; vineyard-scale west rectangle rejected with reason. Plausible main house, but stable/caretaker/neighbour risk moderate; retain one-of-several, anchor unverified.
Massing/openings/features: low-eave intersecting-gable L massing, north entrance gable, three tall chimneys evoke photo, but east cross gables are three identical regular units, several elevations blank, windows render brown/accent, jerkinheads/vergeboards/king-post/board-and-batten/mock half-timber absent or token. Removed porches correctly omitted.
Materials/footprint: grey palette directionally right; red/grey slate diaper and light/dark scheme not shown; projections sit loosely on irregular ring (FP 3).
Stage-5 fix list: (1) asymmetrical gables/dormers per photos + jerkinheads; (2) openings on blank elevations, dark sash; (3) half-timber/board-and-batten + verge/king-post detail; (4) slate diaper banding; (5) tighten to ring.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3/3.5/3/3 = 3.20 (massing/openings/features/materials/footprint)
Verdict: HELD
Largest discrepancy: Slate diaper rendered as overscaled regular red/white polka diamonds on an over-dark roof, with red dormer glazing and an unexplained red wall stripe
footprintProblem: one-of-several

Method: candidate = stage-5 verified sha256 ee1f6e7539f455a5… (identical hashes); README stage-5 notes checked against own z-buffer facade renders (az 0/90/180/270, low + elevated) vs nomination photos/text and stage-3 for regression. Judge did not sculpt or fix this.
Massing/features: stage-5 improvements are real — cross gables now vary in width/height/rhythm with jerkinhead ends, panelled vergeboards, king-post/diagonal half-timber and board-and-batten uprights legible, formerly blank walls fenestrated, semi-octagonal bays present (small, partly hidden), removed porches correctly omitted; no regression vs stage-3. Walls still read squat under a very large dark roof mass and chimneys are short vs the tall pilastered stacks in the photos.
Openings/materials: proud sash with glazing bars and grey light/dark scheme directionally right, but dormer glazing renders red-brown (contradicting the README dark-slate claim — only red accent material exists), diamonds are far larger/more regular than a red/gray slate diaper, roof is near-black vs light slate in photos, and a continuous red stripe crosses several walls without textual basis.
Identity/footprint: no new evidence; provisional main-house selection within the estate complex retained, one-of-several retained, FP 3.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40 (massing/openings/features/materials/footprint)
Verdict: HELD
Largest discrepancy: Walls still read squat and uniform under an oversized roof mass, with a near-blank west gable elevation, vs the fragmented asymmetrical Stick elevations in the photos
footprintProblem: one-of-several

Method: candidate = stage-7 verified sha256 e17ae68150a981f0… (candidate and rounds/stage-7.gltf identical, matching README rerun claim; sculpt not rerun by judge); README stage-7 notes checked against own z-buffer facade renders (S/N/E/W low + iso SE/NW/NE/SW, cache-newport-8/rejudge-stage7) vs nomination photos/text and stage-5 for regression. Judge did not sculpt or fix this.
Massing/features: no regression — varied jerkinhead cross gables, panelled vergeboards, king-post/diagonal half-timber, board-and-batten uprights, fenestrated formerly blank walls, removed porches correctly omitted; stage-7 semi-octagonal bays now legible on south/east with corner boards and head/sill bands, chimneys taller and pilastered. West elevation remains a plain broad gable with sparse windows and the long south ell elevation is regularised, unlike the fragmented projections documented.
Openings/materials: stage-7 material fixes are real — slate diaper is now small dull slate-red/light-grey diamonds at subtle scale on a lighter grey slate roof (was overscaled red/white polka on near-black), dormer and all glazing are dark slate (was red), and the unexplained red wall stripe is gone (cream trim girt only); sash/door to scale, single entrance door. Diaper spacing is still mechanically regular and cream half-timber is starker than the somber grey-on-grey scheme in the text, so materials stop short of 4.
Identity/footprint: no new evidence; provisional main-house selection within the estate complex retained, one-of-several retained, FP 3.

## Independent re-judge — stage-9
Re-judge scores: 3.5/3.5/3.5/4/3 = 3.50 (massing/openings/features/materials/footprint)
Verdict: PASS
Largest discrepancy: Roof still reads in places as huge smooth grey slabs with barely legible jerkinheads, and the west gable remains a broad shallow largely plain wall (paired upper sash split by the girt) vs the fragmented picturesque Stick elevations in the photos
footprintProblem: one-of-several

Method: candidate = stage-9 verified sha256 37cabdc40ff791e3… (candidate and rounds/stage-9.gltf identical, matching README rerun claim; sculpt not rerun by judge); README stage-9 notes checked against own z-buffer facade renders (S/N/E/W low + iso SE/NW/NE/SW, cache-newport-8/rejudge-stage9) vs nomination photos/text and stage-7 for regression. Judge did not sculpt or fix this.
Massing/features: stage-9 proportion fix is real — eave raised/ridge lowered, walls no longer read squat under the roof on S/N elevations (roof brought down low remains documented); west gable is now fenestrated with an off-centre projecting gabled bay, paired upper sash, attic light, battens and diagonal half-timber; south ell is asymmetrical with off-centre cross gable, varied sash widths/heights/sills, close pair, irregular battens and shifted dormer. Varied jerkinhead cross gables, panelled vergeboards, king-post/diagonal half-timber, semi-octagonal bays and pilastered chimneys retained; removed porches correctly omitted; no regression vs stage-7.
Openings/materials: slate diaper is now irregular and subtle (jittered, omissions, tones close to the roof field) and half-timber/trim is somber grey rather than stark cream, matching the documented light/dark-grey scheme; glazing remains dark slate and sash/door to scale. West-gable fenestration is inference and its paired sash straddle the girt, so openings/massing stop at 3.5.
Identity/footprint: no new evidence; provisional main-house selection within the estate complex retained, one-of-several retained, FP 3. Pass bar met exactly (mean 3.50, no category < 3, footprint 3).
