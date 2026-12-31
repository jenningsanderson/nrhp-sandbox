---
nrhp_ref: '98001151'
name: Jenne, L.P., Block
state: vermont
county: Orleans
city: Derby
address: Jct. of VT 105 (Main St.) and West St.
gers_id: f0e0ae6e-9d4e-4ca2-b771-afeaed844e13
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Rear addition is
  lower/narrower than stage 3 but still a 7.0x12.6 m block flush with neither main-block wall (Section
  7: south wall flush), its eight-sash shed dormer is an evenly spaced protruding box vs three pairs flanked
  by singles, the left tripartite window overlaps the left front doorway, upper front is four windows
  with no central door vs three left + door + two right, both side walls are regularised to 4x2 vs the
  documented asymmetric north/south rhythms, and the new breezeway/fire escape are an open canopy and
  floating stair on the east face vs the enclosed windowed breezeway at the southwest corner and west-end
  ladder/fire escape.'
lon: -72.1342503
lat: 44.94723283333334
eave_height_m: 7.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001151.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001151.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001151
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Rear addition
    is lower/narrower than stage 3 but still a 7.0x12.6 m block flush with neither main-block wall (Section
    7: south wall flush), its eight-sash shed dormer is an evenly spaced protruding box vs three pairs
    flanked by singles, the left tripartite window overlaps the left front doorway, upper front is four
    windows with no central door vs three left + door + two right, both side walls are regularised to
    4x2 vs the documented asymmetric north/south rhythms, and the new breezeway/fire escape are an open
    canopy and floating stair on the east face vs the enclosed windowed breezeway at the southwest corner
    and west-end ladder/fire escape.'
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: 'complex: footprint merges main block (42.5x37.5ft incl. porch) and rear 2.5-story
  addition; razed barn/one-story section not modelled'
sculpt: sculpt.py
anchor:
  lon: -72.1342503
  lat: 44.94723283333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c948ac7b9a0852c0512745d03d7946401f1494a2950852c070bcf1a43b794640bac4ecc0940852c06ec4ee963f794640ee72b625970852c08c7b3da9407946404dee1c6f970852c00f60915f3f794640c3746be3990852c0d313967840794640c948ac7b9a0852c0512745d03d794640
  bbox:
  - -72.1344289
  - 44.9471327
  - -72.1340792
  - 44.9472858
publishable: false
---

# 98001151 — Jenne, L.P., Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (fix round after the independent
judge held stage 3 — see `JUDGE.md`). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and byte-identical
`candidate.gltf`/`rounds/stage-5.gltf` on 2026-12-30. Rendered to
`render.png` with `pipeline/render_gltf_png.py`. **Sculptor fix only —
awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- Original 2.5-story 6x4-bay gable-front wood-frame clapboard block 42.5x37.5ft incl. recessed two-story front porch, stone/concrete foundation, asphalt/corrugated roof, plain raking cornice, facing east Main St.
- Recessed porch five posts each level, boxed capitals/bases, square balusters upper, plain valance lower; two front doorways, tripartite windows, 2/2 sash flat surrounds, two gable windows.
- Rear 2.5-story gable addition lower/narrower with shed dormer of eight 1/1 sash, breezeway, fire escape; gambrel barn razed 1995. Photos front/north, east/south with addition.

## Match decision

Chosen f0e0ae6e score41.7 name L. P. Jenne Block dist16.6m; rejected nearer 91b2f048 (6.6m) as Derby House Hotel, claimed by 98001150, duplicate claim resolved. Anchor = footprint ring vertex-mean (-72.1342503, 44.94723283333334), never the
NRHP point (-72.13403107899995, 44.94739889900006). Identity: confident (name match, 16.6m; Derby House footprint rejected here).
Footprint problem: complex: footprint merges main block (42.5x37.5ft incl. porch) and rear 2.5-story addition; razed barn/one-story section not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 11.4m from 2.5-story gable-front block photos; Overture height 4.26m rejected as under-read.
5. Stage-5 fix (independent judge held stage 3; largest discrepancy in `JUDGE.md`): rear addition shrunk lower/narrower than the main block (7.0 m wide, eave 5.6 m) with a shed dormer of eight individual 1/1 sash, porch posts given boxed bases/capitals per level with plain lower valance and denser square balusters above, side rhythm changed to four bays, tripartite front windows subdivided, and breezeway link plus fire-escape platform/stair added on the addition. Remaining gaps: raking-cornice returns simplified; razed barn/one-story section not modelled.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
