---
nrhp_ref: '75000145'
name: Central Vermont Railway Depot
state: vermont
county: Washington
city: Northfield
address: W end of Depot Sq.
gers_id: 88a22d7a-1bb4-405a-9d90-a8b3f4e36e02
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; True gable roof
  with deep overhang/rafter tails, stick-style sunburst gable infill, enlarged trackside bay and post-supported
  canopies fix the stage-3 hip-roof discrepancy, brick now reads red with no regression; still held because
  identity/footprint are assumptive and oversize vs documented 50x49ft, the trackside canopy/bay glazing
  reads as a thin slab with jagged M-shaped panes, and spool-work is a plain disc.
lon: -72.6576424
lat: 44.14877858333333
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000145
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; True gable roof
    with deep overhang/rafter tails, stick-style sunburst gable infill, enlarged trackside bay and post-supported
    canopies fix the stage-3 hip-roof discrepancy, brick now reads red with no regression; still held
    because identity/footprint are assumptive and oversize vs documented 50x49ft, the trackside canopy/bay
    glazing reads as a thin slab with jagged M-shaped panes, and spool-work is a plain disc.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: weak score; size/plan convergence, flagged assumptive
sculpt: sculpt.py
anchor:
  lon: -72.6576424
  lat: 44.14877858333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003681d888162a52c03d9d2b4a0913464031236184152a52c0f61e78c60813464013550960142a52c0054aaf720d1346402f1a8dd7172a52c0526bf5300f134640828879fb182a52c04240be840a1346409b159ba0172a52c0549742d6091346403681d888162a52c03d9d2b4a09134640
  bbox:
  - -72.6577748
  - 44.1487053
  - -72.6574936
  - 44.1489011
publishable: false
---

# 75000145 — Central Vermont Railway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.7, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Central Vermont Railway Depot: square plan 50x49ft, two stories, common-bond brick on cut stone foundation, medium-pitch gable roof overhanging c.4ft with ornamental rafter tails (nomination description).
- East front 5 bays, centre entrance with transom/sidelights under gabled canopy on wood outriggers, three-part window above, stick-style gable infill with spool-work sunburst; side elevations 4 bays.
- West trackside projecting bay window, canopy on six outriggers, loading doors near corners; cut stone sills/lintels, 12/4 ground and 6/1 upper sash.

## Match decision

reassigned by documented size: 88a22d7a (301m2, 18x16.7m) at 22.4m matches 50x49ft depot; 49m2 nearest candidate rejected as too small, named police dept rejected. Chosen 88a22d7a-1bb4-405a-9d90-a8b3f4e36e02 score 17.6, dist 22.4m,
area 301.1m2, Overture height 6.521191596984863, name None,
evidence ['dist 22.4m']. Anchor = footprint ring vertex-mean
(-72.6576424, 44.14877858333333), never the NRHP point [-72.65799945799995, 44.14863890700008].
Footprint problem: weak score; size/plan convergence, flagged assumptive.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 10.6m from 2 stories; Overture height 6.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Roof rebuilt as a true medium-pitch gable with the documented c.4ft overhang and rafter-tail brackets along both eaves; stick-style gable infill with spool-work sunburst discs added to both gable ends; trackside bay window enlarged with three front windows, side windows and a post-supported canopy, entrance canopy gabled on outrigger brackets/posts, loading doors and the three-part upper window added, keeping the regular 5-bay front / 4-bay side rhythm. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 350369, sha256 21f8ec194aa0746df2c0d6d69e7ffa83e46a7f27f5a76c6500fac4e3fac07ab1.
