---
nrhp_ref: '80000325'
name: Hoag Gristmill and Knight House Complex
state: vermont
county: Addison
city: Starksboro
address: NW of Starksboro on State Prison Hollow Rd.
gers_id: 0b5efe28-3142-4ace-b9ff-b291855a6307
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Documented 30ft6x36ft
  plan, trim/clapboard fish-scale attic band, second-floor entrance with stair, sluiceway/wheel pit and
  narrowed ridge chimney fix the stage-3 same-stone/absent-feature discrepancy; still held because fish-scale
  strips render garbled/over-complicated, sluice/wheel are crude, Knight House is excluded and identity
  is reassigned at 90.9m.
lon: -73.06720285
lat: 44.2439626
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000325
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Documented 30ft6x36ft
    plan, trim/clapboard fish-scale attic band, second-floor entrance with stair, sluiceway/wheel pit
    and narrowed ridge chimney fix the stage-3 same-stone/absent-feature discrepancy; still held because
    fish-scale strips render garbled/over-complicated, sluice/wheel are crude, Knight House is excluded
    and identity is reassigned at 90.9m.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
footprint_problem: 'complex: mill only; Knight House separate'
sculpt: sculpt.py
anchor:
  lon: -73.06720285
  lat: 44.2439626
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000858ab764d4452c0611bf164371f4640b63176c24b4452c0e4f90ca8371f4640098cf50d4c4452c08e03af963b1f46401aaf2fc84c4452c0ca91297a3b1f4640796fb1474d4452c0d69b07663b1f464073f4f8bd4d4452c00b2593533b1f464073ddefab4d4452c0e26366553a1f464020df94a84d4452c07dfa19283a1f46400858ab764d4452c0611bf164371f4640
  bbox:
  - -73.067245
  - 44.243878
  - -73.067124
  - 44.244006
publishable: false
---

# 80000325 — Hoag Gristmill and Knight House Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Hoag Gristmill: 2.5-story fieldstone random-ashlar mill 30ft6 x 36ft, second-floor entrance, wooden attic story rebuilt after 1896 fire with fish-scale shingles/clapboard upper walls (Sec.7).
- 6/6 and 8/8 sash, fixed six-pane upper windows, narrow brick ridge chimney, stone sluiceway/wheel pit.
- Knight House 1.5-story 5x4-bay with ells is separate footprint in complex, not modelled.

## Match decision

reassigned: chosen 0b5efe28 90.9m, 111.5m2 h12.7 matches documented mill footprint/height; top candidates are neighbours. Chosen 0b5efe28-3142-4ace-b9ff-b291855a6307 score 0.0, dist 90.9m,
area 111.5m2, Overture height 12.7, name None,
evidence []. Anchor = footprint ring vertex-mean
(-73.06720285, 44.2439626), never the NRHP point [-73.06833481199999, 44.24368549900004].
Footprint problem: complex: mill only; Knight House separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 10.6m from 2.5 stories; Overture height 12.7m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 3.0,
openings_bays 3.0, features 2.5, materials_color 3.0,
footprint_fit 2.5). Identity: reassigned (score 0.0, dist 90.9m, footprint/height converge).
Largest discrepancy: 13.4x8.3m block vs documented 30ft6x36ft mill; wooden fish-scale/clapboard attic story is only a same-stone band, second-floor entrance, sluiceway/wheel pit and narrow ridge chimney are weak/absent, Knight House excluded; identity reassigned at 90.9m.

Stage-5 changes, addressing that discrepancy first: Mill resized to the documented 30 ft 6 in x 36 ft plan; wooden attic story now reads as a trim/clapboard band with fish-scale course strips instead of same-stone; entrance moved to the second floor with an exterior stair; stone sluiceway channel and wheel pit with wheel added; chimney narrowed on the ridge. Knight House remains excluded; identity reassigned at 90.9 m as flagged.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
