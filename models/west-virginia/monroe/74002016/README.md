---
nrhp_ref: '74002016'
name: Rehoboth Church
state: west-virginia
county: monroe
city: Union
address: 2 mi. E of Union off WV 3
gers_id: 4708fa77-3889-4ef9-867d-4a1a8892e348
overture_version: 4
status: finished
held_reason: null
lon: -80.50656784444443
lat: 37.59014564444445
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74002016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74002016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74002016
anchor:
  lon: -80.50656784444443
  lat: 37.59014564444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b02d4d5b6d2054c096cbeb2d8acb4240278f5d586d2054c01acae42f88cb4240d5c7e8256b2054c0ea45483888cb424034e72a276b2054c061d2ce1f89cb4240a1a3552d692054c09c8e5b2789cb424089618731692054c024aeade98bcb42401c8bb7df6b2054c02ab39cdf8bcb42405e4c33dd6b2054c0a708cb338acb4240b02d4d5b6d2054c096cbeb2d8acb4240
  bbox:
  - -80.5066746
  - 37.5900936
  - -80.5064195
  - 37.5902073
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74002016 — Rehoboth Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Section7: 1786 log church, interior 21x30ft, walls 13 logs to eaves, only door middle south 40x65in, one small window + larger 3ft square north window, gallery 3 sides, protective shed roof over entire structure (not touching, hand-riven oak boards). Footprint 199m2 L merged church+shed trace - flag merged; model log church under larger protective shed roof on posts.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/74002016-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 34.5, dist 5.5m, area 199.9m2, name None, evidence ['dist 5.5m']; flag: merged protective-shed footprint.
Anchor = footprint ring vertex-mean (-80.50656784444443, 37.59014564444445), never the NRHP point [-80.50639464399995, 37.59024973900006].
Footprint 199.9 m2, dist 5.5 m, score 34.5, sources ['Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (clapboard), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 3.8 m, total 6.8 m. 13 logs ~3.8m eave; shed roof above.
No Mapillary used. No self-judge; held pending independent judge.

## Judge reviews

# Independent Judge — 74002016 Rehoboth Church

Independent judge (did not sculpt). Reviewed README evidence, render.png, sculpt.py and cache-wv8 specs.
Rubric: Massing / Openings / Features / Materials / Footprint, each /5. Pass: mean >= 3.5, no score < 3, footprint >= 3.

Log church under larger non-touching protective shed roof is the defining feature and reads clearly; sparse openings match text; footprint merges church+shed trace.

Final scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: protective shed carried on corner posts only and log-wall texture generic; single door/small windows only partly legible
footprintProblem: merged
