---
nrhp_ref: '11000516'
name: White, Ai J., Duplex
state: vermont
county: Orleans
city: Newport
address: 543 Main St.
gers_id: 72777151-e41a-4d3f-a341-111d9cf4a905
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Front bays are now
  polygonal/canted with picture window, but the pediment is a huge near-black accent triangle with only
  one pediment sash rendering, cross-gable arms are deep full-height towers vs Sec.7 shallow one-bay projections,
  and side elevations are densified to regular multi-bay rhythms contradicting Sec.7's explicitly sparse
  west/east fenestration (no upper west windows beyond the cross-gable bay, east entry doors to porches).
lon: -72.21266731666667
lat: 44.93438923333334
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000516.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000516.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000516
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Front bays are
    now polygonal/canted with picture window, but the pediment is a huge near-black accent triangle with
    only one pediment sash rendering, cross-gable arms are deep full-height towers vs Sec.7 shallow one-bay
    projections, and side elevations are densified to regular multi-bay rhythms contradicting Sec.7's
    explicitly sparse west/east fenestration (no upper west windows beyond the cross-gable bay, east entry
    doors to porches).
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.5
footprint_problem: 'reassigned: NRHP point falls in unnamed neighbour e575339f; chosen named footprint
  72777151 matches nomination address 343 Main St and cruciform plan'
sculpt: sculpt.py
anchor:
  lon: -72.21266731666667
  lat: 44.93438923333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000db6e826f9a0d52c0b299e89898774640d41e40d09b0d52c0e5c814bd9d7746406eda311a9e0d52c0e02582829c774640bc7a15199d0d52c059c4b0c398774640cee8a27c9c0d52c07c9a931799774640bc38961c9c0d52c0d0cc38b297774640db6e826f9a0d52c0b299e89898774640
  bbox:
  - -72.2127748
  - 44.9343169
  - -72.212551
  - 44.9345013
publishable: false
---

# 11000516 — White, Ai J., Duplex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered with `pipeline/render_gltf_png.py` and compared with the nomination
photos. **Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- 2.5-story wood-frame pedimented gable-front cruciform-plan Queen Anne duplex c.1897, 3x4-bay main block, 1.5-story gable rear wing, granite foundation, asphalt roof, broad overhang, molded cornice.
- Two-story bay windows on front corners: polygonal west, canted rectangular east with picture window; decorative shingle bands between floors, wide frieze/corner boards.
- Side entry porches: single-story west, two-story east with turned balusters; cross-gables east/west; chimneys north ridge and south rear. Text-PDF photos show front bays, east porch, rear wing.

## Match decision

Chosen 72777151 score42.9 name Ai J. White Duplex dist14.7m, L/cruciform footprint; rejected point-in e575339f (score90) as adjacent tenement described in nomination (east/west apartment buildings). Anchor = footprint ring vertex-mean (-72.21266731666667, 44.93438923333334), never the
NRHP point (-72.21241346499994, 44.934459838000066). Identity: reassigned-confident (named footprint; NRHP point/address 543 Main in neighbouring footprint, nomination address 343 Main).
Footprint problem: reassigned: NRHP point falls in unnamed neighbour e575339f; chosen named footprint 72777151 matches nomination address 343 Main St and cruciform plan.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.4m from 2.5-story Queen Anne duplex photos; Overture height 4.91m rejected as under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Front bays rebuilt as prisms: west polygonal (three narrow sash/floor on angled faces), east canted (side sash, paired front sash, ground picture window), shingle bands retained; centre front single ground sash, none above, pediment pair over shingled pediment triangle + frieze; cross-gable arms deepened to 1.9 m full height with face/peak sash; side elevations densified to documented bays, west entry door, rear-wing side/rear fenestration added.
Regression check: regular window/bay rhythm retained, no silhouette detail invented beyond nomination text/photos; candidate.gltf == rounds/stage-5.gltf (cmp-verified), rendered with pipeline/render_gltf_png.py. Quality verdict remains PENDING independent re-judge; no self-score.
