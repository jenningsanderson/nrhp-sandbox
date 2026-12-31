---
nrhp_ref: '100003413'
name: Clarke, Samuel, Farm
state: rhode-island
county: Washington
city: Richmond
address: 106 Lewiston Ave.
gers_id: 5553ab0b-f39b-41da-9d12-201463bbff53
overture_version: 5
status: held
lon: -71.62476347
lat: 41.46068303
eave_height_m: 3.0
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003413.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003413.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003413
sculpt: sculpt.py
anchor:
  lon: -71.62476347
  lat: 41.46068303
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000031314c5cfde751c057ba1688f9ba444019935918fde751c03be12538f5ba444086dc56c4fae751c035385b8af5ba4440a3682fecfae751c0b1f1aa18f8ba44404f1f813ffce751c02209b1e9f7ba4440b471c45afce751c0c22852abf9ba444031314c5cfde751c057ba1688f9ba4440
  bbox:
  - -71.6248389
  - 41.4606085
  - -71.6246806
  - 41.4607443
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
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 100003413 — Clarke, Samuel, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `uv run python sculpt.py` exit 0 on
2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared with
the nomination text/photos. **Sculptor only — awaiting independent judge;
no score claimed.**

## Evidence (nomination Section 7 read; photos viewed where digitized)

- Dwelling ca.1691 enlarged ca.1700-1785: south-facing 1.5-storey main block, asphalt side-gambrel roof descending to first-floor level front/rear, stone centre chimney engraved S.C. 1785, five-bay facade centre entrance, clapboard, stone foundation.
- 6-panel door, 5-light transom, stone slab step; 8/12 sash facade/first floor sides, 6/9 and 9/6 upper sides; two shed dormers paired 12-light casements front slope, two rear.
- Rear ell 1.5 storeys, gambrel roof to first-floor level east/west, exterior stone chimney north, clapboard, granite foundation, board doors east/west, shed dormers. Six outbuildings (barn/corn crib/wagon shed/blacksmith/school/privy) unmodelled. Photos in Text PDF; photo PDF not digitized.

## Match decision

Polygon record, 7 contributing buildings; all candidates polygon-overlap 1.00. Chosen 5553ab0b v5 area 131.9m2 h2.76(ML), south-west cluster footprint whose N-S extent fits south-facing main block + north rear ell. Rejected 997e65e9 (273.6m2, barn with additions east), 71267972 (85m2 wagon shed/school west), d41a4eb9/8e8a45c2 (small outbuildings). Dwelling only, one-of-several.
Chosen GERS 5553ab0b-f39b-41da-9d12-201463bbff53 (Overture version 5, area
131.9m2). Anchor = footprint ring vertex-mean
(-71.62476347, 41.46068303), never the NRHP point
(-71.62557694206781, 41.46169484093135).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Gambrel eave 3.4m/ridge 6.4m from 1.5 storeys, ~7ft ceilings; Overture 2.76m is ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands/discs, not modelled text.

## Stage-5 fix round (2026-12-31)

Independent judge HELD (see JUDGE.md); concrete fixes applied in `sculpt.py`,
candidate copied to `rounds/stage-5.gltf`, `render.png` facing the principal
facade and compared with nomination text/photos. Status remains held,
publishable false, no scores claimed.

- Clean continuous gambrels: steep lower slopes to first-floor level front/
  rear (main) and east/west (ell), no fins at ell junction (no junction gable).
- Five-bay south facade restored: centre 6-panel door, 5-light transom, stone
  slab, two 8/12 glass sash each side; side 8/12 lower, 6/9 east / 9/6 west
  upper, splayed-lintel trim, wide-weatherboard north wall.
- Shed dormers flush in lower slopes with paired 12-light casements (2 front;
  paired + single 6/6 rear per text), ell slope dormers, board doors, bulkhead,
  stone chimneys/foundation with engraved-plaque band.
- Explicit base colours, segmented walls. One-of-several flag kept: six
  outbuildings remain unmodelled, so status stays held.

## Stage-7 fix round (2026-12-31)

Second fix iteration after stage-5 re-judge HELD (3.30; see JUDGE.md, not
edited here). Candidate copied to `rounds/stage-7.gltf` (hash-identical),
`render.png` facing the south facade and compared with Section 7 text
(photo PDF not digitized). Status remains held, publishable false, no
scores claimed. Footprint, GERS and anchor unchanged; stage-5 colours,
panelization and opening offsets kept.

- Rear-ell gambrel rebuilt cleanly like the main gambrel: same profile and
  5.9m ridge, but each profile segment now starts where it meets the main
  block's north slope (valley line, segmented along its length) instead of
  running south through the main roof and fragmenting into fin-like planes
  at the junction. North profile gable retained.
- Identity/footprint hold unchanged and not claimed resolved: dwelling by
  polygon-cluster layout, six outbuildings unmodelled (one-of-several);
  status stays held.

## Judge reviews

# Judge — 100003413 Clarke, Samuel, Farm (Rhode Island, Washington County, tranche W1)

