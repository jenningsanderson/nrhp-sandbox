---
nrhp_ref: '78000248'
name: Twing, Joshua, Gristmill
state: vermont
county: Washington
city: Barre
address: 450 N. Main St.
gers_id: b3111253-f8a4-4e8b-8a12-3c00547e92bd
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Central stair tower
  with open arched wagon way, double-leaf doors, plaque, granite quoins, cornice returns and chimney removal
  fix the stage-3 missing-tower discrepancy; five-bay brick massing reads with no regression. Still held
  because the footprint is severely merged (2547m2, mill plus non-contributing buildings, footprint fit
  2.0), quoins are chunky cream blocks, and plaque/12/8 detail is coarse.
lon: -72.512174725
lat: 44.2048286625
eave_height_m: 10.6
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000248.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000248.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000248
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Central stair
    tower with open arched wagon way, double-leaf doors, plaque, granite quoins, cornice returns and chimney
    removal fix the stage-3 missing-tower discrepancy; five-bay brick massing reads with no regression.
    Still held because the footprint is severely merged (2547m2, mill plus non-contributing buildings,
    footprint fit 2.0), quoins are chunky cream blocks, and plaque/12/8 detail is coarse.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: severely merged footprint; partition/anchor approximate, flagged for judge
sculpt: sculpt.py
anchor:
  lon: -72.512174725
  lat: 44.2048286625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000107dd2e4bd2052c0b0f2ba34341a464062307f85cc2052c072416c9f441a4640cc95e6fbce2052c07481261d401a4640744584daca2052c0ca91297a3b1a4640e498d134cd2052c043780f2b371a46401233fb3cc62052c07d1fb3582f1a4640ba0a73ccc32052c080e4e7d0331a4640920dff44c02052c09a1eb9da2f1a4640107dd2e4bd2052c0b0f2ba34341a4640
  bbox:
  - -72.5126333
  - 44.2045699
  - -72.5115902
  - 44.2052192
publishable: false
---

# 78000248 — Twing, Joshua, Gristmill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.6, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Joshua Twing Gristmill 1844: five-bay brick-veneer Greek Revival mill, asphalt gable roof, projecting wood cornice with gable returns front/rear, rock-faced granite foundation, three stories plus attic, 45x41ft (nomination description).
- Central projecting stair tower on front with open wagon way at first level, Fairbanks scale, trap door above; granite quoins, second-floor double-leaf doors, marble 1844 plaque, 12/8 window above.
- Three connected 1940s industrial buildings at right angles are non-contributing and inside merged footprint, not modelled; mill modelled at documented scale.

## Match decision

confident point-in-footprint but merged: b3111253 (2547m2) covers mill + Hill-Martin industrial buildings; mill sub-block inferred at footprint centre, flagged. Chosen b3111253-f8a4-4e8b-8a12-3c00547e92bd score 90.0, dist 0.0m,
area 2546.8m2, Overture height 10.5, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.512174725, 44.2048286625), never the NRHP point [-72.51221282299997, 44.204975846000025].
Footprint problem: severely merged footprint; partition/anchor approximate, flagged for judge.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.6m/ridge 14.2m from 3 stories + attic; Overture height 10.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Central projecting stair tower rebuilt to read on the front: wood-clad contrast block with open arched wagon way, double-leaf/trap doors, 12/8 window and marble 1844 plaque; granite quoins at all corners, projecting cornice with gable returns front/rear, undocumented chimney removed, regular five-bay rhythm preserved. Merged-footprint partition remains flagged. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 304270, sha256 f51059f3b428204eaf8f47ec842d554474d165a376faa3ffe80bc23ee46795bc.
