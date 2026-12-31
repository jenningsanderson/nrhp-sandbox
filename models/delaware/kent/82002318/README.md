---
nrhp_ref: '82002318'
name: Jonathan Woodley House
state: delaware
county: kent
city: Little Creek
address: Main St.
gers_id: d7b07bf0-83d3-452a-a70c-9c1c354843a2
overture_version: 4
status: finished
lon: -75.44639708
lat: 39.1628738
eave_height_m: 5.8
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002318
anchor:
  lon: -75.44639708
  lat: 39.1628738
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003831242793dc52c0f67ccd72d9944340857247a492dc52c098384dfad6944340104bb9b18fdc52c0a33cf372d89443408d69013590dc52c0018173ebda9443403831242793dc52c0f67ccd72d9944340
  bbox:
  - -75.4464815
  - 39.1628106
  - -75.4462704
  - 39.1629309
publishable: true
held_reason: null
footprint_problem: unsure-match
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
  sculptor_agent: e7e658e8-bd0f-4c4a-8cd9-0114e031b611
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002318 — Jonathan Woodley House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text: "principal block... frame, two stories... weatherboard painted white, gable roof... standing seam tin... three-bay facade... entranceway is to the right... full facade hip-roofed porch supported by four equally spaced, turned wooden posts with decorative sawnwork brackets... rear wing... one-story-and-attic gable roofed frame unit set perpendicularly... two gable roofed dormers [per slope]... brick interior end chimney." Photos: facade+porch+south gable, rear wing with dormer, privy excluded.
No Mapillary used; NPS text/photos sufficient (cache-K6).

## Match decision

Top candidate chosen: score 34.4, dist 5.6 m, area 143.2 m2, height 3.61 m. Identity moderately confident: clean 16.3x8.7 m rectangle at 18 degrees exactly accommodates main block+porch+perpendicular rear wing east of Main St; second candidate d9a8dfa7 (27.4, 12.6 m, similar rectangle south) rejected as neighbouring house. No name/address evidence in Overture, hence held.
NRHP point [-75.44621717099994, 39.16282644300003] (never the anchor). Anchor = footprint ring
vertex-mean (-75.4463971, 39.1628738), unverified.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/dormers per Section 7 and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   cornices/porch/chimneys as documented.

Form: White 2-story 3-bay block, tin gable, hip porch on 4 posts, shutters, 1.5-story rear wing with dormers + brick chimney.
Heights: eave 5.8 m, total 8.8 m. Main eave 5.8/ridge 8.8 m, wing ridge 5.7 m from Photos; Overture height 3.61 m is not total, unused.
Unseen elevations follow the documented bay rhythm.

## Uncertainties

Match rests on position/plan fit only; north openings inferred; sheds/privy excluded; anchor unverified.

## Stage 5 fix (KF9, after HELD judge KJ9)
Footprint alignment re-verified in uv frame: outline u[-6.53,9.78] v[-5.30,3.53];
main block/wing already inside E/S outlines, porch deck/roof pulled inside west
outline (u>=-6.55). Main roof ridge 8.8->7.9 m (~39 deg pitch per facade photo),
wing ridge 5.7->5.4 m. South attic now paired narrow lights; upper louvered
shutters added (all 3 bays); rear wing asbestos shingling differentiated in trim
slot vs white weatherboard main block. Render checked: shallower pitch, paired
attic, dormers/chimney/porch intact, bays regular.

## Judge reviews

Final scores: 3.0/3.5/3.5/4.0/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Model is displaced ~1.5 m east / 0.8 m south from its own footprint — rear wing overshoots the east outline by ~1.4 m and main block overshoots the south outline, while the porch sits inside the footprint.
footprintProblem: unsure-match
Judge KJ9, separate critical judge (did not sculpt). Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Identity: only moderately confident — no name/address in Overture, top candidate score 34.4 at 5.6 m, a similar neighbouring rectangle to the south was rejected on plan fit alone; the 16.3x8.7 m rectangle does accommodate main block + porch + perpendicular rear wing, but identity is not proven. Massing: 2-story 3-bay block + full-facade hip porch + 1.5-story perpendicular wing correct in arrangement, but main roof pitch is far too steep (rise 3.0 m over 2.6 m half-depth, ridge 8.8 m) vs the shallower tin gable in the facade photo, and wing roof likewise steep. Openings: 3-bay facade with entrance right, south gable window + attic, wing windows and two dormers per slope per text; attic modelled as one wide window vs the paired narrow lights in the photo, north openings inferred. Features: four porch posts, brackets, box cornice, brick wing-end chimney, lower shutters present; upper louvered shutters missing, dormer cresting absent. Materials: white weatherboard and grey standing-seam tin correct; wing asbestos shingling not differentiated. Footprint fit fails the bar due to the displacement above — recentring the volumes on the outline is the first fix. Regularity: bays regular, no irregular-window regression.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/4.0/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Identity still rests on plan/position fit alone (score 34.4, similar neighbouring rectangle rejected), so match is not proven.
footprintProblem: unsure-match
Justification: Candidate == rounds/stage-5.gltf (md5 verified), rendered and compared with cache-K6 text/photos. Stage-5 fix addressed the prior largest discrepancy: volumes now sit inside the footprint uv bounds (porch pulled inside west outline, main/wing inside east/south), main ridge lowered 8.8->7.9m to photo pitch, wing ridge lowered — massing/roof 3.5, footprint fit 3.0 (alignment fixed; unsure-match identity caps it). Openings 3.5: regular 3-bay facade, entrance right, paired narrow south attic lights now modelled, two dormers per wing slope. Features 3.5: four porch posts/brackets, box cornice, brick wing chimney, upper louvered shutters added; dormer cresting still absent. Materials 4.0: white weatherboard, grey tin, wing asbestos shingling now differentiated. Regression: bays regular, no added complexity without evidence, silhouette chimneys/dormers correct. Identity: moderately confident only — no name/address in Overture.
