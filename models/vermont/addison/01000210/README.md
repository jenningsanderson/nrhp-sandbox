---
nrhp_ref: '01000210'
name: First Congregational Church
state: vermont
county: Addison
city: Orwell
address: 464 Main St.
gers_id: 1493e2f9-ef3b-4350-bb10-954cd61ff180
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brick palette,
  four tall arched side windows, pediment/entablature and clock stage now read. Remaining: distyle-in-antis
  columns are thin and recessed portico depth is shallow, Ionic belfry is a plain box with teal arch slabs,
  octagonal copper dome reads as a teal cylinder/cone with no consoles/weathervane, and chimneys are cream
  sticks rather than brick. No regression.'
lon: -73.3007348
lat: 43.804203900000005
eave_height_m: 7.4
total_height_m: 17.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000210
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brick palette,
    four tall arched side windows, pediment/entablature and clock stage now read. Remaining: distyle-in-antis
    columns are thin and recessed portico depth is shallow, Ionic belfry is a plain box with teal arch
    slabs, octagonal copper dome reads as a teal cylinder/cone with no consoles/weathervane, and chimneys
    are cream sticks rather than brick. No regression.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 3
footprint_problem: none; footprint rectangle is church incl. portico zone
sculpt: sculpt.py
anchor:
  lon: -73.3007348
  lat: 43.804203900000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000081abe1c73d5352c0d7ab23a2f3e645405c98e02f415352c0e930ba17f3e64540f1b677b2405352c0f82466acece6454016ca784a3d5352c0e69fcf36ede6454081abe1c73d5352c0d7ab23a2f3e64540
  bbox:
  - -73.3008537
  - 43.8040977
  - -73.3006159
  - 43.8043101
publishable: false
---

# 01000210 — First Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- 1842 Greek Revival brick church, 4x3-bay rectangle, distyle-in-antis front with two fluted Doric columns, large pediment, full Tuscan entablature, marble-capped pilasters (Sec.7).
- Slate low-pitch gable roof, high rubble stone basement, four tall stained-glass windows each side in recessed wells with marble lintels.
- Two-stage belfry set back from gable: clock stage, Ionic-column stage with louvered openings, consoles to octagonal copper dome and arrow weathervane; four brick chimneys.

## Match decision

confident (named First Congregational Church, score 37.8, 27.2m). Chosen 1493e2f9-ef3b-4350-bb10-954cd61ff180 score 37.8, dist 27.2m,
area 368.4m2, Overture height 13.0, name 'First Congregational Church',
evidence ["name-sim 1.00 'First Congregational Church'"]. Anchor = footprint ring vertex-mean
(-73.3007348, 43.804203900000005), never the NRHP point [-73.30028618799997, 43.80418542900003].
Footprint problem: none; footprint rectangle is church incl. portico zone.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.4m/ridge 10.6m/belfry dome 16.5m from photos; Overture height 13.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.30/5** (massing_roof 2.5,
openings_bays 2, features 2, materials_color 2,
footprint_fit 3). Largest discrepancy: Brick Greek Revival church renders beige: distyle-in-antis portico is thin sticks under a flat pediment, four tall stained-glass side windows collapse to sparse slits, clock/Ionic belfry stages and octagonal copper dome become a squat black cylinder, and four brick chimneys are oversize black stacks, some apparently floating.

Stage-5 changes, addressing that discrepancy first: Saturated brick palette (was beige read); four tall arched stained-glass side windows widened/full-height; distyle columns thickened with deep entablature and pediment mass; tower rebuilt taller — clock disc stage, Ionic-column louvered stage with arches on four faces, octagonal copper-teal dome+spire; chimneys brick, smaller, seated on roof.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: confident (named First Congregational Church, score 37.8, 27.2m); footprint problem: none; footprint rectangle is church incl. portico zone.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 ae8e80e1ac6b3c7676af61b1eb8d2be2) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
