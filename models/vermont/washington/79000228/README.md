---
nrhp_ref: '79000228'
name: Colby Mansion
state: vermont
county: Washington
city: Waterbury
address: N of Waterbury on VT 100
gers_id: 07f1f327-5c78-45ba-82be-422f8b842479
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Nearly cubical plan,
  shallow hip roof with apex chimney, projecting entry bay with pediment, columned porch, semi-hexagonal
  side bays, quoins and dark clapboard fix the stage-3 elongated-tan-block discrepancy with no regression;
  still held because the footprint is elongated vs the cubical description (model sits inside it), quoins
  are chunky cream blocks, and bracketed cornice/porch detail is plain.
lon: -72.742769875
lat: 44.34968979999999
eave_height_m: 7.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000228.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000228.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000228
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Nearly cubical
    plan, shallow hip roof with apex chimney, projecting entry bay with pediment, columned porch, semi-hexagonal
    side bays, quoins and dark clapboard fix the stage-3 elongated-tan-block discrepancy with no regression;
    still held because the footprint is elongated vs the cubical description (model sits inside it), quoins
    are chunky cream blocks, and bracketed cornice/porch detail is plain.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: footprint 19.6x11m elongated vs cubical description; modelled full footprint, flagged
sculpt: sculpt.py
anchor:
  lon: -72.742769875
  lat: 44.34968979999999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cb54771b8a2f52c0c4c661d5c52c464047e350bf8b2f52c0d7231e9ac32c46406dc5a3f9882f52c0e5f7ec6fbf2c4640bb963556872f52c0d29a30abc12c4640cb54771b8a2f52c0c4c661d5c52c4640
  bbox:
  - -72.7429045
  - 44.3495922
  - -72.7426353
  - 44.3497874
publishable: false
---

# 79000228 — Colby Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.3, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Colby Mansion: large nearly cubical frame house, clapboard, two stories on stone foundation covered in pressed metal, three bays front, two deep, shallow hipped slate roof pierced at apex by single chimney (nomination description).
- Central entrance one-story one-bay porch, turned balusters, fluted square posts, bracketed cornice; projecting second-story bay above entry with pedimented gable; semi-hexagonal one-story bay windows on side facades.
- Lavish Victorian applied detail, bracketed main cornice, wooden quoins, 1/1 windows with segmental-arch caps.

## Match decision

confident (point-in-footprint, score 90). Chosen 07f1f327-5c78-45ba-82be-422f8b842479 score 90.0, dist 0.0m,
area 214.7m2, Overture height 5.853057861328125, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.742769875, 44.34968979999999), never the NRHP point [-72.74266741999998, 44.34966529800005].
Footprint problem: footprint 19.6x11m elongated vs cubical description; modelled full footprint, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/hip top 9.6m; Overture height 5.9m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Plan corrected from elongated block to the documented nearly cubical house with shallow hipped roof and apex chimney; projecting second-story entry bay with pedimented gable, one-bay entrance porch with fluted posts/rail/bracketed cornice, semi-hexagonal side bays with windows, wooden quoins and bracketed main cornice added; walls corrected to dark clapboard. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 247215, sha256 a74a9e58440ff2fad39cbc30b482f0992e6af830624ec9eeabe225db3ee5fe97.