Final scores: 3/2.5/3/3/3 = 2.90
Verdict: HELD
Largest discrepancy: Gambrel roof planes fragment into sticking fins and the five-bay south facade shows only door plus two windows instead of four 8/12 sash flanking the centre entrance.
footprintProblem: one-of-several

Independent critical judge; did not sculpt this model. Evidence: README match decision, nomination Section 7 text in cache-washington-1, main photo(s) where digitized, and render-100003413.png. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 3/5: 1.5-storey main block with side-gambrel descending to first-floor level, rear ell with gambrel and two stone chimneys are recognisable. Roof geometry is fragmented with fin-like gable panels at ell junction; main/ell hierarchy muddled. Photos in Text PDF, photo PDF not digitized.
- Openings 2.5/5: Centre door with stone step and shed dormers with paired casements present, but facade bay count reads 3 not five; 8/12 facade, 6/9 and 9/6 side sash distinctions and 5-light transom do not read; side wall largely blank.
- Features 3/5: Shed dormers front slope, centre stone chimney (engraved S.C. 1785 not modelled), rear exterior stone chimney and stone foundation band present; ell board doors/dormers/bulkhead weak.
- Materials 3/5: Pale clapboard, dark asphalt gambrel and stone chimneys/foundation differentiate better than most in tranche; wide weatherboard north wall and splayed lintels absent.
- Footprint 3/5: Polygon farm record, dwelling chosen by cluster layout (131.9m2, N-S extent fits main+rear ell) among 7 contributing buildings — identity by layout, provisional; six outbuildings unmodelled (one-of-several).

## Regression / detail pass

Over-complication at roof junction: gambrel + ell gambrel intersect into fins/spikes. Dormers render as boxy sheds with bowtie panes; regular five-bay rhythm must be restored, not approximated.

## Concrete fixes

1. Clean gambrel geometry: continuous steep lower slopes to first-floor level front/rear, no fins at ell junction; ell gambrel east/west likewise.
2. Restore five-bay south facade: centre 6-panel door + 5-light transom + stone slab, two 8/12 sash each side; side 8/12 lower, 6/9 / 9/6 upper.
3. Shed dormers lower/flush in lower slope with paired 12-light casements (2 front, 2 rear + ell dormers); stone chimney texture, keep one-of-several flag until outbuildings modelled.

## Independent re-judge — stage-5

Re-judge scores: 3/3.5/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: The rear-ell gambrel junction still fragments into fin-like planes behind the main block, unlike the now-clean main gambrel.
footprintProblem: one-of-several

Justification: Massing 3: main side-gambrel is now clean and continuous, steep lower slopes descending to first-floor level front/rear with a shallow upper slope per Section 7, fixing the stage-3 facade fins, but the rear ell's gambrel still intersects in fragmented fin-like planes and the ell hierarchy muddles behind the main block. Openings 3.5: five-bay south facade restored — centre 6-panel door, 5-light transom strip, stone slab, two sash each side — with side windows and shed dormers with paired casements flush in the lower slope; 8/12 versus 6/9/9/6 sash distinctions do not read at this scale. Features 3.5: centre and exterior stone chimneys, stone/granite foundation, ell board doors, slope dormers and bulkhead are present/coded, though the engraved 'S.C. 1785' plaque renders as an over-literal white rectangle and dormer cheeks still spike. Materials 3.5: pale clapboard, dark asphalt gambrel, stone chimneys/foundation and coded wide-weatherboard north wall differentiate well, with splayed lintels only as trim. Footprint 3: dwelling chosen by cluster layout (131.9 m2, N-S extent fits main+rear ell) among seven contributing buildings, identity by layout and provisional; one-of-several with six outbuildings unmodelled.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Six contributing outbuildings remain unmodelled and the dwelling identity rests on polygon-cluster layout alone.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash verified identical to rounds/stage-7.gltf. Massing 3.5: the stage-7 fix succeeds — the rear-ell gambrel now meets the main block along a valley line behind the clean main side-gambrel (steep lower slopes to first-floor level front/rear, shallow upper slope per Section 7) with no fin-like planes fragmenting through the main roof, though the ell hierarchy and dormer cheeks still muddle behind the main block. Openings 3.5: five-bay south facade with centre door, transom strip, stone slab and two sash each side, side windows and shed dormers with paired casements flush in the lower slope; 8/12 versus 6/9/9/6 sash distinctions do not read at this scale. Features 3.5: centre and exterior stone chimneys, stone/granite foundation, ell board doors, slope dormers and bulkhead are present/coded, though the engraved 'S.C. 1785' plaque renders as an over-literal white rectangle. Materials 3.5: pale clapboard, dark asphalt gambrel, stone chimneys/foundation and coded wide-weatherboard north wall differentiate well, with splayed lintels only as trim and no regression from stage-5. Footprint 3: dwelling chosen by cluster layout (131.9 m2, N-S extent fits main+rear ell) among seven contributing buildings, identity by layout and provisional; one-of-several with six outbuildings unmodelled, so it stays HELD below the mean bar.
