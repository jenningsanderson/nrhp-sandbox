---
nrhp_ref: '80000342'
name: Union Meetinghouse
state: vermont
county: Washington
city: East Montpelier
address: Center Rd.
gers_id: 60ccd562-40ed-44a7-8cb8-7c83666ac9b7
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Three-stage white
  steeple with balustrade/urns, octagonal stages, bellcast roof, spire and fish weathervane plus white
  clapboard fix the stage-3 truncated dark pyramid discrepancy with no massing regression; still held
  because the spire renders dark grey vs white in photos, side windows lean as jagged slashes, and pavilion
  doors/tympanum vent barely read.
lon: -72.5268792625
lat: 44.283223825
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000342.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000342.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000342
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Three-stage white
    steeple with balustrade/urns, octagonal stages, bellcast roof, spire and fish weathervane plus white
    clapboard fix the stage-3 truncated dark pyramid discrepancy with no massing regression; still held
    because the spire renders dark grey vs white in photos, side windows lean as jagged slashes, and pavilion
    doors/tympanum vent barely read.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: weak score but plan/distance converge, flagged
sculpt: sculpt.py
anchor:
  lon: -72.5268792625
  lat: 44.283223825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001367a08db72152c050a50b56412446401f9f909db72152c08a5b60ea42244640acd73e2ebb2152c061808ea04224464065ccb804bb2152c0278ef2823e244640c068458ab72152c027ea16cb3e24464019839895b72152c0e5982cee3f24464031694249b72152c08c95e2f43f24464049c21957b72152c0cd22145b412446401367a08db72152c050a50b5641244640
  bbox:
  - -72.5270496
  - 44.2831577
  - -72.5268119
  - 44.2832921
publishable: false
---

# 80000342 — Union Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.5, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Union Meetinghouse (Old Meeting House): 1.5-story 3x5-bay clapboarded structure, central pedimented entrance pavilion and steeple, two six-panel Christian doors, two 12/8 gallery windows above, semi-circular louvered vent in pediment tympanum (nomination description).
- Dry-laid stone foundation, blind front walls flanking pavilion, 12/12 windows sides/rear, slate roof replacing wood shingles, round louvered vent rear gable.
- Three-stage steeple: square base straddling ridges with balustrade/urns, octagonal second/third stages, octagonal bellcast roof, tapering spire, ball and fish weathervane.

## Match decision

reassigned-assumptive: nearest footprint 60ccd562 at 7.0m, plan with entrance pavilion bump matching; score 33 just below threshold. Chosen 60ccd562-40ed-44a7-8cb8-7c83666ac9b7 score 33.0, dist 7.0m,
area 246.5m2, Overture height 10.3, name None,
evidence ['dist 7.0m']. Anchor = footprint ring vertex-mean
(-72.5268792625, 44.283223825), never the NRHP point [-72.52695440599996, 44.28334995400007].
Footprint problem: weak score but plan/distance converge, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.0m/ridge 9.6m, steeple/spire to 17.6m; Overture height 10.3m excludes spire.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Steeple rebuilt as the documented three-stage white steeple: square base with balustrade deck and corner urns, two octagonal stages, bellcast roof, tapering spire, ball and fish weathervane; walls corrected to white clapboard, pedimented entrance pavilion given its semi-circular tympanum vent and entablature, paired Christian doors/gallery windows and regular side rhythm preserved. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 199754, sha256 e306c3707bb40584b54c7fd48e3117e6965bf7aa94aa87f0964cdca894c726d2.
