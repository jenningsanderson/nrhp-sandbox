---
nrhp_ref: '92000331'
name: Houston Coal Company Store
state: west-virginia
county: mcdowell
city: Kimball
address: US 52
gers_id: 669f4274-9488-48ca-b005-45d625fd80c0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.50877515
lat: 37.42997555
eave_height_m: 4.9
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000331
anchor:
  lon: -81.50877515
  lat: 37.42997555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000048fdf50a8b6054c0559d7a4908b74240dc12b9e08c6054c08e8f16670cb742404575841d906054c079a16fc108b7424026c9ce36926054c058480a760db74240b4f0ab28946054c0fa5fae450bb7424075273339906054c076864e7402b7424048fdf50a8b6054c0559d7a4908b74240
  bbox:
  - -81.5090429
  - 37.4297624
  - -81.5084865
  - 37.4300983
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000331 — Houston Coal Company Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, held pending re-judge).
Render in `render.png`.
Stage 5 fix round (McDowell HELD, JUDGE.md fixes, cache-wv7 evidence re-checked): Degenerate pediment prism replaced with a real low-pitched pediment volume over the centre double door, facade wall and cornice rising beyond the roofline, with fanlight transom and blank name panel (lettering not modelled); secondary entrances added off the porch into the projecting end wings and on the east side under bracketed awnings; nine-bay round-arch facade, larger end-bay windows, rear four-arch delivery arcade with platform and ridge solar windows kept; brick/tile-shingle contrast strengthened. Porch/platform/L-wing remain flagged as merged into the oversize footprint, not treated as the building polygon. `rounds/stage-5.gltf` = `candidate.gltf`, pending independent re-judge; fixer did not judge.

## Evidence

c.1923 one-story brick company store, L plan with short projecting end wings, hipped tile-shingle roofs with broad eaves, nine-bay south facade, center double door with fanlight under low pediment extending beyond roofline, three round-arch windows each side, larger round-arch windows in projecting end bays, concrete porch across facade between end bays, round-arch windows east side, rear L delivery arcade with four pairs double doors behind round arches and concrete platform, solar windows on ridge. Section 7 + Photos viewed (symmetrical arched facade, hip tile roof).


## Match decision

Top candidate score 61.3, exact name, dist 3.7 m, 832.9 m2 oversize/merged with porch, platform and L wing. Accepted, flagged merged/oversize.
Anchor = footprint ring vertex-mean (-81.50877515, 37.42997555),
never the NRHP point [-81.50878343799997, 37.42999982600003]. Footprint 832.9 m2,
dist 3.7 m, score 61.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Houston Coal Company Store. Footprint problem: merged/oversize: porch/platform/L wing in footprint.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.9 m, total 7.6 m. Eave 4.9 m / total 7.6 m hip ridge from one tall story + photo; Overture height 4.78 m is eave-like.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Stage-5 fix applied per JUDGE.md; held pending independent re-judge. Fixer did not judge; JUDGE.md and county index unchanged by this round.

## Judge reviews

# JUDGE — 92000331 Houston Coal Company Store

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photos in cache-wv7 (c.1923 one-story brick store, L plan with short projecting end wings, hipped tile-shingle roofs with broad eaves, nine-bay south facade, center double door with fanlight under low pediment extending beyond roofline, three round-arch windows each side, larger round-arch windows in projecting end bays, concrete porch across facade between end bays, round-arch east windows with bracketed-awning secondary entrances, rear L delivery arcade with four pairs of double doors behind round arches and concrete platform, solar windows on ridge); README, render.png and sculpt.py inspected, geometry not edited. Triangular shards in the render are a painter's-algorithm artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | L plan, projecting end wings, porch and broad hip roofs present, but the roof mass dominates and the centre pediment prism is degenerate/flat in the code, so the pediment beyond the roofline does not read. |
| Openings/bays | 3.5 | Nine-bay arched facade, larger end-bay windows, east arches and four rear arcade doors present; fanlight and porch secondary entrances absent. |
| Features | 3.0 | Porch columns/roof and ridge solar-window boxes present; pediment, bracketed awnings and company name absent/token. |
| Materials/color | 3.5 | Brick walls with reddish tile roof and concrete porch are close; roof/wall contrast is low. |
| Footprint fit | 2.5 | Exact name at 3.7 m, but 832.9 m2 footprint is oversize/merged with porch, platform and L wing against the modelled volumes. |

Final scores: 3.0/3.5/3.0/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: The low centre pediment extending beyond the roofline — the facade's signature — is a degenerate flat prism and does not read, on an oversize merged footprint.
footprintProblem: too-big

Specific fix instructions:
- Build a real low-pitched pediment volume over the centre double door with fanlight, rising beyond the roofline.
- Add porch secondary entrances and east bracketed awnings; keep nine-bay arch rhythm and rear four-arch arcade.
- Flag/split porch and platform from the footprint fit rather than treating the merged polygon as the building.
- Regression/detail pass: arch rhythm regular, hip silhouette correct, pediment is not a spire/statue-type error once built; no prior judged round.

## Independent re-judge (stage 5)

Independent re-judge (did not sculpt/fix). Stage-5 candidate/render/README/sculpt.py inspected against prior JUDGE.md evidence and fix instructions; geometry not edited. Triangular shards are a painter's-algorithm render artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | L plan, projecting end wings, porch and broad tile hips present; real pediment volume now coded but barely reads in render. |
| Openings/bays | 4.0 | Nine-bay round-arch facade, larger end windows, fanlight, secondary entrances, east arches and rear arcade present. |
| Features | 3.5 | Pediment/cornice, bracketed awnings, porch and ridge solar windows present; name lettering absent. |
| Materials/color | 3.5 | Brick with reddish tile roof and concrete porch; contrast improved. |
| Footprint fit | 2.5 | 832.9 m2 footprint oversize/merged with porch, platform and L wing. |

Final scores: 3.5/4.0/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Oversize merged footprint and pediment still weakly legible against dominant roof.
footprintProblem: too-big

Specific fix instructions:
- Resolve/split the merged oversize footprint or document why modelled volumes cover it; strengthen the largest discrepancy above.
- Regression/detail pass: documented rhythm/silhouette checked against prior round; no new spire/statue-type error introduced.
