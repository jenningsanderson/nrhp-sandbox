---
nrhp_ref: 08000717
name: Rose, Benoni, House
state: rhode-island
county: Washington
city: North Kingstown
address: 97 Lafayette Rd.
gers_id: f36e3a6b-d3b7-4da8-ba39-7154dc7e91bc
overture_version: 4
status: held
lon: -71.48994975
lat: 41.57321226
eave_height_m: 4.3
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000717.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000717.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000717
sculpt: sculpt.py
anchor:
  lon: -71.48994975
  lat: 41.57321226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000e31f11ae5bdf51c0c4a16deb5dc9444001c68e215bdf51c05ff0694e5ec94440c6dbeff55adf51c017fcec365ec94440074147ab5adf51c0b821c66b5ec94440fb08579b5adf51c0118134ad5ec94440d860866b5adf51c05270c2ce5ec944409cbb02765adf51c0945f50f05ec94440d80462235adf51c0b202322a5fc9444007cb7d175bdf51c00ffffa3262c94440a1a014ad5cdf51c0cecded1461c94440125cf6355cdf51c0c3c9479c5fc94440243a15ba5cdf51c03ab82a3f5fc94440c579933a5cdf51c0d68228a95dc94440b39b74b65bdf51c05f9445065ec94440e31f11ae5bdf51c0c4a16deb5dc94440
  bbox:
  - -71.4900346
  - 41.5731708
  - -71.4898766
  - 41.5733093
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
review_status: stage-7 fix round applied after stage-5 re-judge HELD; awaiting re-judge;
  no score claimed
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: ca755e02-88e1-446f-8fb6-2e58f4400580
  judge_agent: e8f5563c-5c61-4a2e-8f52-980a5b37bd45
  fix_agent: e7cf46c0-c792-431c-a10b-1330e7bd5706
  rejudge_agent: b8b28730-fc83-4666-bd09-a67993f2b0a4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000717 — Rose, Benoni, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `uv run python sculpt.py` exit 0 on
2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared with
the nomination text/photos. **Sculptor only — awaiting independent judge;
no score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- 1882 vernacular Victorian: 1.5-storey end-gable central block, full-length one-storey flat-roof ell east, one-storey flat-roof ell west (facade to mid-depth), semi-hexagonal oriel bay eastern facade, entrance porch southeast corner.
- Fieldstone foundation, cedar clapboards over vertical planks, front-gable asphalt roof, two brick chimneys on ridge (west slope centre + back third), 2/2 sash simple surrounds, 1/1 in oriel (4 openings), south 3-panel door arched lights.
- Photos PDF not digitized (placeholder); text-only, wall colour inferred pale clapboard. Chicken coop west of driveway unmodelled.

## Match decision

REASSIGNED: top candidate c7f25ee9 (point-in-footprint, 28.4m2) and neighbours are tiny fragments, rejected too-small/wrong-building. NRHP point (-71.488029,41.573221) is ~165m east of published coordinate 41.57333,-71.49000. Chosen f36e3a6b v4 area ~124m2 h6.02, nearest house-size footprint to published coordinate (11m centroid), plan fits central block+ells. Identity provisional.
Chosen GERS f36e3a6b-d3b7-4da8-ba39-7154dc7e91bc (Overture version 4, area
122.6m2). Anchor = footprint ring vertex-mean
(-71.48994975, 41.57321226), never the NRHP point
(-71.48802891399998, 41.57322105000003).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.6m/ridge 8.6m from 1.5-storey end-gable block; Overture 6.02m ML mid-roof.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands/discs, not modelled text.

## Stage-5 fix round (2026-12-31)

Independent judge HELD (see JUDGE.md); concrete fixes applied in `sculpt.py`,
candidate copied to `rounds/stage-5.gltf`, `render.png` facing the principal
facade and compared with nomination text/photos. Status remains held,
publishable false, no scores claimed.

- Oriel glazed: 1/1 windows on four semi-hexagonal facets (front, both
  angled, east side); regular 2/2 glass sash with simple surrounds/top moulding
  on facade and ells.
- Porch roof separated from oriel; SE porch door with arched lights,
  balustrade and steps legible; central block lowered to eave 5.2/ridge 7.9m;
  ridge brick chimneys reduced to ridge scale.
- Fieldstone foundation bands, pale cedar-clapboard walls; explicit base
  colours, segmented walls.
- Deferred (not rejected): identity/aerial verification - provisional match
  remains, so status stays held.

## Stage-7 fix round (2026-12-31)

Second fix iteration after stage-5 re-judge HELD (3.30; see JUDGE.md, not
edited here). Candidate copied to `rounds/stage-7.gltf` (hash-identical),
`render.png` facing the south facade/oriel and compared with Section 7 text
(photos not digitized). Status remains held, publishable false, no scores
claimed. Footprint, GERS and anchor unchanged; stage-5 colours,
panelization and opening offsets kept (heights of gable/upper sash follow
the lowered eave).

- Central block lowered to documented 1.5-storey proportion: eave
  5.2m -> 4.3m, ridge 7.9m -> 6.6m (rise 2.3m over 3.0m run, ~37 degrees;
  Overture 6.02m ML read corroborates), still clear of the 3.2m one-storey
  ells; cornice band, gable windows, half-storey sash and ridge chimneys
  lowered with it. Front-matter eave/total heights updated to match.
