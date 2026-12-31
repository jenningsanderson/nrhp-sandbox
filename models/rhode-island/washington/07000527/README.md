---
nrhp_ref: '07000527'
name: Hale House
state: rhode-island
county: Washington
city: South Kingstown
address: 2625A Commodore Oliver Hazard Perry Hwy.
gers_id: e3ffa06c-a97e-4b91-8489-f4fd24ac698a
overture_version: 2
status: held
lon: -71.55032972
lat: 41.39803084
eave_height_m: 6.9
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000527.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000527.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000527
sculpt: sculpt.py
anchor:
  lon: -71.55032972
  lat: 41.39803084
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000008f7fb09d39e351c0e41d96bcf0b24440cb24349339e351c06d495865f0b244408b27710c37e351c0aef02e17f1b244408522821637e351c06786e86bf1b244407f4e417e36e351c078f1d995f1b24440ba4fe9bb36e351c00c35af8ff3b24440c0232a5437e351c0fbc9bd65f3b2444043bd2a6137e351c065941dd1f3b24440e30d7a8038e351c0bf3b4382f3b24440304c01c438e351c0e26712abf5b24440959ba8a539e351c0dc06ff6cf5b2444012bd8c6239e351c0b9da2f44f3b2444083baede739e351c024ed461ff3b24440d6a13fd939e351c0d769a4a5f2b244406beb4c463ae351c07e384888f2b2444024c9bd0a3ae351c0f62c639ef0b244408f7fb09d39e351c0e41d96bcf0b24440
  bbox:
  - -71.5504318
  - 41.3979613
  - -71.550201
  - 41.3981222
publishable: false
held_reason: assumptive nearest-footprint match score 27.8 dist 12.2m; identity provisional
footprint_problem: none
review_status: stage-5 fix round applied after independent judge HELD; awaiting re-judge;
  no score claimed
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: assumptive nearest-footprint match score 27.8 dist 12.2m; identity
    provisional
  sculptor_agent: ca755e02-88e1-446f-8fb6-2e58f4400580
  judge_agent: e8f5563c-5c61-4a2e-8f52-980a5b37bd45
  fix_agent: 3e179328-0996-4090-a563-d65777762131
  rejudge_agent: eca76e74-5399-4d3a-833e-4c235462bf55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000527 — Hale House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `uv run python sculpt.py` exit 0 on
2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared with
the nomination text/photos. **Sculptor only — awaiting independent judge;
no score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- 1873 gambrel-roof wood-frame summer house, 2.5 storeys, 3 bays by 2, bell-cast gambrel, wide cornice/deep eaves/paired brackets at returns, matching north rear ell (T footprint), faces south.
- Unpainted shingles over clapboards; open porches facade + sides, chamfered posts/diagonal braces; plain surrounds, 2/2 sash, plank shutters; gable dormers front lower slope + rear upper slope; large sunbonnet gable over central entry; two small interior brick chimneys.
- Centre double door, east Dutch door, west French doors, transoms; 12ft first-floor ceilings. Photos PDF not digitized (placeholder); text-only. Boathouse/pump house/garage unmodelled.

## Match decision

Chosen e3ffa06c v2 score 27.8 dist 12.2m area 188.9m2 h5.98, nearest <=25m, T-shaped outline (main + north ell) converging with text; flagged assumptive. Rejected 7ef509a5/44a6d906 'The Barn' (147-192m) as neighbours.
Chosen GERS e3ffa06c-a97e-4b91-8489-f4fd24ac698a (Overture version 2, area
188.9m2). Anchor = footprint ring vertex-mean
(-71.55032972, 41.39803084), never the NRHP point
(-71.55024293399998, 41.39786974000003).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.4m/gambrel ridge 11.0m from 2.5 storeys, 12ft ceilings; Overture 5.98m is ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands/discs, not modelled text.

## Stage-5 fix round (2026-12-31)

Independent judge HELD (see JUDGE.md); concrete fixes applied in `sculpt.py`,
candidate copied to `rounds/stage-5.gltf`, `render.png` facing the principal
facade and compared with nomination text/photos. Status remains held,
publishable false, no scores claimed.

