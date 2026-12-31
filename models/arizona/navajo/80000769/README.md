---
nrhp_ref: '80000769'
name: Hulet, John R., House
state: arizona
county: navajo
city: Snowflake
address: Hulet Ave. and Smith St.
gers_id: 5735b4b4-daec-4113-8f0f-a981a48c3feb
overture_version: 1
status: finished
held_reason: null
lon: -110.08258892
lat: 34.5096786
eave_height_m: 5.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000769.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000769.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000769
sculpt: sculpt.py
anchor:
  lon: -110.08258892
  lat: 34.5096786
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000099c57a5949855bc04531d4bc3e41414027abd84e4a855bc06fb081be3e41414045099f524a855bc04d2ec6c03a414140e1911dc047855bc03bf1e6ba3a41414058f32dbd47855bc0515557f43d4141406325e65949855bc03a1389f83d41414099c57a5949855bc04531d4bc3e414140
  bbox:
  - -110.0826613
  - 34.5096048
  - -110.0825036
  - 34.5097273
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000769 — Hulet, John R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

1.5-story brick house 40x46ft, cross-gable asphalt roof, corbelled chimneys, bracketed boxed eaves, scalloped bargeboards, east main facade, full-width hipped front porch (4 turned posts), 3-opening facade, south porch, 1-story brick rear addition. Photo E/S viewed.

## Match decision

Chosen GERS `5735b4b4-daec-4113-8f0f-a981a48c3feb` v1, score 35.2, dist 4.8 m,
area 170.6 m², sources OpenStreetMap. score35.2 dist4.8m area170.6, margin 22.0; 14.5x13.5m fits 40x46ft+porches/addition.
Anchor = footprint ring vertex-mean (-110.08258892, 34.5096786), never the NRHP point
(-110.08249727299994, 34.50956142300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.5×13.5 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): cross-gable rebuilt over two intersecting wings (east front wing + E-W cross wing + rear addition), porch roof changed from flat slab to hipped, upper front windows and south porch added, chimneys at gable ends. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 5.8 m / total 9.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 80000769 Hulet, John R., House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: cross-gable roof over two intersecting wings collapsed into a single gable; full-width hipped porch modelled as a flat slab
footprintProblem: none

## Critique
Brick 1.5-story proportions, east three-opening facade, full-width front porch on four posts, corbelled chimneys, bracketed eaves and rear addition broadly match text/photo, and footprint fits 40x46 ft plus porches. Asymmetrical intersecting-wing massing, scalloped bargeboards, south porch and upper front windows are missing, holding it just below the pass bar.

## Regression / detail check
Windows regular; silhouette single ridge vs cross-gable; chimneys/brackets present, porch roof form wrong.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: scalloped bargeboards and bracketed eave detail remain simplified; upper/south-porch fenestration sparse
footprintProblem: none

### Critique
Cross-gable over intersecting wings, hipped full-width porch on four posts, east 3-opening facade, corbelled chimneys and rear addition match text/photo and footprint fits 40x46 ft.

### Regression / detail check
No regression; flat porch slab fixed to hipped roof, chimneys at gable ends, window regularity appropriate, dormers none expected.
