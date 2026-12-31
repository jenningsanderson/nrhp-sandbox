---
nrhp_ref: '82002345'
name: Newark Opera House
state: delaware
county: new_castle
city: Newark
address: 95 E. Main St.
gers_id: a92360a7-ea4d-4f03-bd70-6e609d6f9d85
overture_version: 2
status: finished
lon: -75.749608775
lat: 39.683087825
eave_height_m: 10.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002345
anchor:
  lon: -75.749608775
  lat: 39.683087825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f1bdbf41fbef52c03ca2427573d74340f030ed9bfbef52c0ed37c9456bd74340b7f6990ef8ef52c0763579ca6ad74340d5850e70f7ef52c0d047742a74d74340f1bdbf41fbef52c03ca2427573d74340
  bbox:
  - -75.749732
  - 39.6829465
  - -75.7494774
  - 39.6832326
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002345 — Newark Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text Sec.7: 'four story rectangular building with six bays at the north front facade', brick American common bond first three stories, fourth in mansard roof 'covered with patterned slate shingles', 'northeast corner ... rises to three stories only and has a flat roof', boxed cornice/corbelled brick, segmental-arched 2/2 windows 2nd/3rd stories north+east, first-floor entrances with sidelights/fanlights + storefronts. Photo p.1 viewed: corner view, mansard dormers, storefronts, chimney.

## Match decision

REASSIGNED from top a839f2e3 (score 38.1, 1.9 m, 224.5 m2, unnamed slice north of Main St) to named candidate a92360a7 'Newark Opera House' (score 25.0, 68.9 m from NRHP point, 576 m2, 20x31 m): exact Overture name, south side of E. Main at Academy St, six-bay/61-ft frontage and deep rectangular plan fit nomination; NRHP point sits ~70 m west in the north-side storefront row and is not trusted. Identity confident on name+size+corner siting.
Chosen GERS a92360a7-ea4d-4f03-bd70-6e609d6f9d85 v2, score 25.0, dist 68.9 m,
area 576.0 m2, Overture name 'Newark Opera House', height 6.658717155456543.
NRHP point [-75.75039808999998, 39.68352401000004] (never the anchor). Anchor = footprint ring
vertex-mean (-75.749608775, 39.683087825), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices,
   buttresses/dormers/chimneys as documented; lettering not modelled.

Heights: eave 10.6 m, total 14.6 m, from nomination story
count and photo proportions. Unseen elevations follow documented bay rhythm;
inferred elements are labelled in sculpt.py.

## Stage-5 fix (NF18)
Steep two-tier mansard (near-vertical skirt to 13.4 m, shallow upper slope to flat top 14.6 m) over an L plan; flat roof confined to the NE corner (u 5.5..9.5, v 8..14.5) instead of a full-depth east strip. Dormers moved to the photographed north (5) and east (4, stopping at the flat corner) slopes; west-slope dormers removed. Render-checked from NE against photo p.1; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82002345 (NJ19, separate critical judge)

Final scores: 3.0/3.5/3.0/4.0/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Mansard is a shallow hip with a flat-roofed east strip the full depth, and dormers sit on the north/west slopes instead of the photographed north/east slopes.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Judged against nomination text/photos in cache-NC19 and a fresh render of candidate.gltf; wall colour assessed from the embedded texture/palette (wall material carries baseColorTexture, no baseColorFactor).

Identity: confident despite reassignment — chosen footprint is Overture-named 'Newark Opera House' at 95 E. Main/Academy corner, 20x31 m against the 61-ft frontage; rejected north-side slice was unnamed. NRHP point ~69 m west not trusted, anchor is footprint vertex-mean.
Massing/roof 3.0: 3 brick stories + mansard story and total height are right, but roof_hip inset 5 m reads as a shallow pyramid, not the steep patterned-slate mansard in the NE-elevation photo; the flat east strip runs the whole depth whereas the text limits the 3-story flat roof to the NE corner.
Openings/bays 3.5: six north bays over two segmental-arched floors, five east bays, three storefronts and doors match text/photo rhythm; storefront glazing and corner entrance are simplified.
Features 3.0: ten dormers, cornice/string bands and two chimneys present, but dormers are on the wrong (west) slope, no corbelled brickwork, fanlights/sidelights not modelled.
Materials/color 4.0: brick texture mean RGB ~(122,73,59) matches red brick (wall has texture, no baseColorFactor, so the flat render's beige is a renderer artifact); slate-blue-grey roof and dark accent are right, trim cream plausible.
Footprint fit 3.5: 19x29 m rectangle sits inside the ~20x31 m footprint with a few degrees of tilt mismatch and slight corner spill (plan overlay checked).
Regression/regularity: window grids are regular; no invented silhouette elements beyond the east flat strip.

## Re-judge — stage 5 (NR16, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/3.5/3.5/4.0/3.5 = 3.6
Verdict: PASS
Largest discrepancy: Upper mansard slope is a broad shallow cap with a large flat top rather than a patterned-slate mansard crown, and fanlights/corbelled brickwork are not modelled.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf, freshly rendered (plus rotated view) and compared with nomination text/photos in cache-NC19; wall colour from embedded texture/palette, not the flat render's beige (wall material is textured, no baseColorFactor).
Identity: confident despite reassignment — Overture-named 'Newark Opera House' at 95 E. Main/Academy corner, ~20x31 m against the 61-ft frontage; unnamed north-side slice correctly rejected, NRHP point not used as anchor.
Stage-5 fix verified: steep two-tier mansard (near-vertical skirt 10.6-13.4 m, shallow upper slope to 14.6 m) over an L plan, flat roof confined to the NE corner (u 5.5..9.5, v 8..14.5), dormers now on north (5) and east (4, stopping at the flat corner) slopes, none west — the prior largest discrepancy is resolved.
Massing/roof 3.5: three brick stories plus mansard story and NE 3-story flat corner now read correctly against the corner photo; upper slope/flat top still too broad.
Openings/bays 3.5: six north bays over two segmental-arched floors, five east bays, storefronts and doors match text/photo rhythm; glazing simplified.
Features 3.5: nine dormers on the photographed slopes, cornice/string bands, two chimneys; no corbelled brick, sidelights/fanlights absent.
Materials/color 4.0: palette — brick wall texture mean RGB ~(123,74,59), slate roof [0.30,0.32,0.36], cream trim [0.88,0.83,0.72], dark accent glass [0.15,0.18,0.24]; matches red brick/patterned slate description.
Footprint fit 3.5: plan overlay — 19x29 m rectangle generally inside the ~20x31 m footprint, small corner spill (max ~1.4 m) from the few-degree tilt mismatch (ANG=0).
Regression/regularity: window/dormer grids regular, no invented silhouette elements; no regression from stage 3.
