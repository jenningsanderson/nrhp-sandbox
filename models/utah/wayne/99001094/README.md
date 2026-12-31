---
nrhp_ref: 99001094
name: Behunin, Elijah Cutler, Cabin
state: utah
county: wayne
city: Torrey
address: UT 24, 1.5 mi. SE of tip of Horse Mesa
gers_id: 0a5ea25d-4bd2-4f5e-900e-7772c2ced6a4
overture_version: 1
status: held
lon: -111.17061673999999
lat: 38.282184799999996
eave_height_m: 2.45
total_height_m: 3.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001094
anchor:
  lon: -111.17061673999999
  lat: 38.282184799999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000093d5becaebca5bc0cc0de1f31e24434004edc49bebca5bc00f5fcbd01d244340c317dcc5eaca5bc05cb45b261e2443401d6041f5eaca5bc01a6371491f24434093d5becaebca5bc0cc0de1f31e244340
  bbox:
  - -111.1706416
  - 38.2821599
  - -111.1705794
  - 38.2822048
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 99001094 — Behunin, Elijah Cutler, Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Elijah Cutler Behunin Cabin (1883-84), Capitol Reef UT-24. Section 7 + Photos pp.1,3 viewed. Single-story rectangular ~13x16.5ft coursed sandstone thick wash, low-pitched gable roof wood poles/sheathing/bentonite, low sandstone chimney east elevation, entry centered north wood lintel/frame/door, single window east of entry shutter, small west gable opening, dirt floor.

## Match decision

Top candidate point-in score 106.2, name 'Behunin Cabin' sim 0.65, 18.2m2 5.4x5.0m converging 13x16.5ft. Only candidate.
Anchor = footprint ring vertex-mean (-111.17061673999999, 38.282184799999996), never the NRHP
point [-111.17061369799995, 38.28216425000005]. Footprint 18.2 m2, dist 0.0 m,
score 106.2, sources ['OpenStreetMap'], name 'Behunin Cabin'.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 2.5 m, total 3.6 m. Eave 2.5/ridge 3.6m photo + plan; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (HELD judge round, largest discrepancy first): Invented south window deleted; documented openings only (centred north entry, shuttered window east of entry with wood lintels/shutter, small west gable opening); roof lowered to low pitch (eave 2.45/ridge 3.15 m); east chimney rebuilt low/tight in sandstone; coursed-stone bands strengthened. Regression/detail: footprint-fit strength retained. Saved `rounds/stage-5.gltf` = candidate; rendered and viewed. Pending independent re-judge (stage-6 gate); quality scores in JUDGE.md are the stage-3 scores, not updated.

## Judge reviews

# Judge review — 99001094 Behunin, Elijah Cutler, Cabin (Utah, wayne)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint-fit: 4/5

Final scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: An invented south window (and oversized east chimney slab) contradict the sparse documented openings: centred north entry, single shuttered window east of entry, small west gable opening only.
footprintProblem: none

## Critique

- Footprint fit is the model's strength (18.2 m2 trace vs 13x16.5 ft cabin), but ridge 3.6 m over eave 2.5 m makes the low-pitched pole/bentonite gable roof far too steep/tall in render.
- East chimney is a tall protruding slab beyond the footprint, not the low sandstone chimney on the east elevation; shutter, wood lintel/frame detail absent.
- Stone texture is present but walls render smooth pale tan, not coursed sandstone with thick wash; roof material/colour is generic brown.

## Fix instructions (next round)

- Delete the invented south window, keep only documented openings with shutter and wood lintel, and lower roof pitch to the photo's low gable.
- Rebuild east chimney low and tight to the wall in sandstone; strengthen coursed-stone relief/colour and bentonite/pole roof tone.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model), UT-4 HELD tranche. Rendered `candidate.gltf` (verified identical to `rounds/stage-5.gltf`) and `rounds/stage-3.gltf` from two azimuths with a z-buffer renderer, and compared against the cache-ut4 nomination Section 7 text/photos, the building README, and the prior JUDGE.md above. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Categories: massing/roof, openings/bays, features, materials/color, footprint-fit.

Re-judge scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: Coursed sandstone walls render as smooth brown horizontal log-like bands — the cabin reads as a log building, not thick-washed coursed stone; east chimney is still a protruding slab and roof gable overhangs are excessive.
footprintProblem: none

- Documented openings only now: centred entry with wood lintel, shuttered window beside it, small gable opening; invented south window deleted and roof pitch lowered to the photo's low gable.
- Entry renders as double glazing; bentonite/pole roof is a flat dark plane. Footprint fit (18.2 m2 trace vs 13x16.5 ft cabin) remains the strength.

Regression check: Stage-3 to stage-5: improvement (invented window gone, pitch/chimney reduced, shutter/lintels added); horizontal banding strengthened past stone coursing into a log read — materials regression in kind, not in opening regularity.
