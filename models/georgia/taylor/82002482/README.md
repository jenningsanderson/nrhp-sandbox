---
nrhp_ref: '82002482'
name: Ricks, Ferdinand A., House
state: georgia
county: taylor
city: Reynolds
address: S. Collins and E. Calhoun Sts.
gers_id: ed6a70ff-9660-4c45-ba29-e1fcc0215d82
overture_version: 4
status: finished
held_reason: null
lon: -84.09293347
lat: 32.55768703
eave_height_m: 7.1
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002482.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002482.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002482
sculpt: sculpt.py
anchor:
  lon: -84.09293347
  lat: 32.55768703
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000005a626534f20555c06195c10765474040c6a28e33f20555c049af175465474040ca87a06af40555c0eaa6de64654740400c60257af40555c022d2808b5f474040ef91cd55f30555c0bd9646825f4740409b937252f30555c0347ff1b16047404025abc722f20555c0cf43b7a8604740405a4b5c22f20555c05727c2e160474040e479ba04f10555c087ab5ed9604740408b5f67f9f00555c0fc5987fe644740405a626534f20555c06195c10765474040
  bbox:
  - -84.0930467
  - 32.5576022
  - -84.0928329
  - 32.5577818
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002482 — Ricks, Ferdinand A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no file).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge: 4/4/4/4/4 = 4.00 PASS.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1905, remodeled c.1925, two-story Georgian Revival, buff brick stretcher bond, low-pitched hipped green-tile roof, projecting modillion cornice, one-story sunrooms flanking (north screened, south enclosed), rear central stair tower with one-story service/bedroom wing, four exterior end chimneys plus fifth in back wing, three-bay west front, central doorway with leaded sidelights and elliptical fanlight under one-story semicircular portico with balcony above, 1/1 sash, stone lintels first floor/flat arches second, triple windows flanking entry (Photos 1-4 viewed).

## Match decision

Chosen GERS `ed6a70ff-9660-4c45-ba29-e1fcc0215d82` v4, score 90.0, dist 0.0 m,
area 324.8 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, margin 58.3 over 16.3m2 neighbour; stepped 20.0x19.9m outline fits west-front main block + south sunroom + rear east wing. Identity high.
Anchor = footprint ring vertex-mean (-84.09293347, 32.55768703), never the NRHP point
(-84.09293926799995, 32.55772015300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower details as documented; lettering not modelled.

4. Judge gate (stage-4, no geometry change): 4/4/4/4/4 = 4.00 PASS. Largest discrepancy: north screened sunroom absorbed into main block; semicircular balcony rail a solid disc.
5. Fix (stage-5, = candidate): projecting screened north sunroom added mirroring south (low wall, screen panels, columns, hip roof; extends north of stepped footprint, flagged); solid balcony disc replaced by balusters + segmented top rail. Regression check vs stage-3: no complexity added beyond the judge's largest discrepancy/evidence; window regularity/silhouette preserved.

Heights eave 7.1 m / total 8.7 m from nomination form and photo
proportion (see sculpt.py SPEC note). Palette WALL [0.78, 0.68, 0.52, 1], ROOF [0.25, 0.42, 0.36, 1],
texture brick. Gaps/inference: North screened sunroom now projected in stage-5 (extends north of footprint, flagged); rear-wing interior division inferred from outline. Heights from photo proportion (Overture ML height 5.85m is below two-story eave in photos).
Unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — georgia/taylor/82002482

Independent judge (Georgia j-ga13/14, separate from sculptor, LOCAL ONLY).
Method: read nomination Section 7/description and photos from cache-ga14 (text-only where Photos PDF is a not-digitized placeholder, noted below), viewed candidate render vs evidence, checked README match decision. Wall texture renders beige/pale in the PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: north screened sunroom is absorbed into the main block instead of projecting as a flanking one-story sunroom (Photos 3-4), and the semicircular portico balcony rail is a solid disc edge
footprintProblem: none

Section 7 + Photos 1-4 viewed. Two-story Georgian Revival buff-brick block, low-pitched hipped green-tile roof, modillion cornice with brackets, three-bay west front with triple first-floor windows, shuttered upper windows, central door with fanlight under semicircular portico with balcony, south enclosed sunroom, rear stair tower and one-story service wing, and five chimneys (four exterior end plus back wing) all match. Buff brick/green tile palette correct. Footprint score 90, point-in-footprint, stepped outline fits main block, south sunroom and rear wing.
Regression/detail check: triple windows regular and symmetric, chimneys correctly placed at ends, portico columns evenly spaced on the semicircle, no signage invented.

## Re-judge (rj-ga13/14, separate agent, LOCAL ONLY)
Method: re-read cache-ga14 Section 7 and Photos 1-4, rendered candidate.gltf (= stage-5, hash differs from stage-3) and compared vs evidence/README match. No sculpt.py edits.
Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: north screened sunroom panels read as solid walls rather than screening, balcony balusters are sparse, and rear-wing interior division is inferred from the outline
footprintProblem: none

Stage-5 fix verified: projecting screened north sunroom now flanks the main block mirroring the south enclosed sunroom (extends north of the stepped footprint, flagged), and the semicircular portico balcony solid disc is replaced by balusters plus segmented top rail in code. Two-story buff-brick Georgian Revival block, low hipped green-tile roof, modillion cornice, three-bay west front, triple first-floor windows, shuttered upper windows, fanlight door, rear stair tower/service wing and five chimneys match Photos 1-4. Footprint score 90, point-in-footprint, stepped outline fits main block/south sunroom/rear wing.
Regression/detail check: triple windows regular/symmetric, chimneys at ends, portico columns evenly spaced on the semicircle, no signage invented; no regression vs stage-3.
