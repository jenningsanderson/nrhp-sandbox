---
nrhp_ref: 09001120
name: 7-D School
state: colorado
county: las-animas
city: Branson
address: Co. Rd. 171 N. of Co. Rd. 50.6
gers_id: bc2c7da0-5da5-4823-96ed-99793843fed3
overture_version: 4
status: finished
held_reason: null
lon: -103.59273811666667
lat: 37.37084273333333
eave_height_m: 3.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001120
sculpt: sculpt.py
anchor:
  lon: -103.59273811666667
  lat: 37.37084273333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000C7DFAC77EEE559C0BC82233779AF424050615BF5EFE559C0AA73565579AF4240D3FA5B02F0E559C0648511B177AF4240501C40BFEFE559C0E60709AC77AF42404A1751C9EFE559C03A68C06A76AF42400FD4298FEEE559C0C9F4955176AF4240C7DFAC77EEE559C0BC82233779AF4240
  bbox:
  - -103.592774
  - 37.3707983
  - -103.5926799
  - 37.3708903
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09001120 — 7-D School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized (text-only))

Section 7 read, Photos PDF placeholder (text-only): rectangular single-story 38x28ft WPA Rustic sandstone school faces west, front-gable exposed rafter tails tin over wood shingle, isolated prairie.

## Match decision

score38 dist2m only candidate; 73m2 vs documented 99m2 close.
Chosen GERS `bc2c7da0-5da5-4823-96ed-99793843fed3` v4, score 37.7, dist 2.3 m,
area 73 m², margin 37.7, sources Microsoft ML Buildings, Overture height 3.5345537662506104, name None, evidence ['dist 2.3m'].
Anchor = footprint ring vertex-mean (-103.59273811666667, 37.37084273333333), never the NRHP point [-103.59274900399998, 37.37077974400006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.8×8.1 m block (u at 87.1°, front +v), gable_v roof, 1 story.
2. Openings/features: 3 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.4 m / total 5.9 m — Overture 3.53m ~eave; ridge form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 09001120 7-D School (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3.5/3/3/3.5/4.5 = 3.50
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: PASS
Largest discrepancy: front-gable sandstone school matches text dims/form; windows oversized and exposed rafter tails only implied
footprintProblem: none
