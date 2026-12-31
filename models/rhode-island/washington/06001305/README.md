---
nrhp_ref: '06001305'
name: Weekapaug Inn
state: rhode-island
county: Washington
city: Westerly
address: 25 Spray Rock Rd.
gers_id: 507119d2-f4d7-49bd-8258-17a4e4b14f2a
overture_version: 1
status: finished
lon: -71.75037094
lat: 41.33053338
eave_height_m: 7.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001305
sculpt: sculpt.py
anchor:
  lon: -71.75037094
  lat: 41.33053338
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b0000006f6182bf04f051c0e76ed74b53aa44402079e75006f051c0ff9c386f52aa444044f0092307f051c0162fbbcc55aa444067f4fe9a07f051c02810768a55aa44409702d2fe07f051c0b6c4252257aa4440013dc38a09f051c021f1e14856aa4440e399e15009f051c0c2a6295d55aa4440663046240af051c0f2a08fe854aa4440a86a27ef08f051c00d99e1f54faa44400800338408f051c0bffb993050aa44401a2c41eb06f051c08d00b8a349aa44403dba6ccf07f051c0ec7eba2649aa444056ffd60407f051c0599d41e845aa4440149d1b8906f051c0713b342c46aa44404aca822e06f051c078746db944aa4440d4298f6e04f051c065790db045aa4440da8aa2ac04f051c023fa10af46aa4440f8020efc03f051c094c95f1047aa44405d0d9aa704f051c0f26904d149aa4440818af4ec03f051c0e0b65b374aaa444086ff740305f051c0253d0cad4eaa44407cd3f4d901f051c0725e526b50aa444064bc9cc802f051c0c336983c54aa444081e9b46e03f051c0f963ffe153aa444063d009a103f051c0fe7c5bb054aa4440158c4aea04f051c06ad729fb53aa44406f6182bf04f051c0e76ed74b53aa4440
  bbox:
  - -71.750619
  - 41.3302223
  - -71.750113
  - 41.3307841
publishable: true
held_reason: null
footprint_problem: one-of-several
review_status: stage-5 fix round applied after independent judge HELD; awaiting re-judge;
  no score claimed
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: ca755e02-88e1-446f-8fb6-2e58f4400580
  judge_agent: e8f5563c-5c61-4a2e-8f52-980a5b37bd45
  fix_agent: 3e179328-0996-4090-a563-d65777762131
  rejudge_agent: eca76e74-5399-4d3a-833e-4c235462bf55
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06001305 — Weekapaug Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `uv run python sculpt.py` exit 0 on
2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared with
the nomination text/photos. **Sculptor only — awaiting independent judge;
no score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- 1939 inn: 2.5-storey gable-roof, oriented north-south, entrance west, water side east; seven sections, gables same direction, alternately shorter/taller, sections 2-4 project on entrance elevation (three houses joined by hyphens).
- Concrete foundation; painted clapboard ground storey, unpainted shingles above, 2nd floor overhangs slightly, oversize corner drops, wide eaves, large gable dormers, central long shed dormer both elevations, flat-roof porte-cochere.
- Regular fenestration: single 6/6 ground, paired 2nd/dormers, shutters upper; east short 2-storey dining ell, gable roof, 2nd-storey veranda/open deck. Photos PDF not digitized (placeholder); text-only.

## Match decision

Chosen 507119d2 v1 score 115 dist 0m area 1151.2m2, point-in-footprint, Overture name 'Weekapaug Inn' exact. Main inn only; garage/Elks/Pagoda/caretaker/cabanas and north additions unmodelled (one-of-several).
Chosen GERS 507119d2-f4d7-49bd-8258-17a4e4b14f2a (Overture version 1, area
1151.2m2). Anchor = footprint ring vertex-mean
(-71.75037094, 41.33053338), never the NRHP point
(-71.75038691899994, 41.33036209000005).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.6m/ridge 11.2m from 2.5 storeys + dormers; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands/discs, not modelled text.

## Stage-5 fix round (2026-12-31)

Independent judge HELD (see JUDGE.md); concrete fixes applied in `sculpt.py`,
candidate copied to `rounds/stage-5.gltf`, `render.png` facing the principal
facade and compared with nomination text/photos. Status remains held,
publishable false, no scores claimed.

