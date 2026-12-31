---
nrhp_ref: '85001850'
name: Bowman, W. G., House
state: arizona
county: santa_cruz
city: Nogales
address: 112 Sierra
gers_id: 41bf6ebc-a9ca-4ad7-8585-976860b65a48
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.9370245
lat: 31.34289285
eave_height_m: 6.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001850.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001850.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001850
sculpt: sculpt.py
anchor:
  lon: -110.9370245
  lat: 31.34289285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c2cfc99cf8bb5bc0cd9541b5c1573f40bdeab765f6bb5bc087a2409fc8573f40bdb66dcef7bb5bc0b4fa8ff1cd573f40c29b7f05fabb5bc0f9ed9007c7573f40c2cfc99cf8bb5bc0cd9541b5c1573f40
  bbox:
  - -110.9371351
  - 31.3427995
  - -110.9369139
  - 31.3429862
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001850 — Bowman, W. G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

Text PDF not digitized; inventory form+photos in Photos PDF viewed incl. supplemental facade view looking northwest. c.1918 W.G. Bowman House, 2-story 80x50ft Neo-Classical Revival stucco/concrete, hip roof Spanish tile with intersecting pedimented gables, denticulated cornice, first-floor three-vertical-panel windows with toplight, central French-door entry, front porch and west carport supporting balconies above, medallions in frieze, balustrade above porch.

## Match decision

Chosen GERS `41bf6ebc-a9ca-4ad7-8585-976860b65a48` v1, score 26.0, dist 14.0 m,
area 210.7 m², sources Google Open Buildings. identity_held assumptive nearest: score26.0 dist14.0m area210.7m2 (17x12m main block) on Sierra Ave; larger 395.6m2 candidate 23.4m east explicitly rejected (long axis NW-SE, across-street neighbour), smaller fragments rejected. Porch/carport modelled attached to main block.
Anchor = footprint ring vertex-mean (-110.93702450, 31.34289285), never the NRHP point
(-110.93693649199997, 31.34271611500003).

## Model / stages / palette / heights

1. Massing: stucco main block hip Spanish-tile roof + pedimented front gable.
2. Openings/features: French-door entry and panel windows on front (Bk) wall, side windows.
3. Refinement: front porch/carport slabs+columns, balcony balustrade, dentil cornice band, medallion discs.
5. Fix round (stage-5): block enlarged from 17×12 m toward documented 80×50 ft (22×14 m; identity/footprint remain assumptive, flagged) with porch/carport rescaled; stepped-box pediment replaced by triangular pediment with intersecting cross-gable roof. Regression check vs stage-3: no added complexity without evidence; openings verified on modelled walls, regular window rhythm retained, silhouette details (dome/pediment/gable vs spire, signage lettering omitted, chimneys/dormers only as documented) checked.

Openings are placed only on the modelled wall segments named in `sculpt.py`
(block u[-11,11] v[-7,7] m, u at 42°),
not on the full footprint bounding box. Heights eave 6.8 m / total 9.0 m:
Eave 6.8m two-story, hip total 9.0m photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos
(or the inventory form in the Photos PDF where Text is not digitized) were sufficient.

## Judge reviews

# Judge — 85001850 (independent, az2-0 Santa Cruz)

Scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: modelled 17x12m block is well under the documented 80x50ft house on an assumptive score-26 footprint, and pedimented gables are stepped boxes
footprintProblem: too-small

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination text/inventory form and NPS photos in cache-az2-0 viewed against candidate render (renders.png / render-85001850.png) and sculpt.py dimensions/openings; sculpt.py not edited.

Stucco, Spanish-tile hip roof, French-door entry, panel windows, front porch/carport, balcony balustrade, dentil band and medallion discs are all attempted. Proportions and identity remain weak; intersecting pedimented gables do not read as gables. Detail check: medallions regular, no signage invented.

Regression/detail check: window regularity, silhouette details (dome/turret/tower/finial vs spire), signage, chimneys and dormers checked against evidence as noted above; complexity without evidence counted against features.

## Re-judge (stage-5, independent)

Final scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: assumptive score-26 footprint (210.7m2) is smaller than both documented 80x50ft house and enlarged 22x14m model, so identity/footprint remain unproven
footprintProblem: too-small

Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md, README and nomination evidence in cache-az2-0 read; candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py and compared vs evidence photos and rounds/stage-3.gltf. No sculpt/README edits.

Triangular pediment/cross-gable replaces stepped boxes; stucco, tile hip, French doors, panel windows, porch/carport, balustrade, dentils and medallions retained and rescaled. Proportions closer, footprint identity is the blocker.

Regression/detail check: stage-5 vs stage-3 compared directly; no complexity added without evidence and no window-regularity regression found. Silhouette details (dome/cupola/turret/pediment/gable vs spire/statue), signage (lettering omitted, bands/blade sign only as documented), chimneys and dormers checked against evidence as noted above.