- Identity/footprint hold unchanged and not claimed resolved: provisional
  reassigned match, chicken coop unmodelled (one-of-several); status held.

## Judge reviews

# Judge — 08000717 Rose, Benoni, House (Rhode Island, Washington County, tranche W1)

Final scores: 3.5/2.5/3/2.5/3 = 2.90
Verdict: HELD
Largest discrepancy: The semi-hexagonal oriel bay and south facade are blank — the documented 4 oriel windows and 2/2 sash rhythm do not read.
footprintProblem: one-of-several

Independent critical judge; did not sculpt this model. Evidence: README match decision, nomination Section 7 text in cache-washington-1, main photo(s) where digitized, and render-08000717.png. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 3.5/5: 1.5-storey end-gable central block, full-length east flat-roof ell, west flat-roof ell to mid-depth, oriel and SE entrance porch match Section 7 plan/form well in render. Central block may be tall/steep vs 1.5 storeys.
- Openings 2.5/5: Only gable window and two ell windows read; oriel's four 1/1 openings, facade 2/2 sash in simple surrounds and south 3-panel door with arched lights are blank/hidden. Photos not digitized — text-only, colour inferred.
- Features 3/5: Oriel volume, porch with balustrade and two ridge brick chimneys present; chimneys oversized/tall and porch roof merges with oriel roof, Victorian porch/entrance detail weak.
- Materials 2.5/5: Flat beige clapboard, dark asphalt flat/gable roofs, brown chimneys; fieldstone foundation, cedar clapboard over vertical planks and trim mouldings do not differentiate.
- Footprint 3/5: Reassigned after rejecting tiny point-in-footprint fragments; chosen 122.6m2 nearest house-size footprint to published coordinate (11m), plan fits block+ells — identity provisional per README. Chicken coop unmodelled (one-of-several).

## Regression / detail pass

Massing-first success with opening regression: oriel built as volume but left windowless, turning a glazed feature into a blank turret. Regular 2/2 sash must stay regular.

## Concrete fixes

1. Glaze oriel: 4 one-over-one windows on semi-hexagonal facets; add regular 2/2 facade/ell sash with simple surrounds and top moulding.
2. Separate porch roof from oriel, show SE porch door/balustrade; reduce chimney height/bulk to ridge scale.
3. Fieldstone foundation band and pale cedar-clapboard texture; verify identity/provisional match against aerial before PASS.

## Independent re-judge — stage-5

Re-judge scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: The central block remains tall and steep for a 1.5-storey house and the match is still provisional with the chicken coop unmodelled.
footprintProblem: one-of-several

Justification: Massing 3.5: 1.5-storey end-gable central block, full-length east flat-roof ell, west ell to mid-depth, semi-hexagonal oriel and SE porch retain the stage-3 plan fidelity to Section 7, with the block lowered, though it still reads tall/steep and the west ell is truncated and blank. Openings 3.5: the oriel is now glazed on its visible facets (four 1/1 openings coded) and regular 2/2 sash with surrounds/top moulding appear on facade and ells, fixing the stage-3 blank-turret regression; the fourth oriel window is hidden behind the porch. Features 3.5: porch roof separated from the oriel, SE door with arched lights, balustrade and steps read, and ridge brick chimneys are reduced to ridge scale, though porch/Victorian detail stays schematic. Materials 3: fieldstone foundation bands and pale cedar-clapboard walls are coded, but render as flat beige/grey with no fieldstone or clapboard texture and colour remains inferred (photos not digitized). Footprint 3: reassigned nearest house-size footprint to the published coordinate (11 m, 122.6 m2) with plan convergence but identity provisional and aerial verification deferred; one-of-several for the unmodelled chicken coop.

## Independent re-judge — stage-7
Re-judge scores: 4/3.5/3.5/3/3 = 3.40
Verdict: HELD
Largest discrepancy: The match remains provisional with the chicken coop unmodelled, and wall colour/texture are inferred with photos not digitized.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash verified identical to rounds/stage-7.gltf. Massing 4: the stage-7 fix succeeds — lowering the central block to eave 4.3 m/ridge 6.6 m gives a convincing documented 1.5-storey end-gable proportion, still clear of the one-storey flat-roof east and west ells, with semi-hexagonal oriel and SE porch retaining Section 7 plan fidelity and no regression from stage-5. Openings 3.5: oriel glazed on its visible facets and regular 2/2 sash with surrounds appear on facade and ells, though sash subdivision reads as dark slabs and the fourth oriel window is hidden behind the porch. Features 3.5: porch roof separated from the oriel, SE door, balustrade and steps read, and ridge brick chimneys are at ridge scale, though Victorian porch detail stays schematic. Materials 3: fieldstone foundation bands and pale cedar-clapboard walls render as flat beige/grey with no fieldstone or clapboard texture, and colour remains inferred (photos not digitized). Footprint 3: reassigned nearest house-size footprint to the published coordinate (11 m, 122.6 m2) with plan convergence but identity provisional and aerial verification deferred; one-of-several for the unmodelled chicken coop, so mean and identity keep it HELD.
