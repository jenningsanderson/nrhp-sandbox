---
nrhp_ref: '92000993'
name: Sweeney, J. S., Store, Barn, Livery and Hall
state: vermont
county: Orleans
city: Charleston
address: Jct. of VT 105 and Town Hwy. 3 (Main St.)
gers_id: 1158864e-1e72-4db9-9b8f-ce50b22049ec
status: held
held_reason: "below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Barn, livery and\
  \ hall \u2014 three of the four named resources \u2014 remain unmodelled (explicit partial), so the\
  \ complex composition in the photos (store + 60x27 ft bank barn with hip cupola four feet away + livery/hall)\
  \ is still absent; within the store, upper front is three windows with no left-of-centre doorway, side\
  \ walls are three bays per floor vs four second-floor windows each side, and the third display window\
  \ by the apartment door is missing."
lon: -71.98981839999999
lat: 44.837708
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000993.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000993.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000993
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: "below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Barn, livery\
    \ and hall \u2014 three of the four named resources \u2014 remain unmodelled (explicit partial), so\
    \ the complex composition in the photos (store + 60x27 ft bank barn with hip cupola four feet away\
    \ + livery/hall) is still absent; within the store, upper front is three windows with no left-of-centre\
    \ doorway, side walls are three bays per floor vs four second-floor windows each side, and the third\
    \ display window by the apartment door is missing."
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
footprint_problem: 'complex partial: footprint is store + rear/east additions (21x12.5m vs documented
  store 30x49ft); barn/livery/hall are separate masses (2bd3ece5 candidate) and not modelled'
sculpt: sculpt.py
anchor:
  lon: -71.98981839999999
  lat: 44.837708
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000002a150aa58ff51c0a5c97b8b3d6b46404ea8f11c5bff51c058607e5d3c6b46404fdc3bb459ff51c055cf937c366b464003d59a4157ff51c0a23891aa376b464002a150aa58ff51c0a5c97b8b3d6b4640
  bbox:
  - -71.9899361
  - 44.8376003
  - -71.9897007
  - 44.8378157
publishable: false
---

# 92000993 — Sweeney, J. S., Store, Barn, Livery and Hall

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

- Sweeney Store 2.5-story gable-front wood-frame clapboard, c.30x49ft, fieldstone/concrete foundation, asphalt gable roof, plain raking cornice, faces north to VT 105.
- Two-story recessed front porch with monumental paneled Doric posts/pilasters, extended one bay c.1915; central doorway flanked by large eight-paned display windows, apartment door east.
- East 2-story shed addition with second-floor porch, rear shed additions adding 16ft; barn 60x27ft with hip cupola four feet away, livery/hall separate. Photos front store+barn, rear additions.

## Match decision

Chosen 1158864e score54.5 name-sim 0.89 dist7.9m; rejected 2bd3ece5 (31m) as barn/livery mass. Anchor = footprint ring vertex-mean (-71.98981839999999, 44.837708), never the
NRHP point (-71.98967299499998, 44.83779821100006). Identity: confident (name match, 7.9m).
Footprint problem: complex partial: footprint is store + rear/east additions (21x12.5m vs documented store 30x49ft); barn/livery/hall are separate masses (2bd3ece5 candidate) and not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.6m from 2.5-story gable-front store photos; Overture height 10.4m corroborates.
5. Stage-5 fix (independent judge held stage 3; largest discrepancy in `JUDGE.md`): clapboard lightened from dark tan-brown, porch posts rebuilt as paneled Doric posts with bases/capitals at each level plus lower/upper valances, eight-paned display-window muntin grids and apartment door added, and the east/rear shed additions fenestrated (windows both floors, rear door). **Partial complex, explicit:** only the store is modelled; barn, livery and hall are separate masses outside this footprint and remain unmodelled.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