- True bell-cast gambrel rebuilt (flared eave, steep lower slope, shallow
  upper slope) on main block and matching north ell; wide cornice, deep eaves,
  paired brackets at returns.
- South facade legible: 3 bays, centre double door under sunbonnet gable, 2/2
  glass sash with plank shutters distinct from glass; east Dutch door and west
  French doors under side porches with posts/diagonal braces.
- Weathered unpainted-shingle walls, granite foundation band, brick chimneys,
  lighter roof; explicit base colours, segmented walls.

## Judge reviews

# Judge — 07000527 Hale House (Rhode Island, Washington County, tranche W1)

Final scores: 3/3/3.5/2.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: The defining bell-cast gambrel roof renders as a plain steep gable, losing the house's primary silhouette.
footprintProblem: none

Independent critical judge; did not sculpt this model. Evidence: README match decision, nomination Section 7 text in cache-washington-1, main photo(s) where digitized, and render-07000527.png. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 3/5: 2.5-storey 3x2-bay block, north rear ell (T footprint) and porches present. But Section 7's 'bell-cast gambrel roof, wide cornice, deep eaves, paired brackets' is approximated as steep gable + lower slopes and reads as ordinary gable in render; ell roof also plain gable. Photos not digitized — text-only.
- Openings 3/5: South 3-bay facade, centre double door, dormers in front lower slope and some 2/2 sash/plank shutters coded; side elevation shows only two tall brown openings, facade windows largely hidden behind porch roof.
- Features 3.5/5: Facade/side open porches with posts, sunbonnet gable over entry, gable dormers and two small interior brick chimneys all present — best feature set in tranche — though sunbonnet/brackets/diagonal braces read weakly.
- Materials 2.5/5: Flat beige walls; unpainted shingles over clapboards, granite foundation and plank shutters do not differentiate (shutters render as brown window slabs).
- Footprint 3.5/5: Assumptive nearest footprint (12.2m, 188.9m2) but T-shaped outline converges with documented main+ell; identity provisional per README, footprintProblem none. Boathouse/pump house/garage unmodelled.

## Regression / detail pass

Silhouette-detail error: gambrel simplified to gable is the Hale equivalent of spire-vs-statue — wrong roof type. Dormers/porch detail added while primary roof form regressed.

## Concrete fixes

1. Rebuild roof as true bell-cast gambrel (steep lower slope flaring at eave + shallow upper slope) on main block and matching ell; add wide cornice/deep eaves/brackets at returns.
2. Make south facade read: 3 bays, centre double door under sunbonnet, 2/2 sash with plank shutters distinct from glass; east Dutch/west French doors under side porches.
3. Weathered unpainted-shingle wall tone/texture, granite foundation band; keep porches but lighten roof so facade windows are not swallowed.

## Independent re-judge — stage-5

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: The matching rear ell looms oversized behind the main block, and brackets/railing detail is over-applied relative to the text.
footprintProblem: none

Justification: Massing 3.5: the defining bell-cast gambrel is now genuinely rebuilt — flared eave, steep lower slope, shallow upper slope, gambrel gable profile — on main block and north ell, fixing the stage-3 plain-gable silhouette error against Section 7 'bell-cast gambrel roof, wide cornice, deep eaves, paired brackets at the returns' and the T footprint, though the ell mass looms behind. Openings 3.5: south three bays with centre double door, 2/2 glass sash and plank shutters distinct from glass, three front gable dormers, and coded east Dutch/west French doors; the centre upper window is hidden by the sunbonnet. Features 3.5: facade/side open porches with posts and diagonal braces, large sunbonnet gable, dormers and two small brick chimneys all read; over-complication in the continuous bracket row (text says paired at returns) and an undocumented front-porch railing. Materials 3.5: weathered unpainted-shingle walls, granite foundation band and brick chimneys differentiate where stage-3 was flat beige, though shingle-over-clapboard texture is absent. Footprint 3.5: assumptive nearest footprint (12.2 m, 188.9 m2) whose T outline converges with documented main+ell, footprintProblem none; boathouse/pump house/garage unmodelled but identity is not the blocker it is elsewhere in the tranche.