- Seven sections tightened into one long inn: tall sections with lower hyphen
  step-downs, shallower depth, wide eaves; east dining ell shrunk with
  second-storey veranda/open deck, columns and rails.
- Regular fenestration both long elevations: single 6/6 ground, paired upper
  windows with shutters, large gable dormers, central shed dormers, west
  porte-cochere + entrance legible.
- Storey material split: painted clapboard ground (pale) vs unpainted shingle
  above (weathered brown), slight second-floor overhang, oversize corner drops,
  concrete foundation. Invented chimneys removed - none in Section 7 text.
- Explicit base colours on all materials, segmented walls.

## Judge reviews

# Judge — 06001305 Weekapaug Inn (Rhode Island, Washington County, tranche W1)

Final scores: 3.5/3/3/2.5/4 = 3.20
Verdict: HELD
Largest discrepancy: Seven sections read as a row of separate deep houses with sparse windows, losing the inn's regular paired fenestration and clapboard/shingle storey split.
footprintProblem: one-of-several

Independent critical judge; did not sculpt this model. Evidence: README match decision, nomination Section 7 text in cache-washington-1, main photo(s) where digitized, and render-06001305.png. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 3.5/5: Seven N-S sections, alternating shorter/taller, gables same direction, projecting middle sections and east dining ell match Section 7 ('three gable-roof houses joined by shorter, smaller hyphens'). Sections are too deep/house-like and roofs too separated; ell is a large blank block.
- Openings 3/5: Dormers and some ground/paired upper windows present, but only ~3 bays per section read vs 'fenestration is regular, single 6/6 ground, paired second/dormers' with shutters; most walls blank in render. No photos digitized — text-only evidence.
- Features 3/5: Large gable dormers, central shed dormers, porte-cochere and east ell veranda/deck are coded but porte-cochere/veranda do not read in render; oversize corner drops, second-floor overhang and wide eaves absent. Two chimneys appear without textual support.
- Materials 2.5/5: Uniform beige walls/dark roofs; documented painted clapboard ground storey vs unpainted shingles above, concrete foundation and shutters do not differentiate.
- Footprint 4/5: Strongest match in tranche: point-in-footprint, Overture name 'Weekapaug Inn' exact, 1151.2m2. Main inn only — garage/Elks/Pagoda/caretaker/cabanas/additions unmodelled (one-of-several).

## Regression / detail pass

Over-complication: alternating sections exaggerated into independent houses; invented chimneys are a silhouette addition not in Section 7. Regular paired windows must not become sparse/irregular.

## Concrete fixes

1. Tighten section depth/roof junctions into one long inn with hyphen step-downs; shrink/ articulate east dining ell with veranda/deck visible.
2. Regularise fenestration: single 6/6 ground, paired upper/dormer windows with shutters on both long elevations; verify west porte-cochere reads.
3. Split materials by storey (painted clapboard below, unpainted shingle above), add corner drops/overhang/wide eaves; remove or document chimneys.

## Independent re-judge — stage-5

Re-judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: The east dining-ell roof looms as a large dark mass behind the centre and the seven alternating sections still read more house-like than hyphen-joined.
footprintProblem: one-of-several

Justification: Massing 3.5: seven sections tightened into one long 2.5-storey inn with hyphen step-downs, wide eaves and a shrunk east dining ell, closer to Section 7 'three gable-roof houses joined by shorter, smaller hyphens' than stage-3's separated deep houses, though section depth/roof junctions remain heavy and the ell roof dominates the skyline. Openings 3.5: regular fenestration restored — single 6/6 ground, paired upper windows with shutters, large gable dormers and central shed dormer — fixing stage-3 sparsity, though shutters merge into dark slabs and ground windows crowd at the left end. Features 3.5: flat-roof porte-cochere and entrance read, east veranda/open deck with columns/rails are coded, corner drops/overhang are coded but barely legible, and the invented stage-3 chimneys are correctly removed (none in Section 7). Materials 3.5: documented storey split now implemented, painted clapboard ground (pale) versus unpainted shingle above (weathered brown) with concrete foundation, though the brown is saturated and untextured. Footprint 4: point-in-footprint with exact Overture name 'Weekapaug Inn' (1151.2 m2) is the tranche's strongest match; one-of-several because garage/Elks/Pagoda/caretaker/cabanas/additions remain unmodelled. Regression check: rear-slope dormers peeking over the ridge add visual clutter but no silhouette-type error.
