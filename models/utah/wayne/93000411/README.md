---
nrhp_ref: 93000411
name: Torrey Log Church--Schoolhouse
state: utah
county: wayne
city: Torrey
address: Approximately 49 E. Main St.
gers_id: 95b1bcc2-d7bb-4bf8-ad0d-9583896fb825
overture_version: 3
status: finished
lon: -111.42008572
lat: 38.299301879999994
eave_height_m: 3.2
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000411.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000411.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000411
anchor:
  lon: -111.42008572
  lat: 38.299301879999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006e77c542e3da5bc018135102512643401b796a3fe3da5bc00e2f88484d2643409e2facd1e1da5bc0612de34b4d264340bc8d72d5e1da5bc06b11ac05512643406e77c542e3da5bc01813510251264340
  bbox:
  - -111.4201209
  - 38.2992335
  - -111.4200329
  - 38.2993476
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
footprint_problem: none
---

# 93000411 — Torrey Log Church--Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Torrey Log Church--Schoolhouse (c.1898, moved 1991), ~49 E Main, Torrey. Section 7 + Photos pp.1-2 viewed. Sawn-log 37x21ft single room, half-dovetail corners, entrance centered narrow south elevation (pair doors historic), 3 evenly spaced 6/6 windows east+west with hybrid lintel/pediment heads, no north openings, tall steep hip roof flared eaves wood shingles, square plank bell tower above south entry bell visible, truncated hip tower cap flared eaves.

## Match decision

Top candidate score 53.6 (>=34, margin 53.6), name exact sim 1.00, 11.4m, 96m2 7.7x12.6m N-S rectangle converging 37x21ft rotated plan.
Anchor = footprint ring vertex-mean (-111.42008572, 38.299301879999994), never the NRHP
point [-111.42021115699998, 38.29918412500007]. Footprint 95.7 m2, dist 11.4 m,
score 53.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Torrey Log Church-Schoolhouse'.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 3.2 m, total 7.6 m. Eave 3.2/hip top 6.0, tower cap 7.6m photo; Overture 3.54m approx. eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (HELD judge round, largest discrepancy first): Bell tower rebuilt narrow/tall (1.15 m square plank shaft) with open bell stage, visible bell and flared pyramid cap over south entry; hybrid lintel/pediment heads on side windows, half-dovetail corner blocks, dark log walls with chinking (clapboard removed), eave overhang reduced. Regression/detail: 3 windows E/W, blank north, centred south entry retained. Saved `rounds/stage-5.gltf` = candidate; rendered and viewed. Pending independent re-judge (stage-6 gate); quality scores in JUDGE.md are the stage-3 scores, not updated.

## Judge reviews

# Judge review — 93000411 Torrey Log Church--Schoolhouse (Utah, wayne)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 4/5
- Openings/bays: 4/5
- Features: 2/5
- Materials/color: 3/5
- Footprint-fit: 4/5

Final scores: 4/4/2/3/4 = 3.40
Verdict: HELD
Largest discrepancy: The square plank bell tower is a solid wide box with a pyramid cap and no bell opening or visible bell, whereas the photo shows a narrow tall tower with open bell stage above the south entry — the building's identity feature fails.
footprintProblem: none

## Critique

- Steep tall hip roof with flared eaves over a single-room log block is broadly right, though eaves overhang excessively and the roof mass dwarfs the walls vs photo.
- Openings are correct in count/placement: centred south pair-door entry, three 6/6 windows east and west, blank north wall; hybrid lintel/pediment heads are missing and windows render as X-braced rectangles.
- Log bands help, but clapboard texture and pale tan colour do not read as sawn logs with half-dovetail corners; foundation is a dark slab.

## Fix instructions (next round)

- Rebuild tower narrower/taller in plank siding with open bell stage, visible bell and truncated-hip flared cap, centred over the south entry as photographed.
- Add hybrid lintel/pediment window heads, half-dovetail corner detail, darker log material, and reduce eave overhang to photo proportion.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model), UT-4 HELD tranche. Rendered `candidate.gltf` (verified identical to `rounds/stage-5.gltf`) and `rounds/stage-3.gltf` from two azimuths with a z-buffer renderer, and compared against the cache-ut4 nomination Section 7 text/photos, the building README, and the prior JUDGE.md above. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Categories: massing/roof, openings/bays, features, materials/color, footprint-fit.

Re-judge scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Bell-tower cap is a shallow pyramid and the shaft is log-banded, where the photo shows a steep truncated-hip cap with flared eaves over a square plank tower; side windows are tall with arched heads rather than 6/6 with hybrid lintel/pediment heads.
footprintProblem: none

- Narrow tower over the south entry now has an open bell stage with visible bell; steep hip roof, centred south entry, three windows east/west and blank north wall are correct in count/placement.
- Dark sawn logs with chinking and half-dovetail corner blocks read well; entry renders as full-height double glazing rather than historic pair doors.

Regression check: Stage-3 to stage-5: clear improvement (solid wide tower box and pale clapboard walls replaced, eave overhang reduced); no regression — window count/rhythm and blank north wall retained, windows stayed regular.
