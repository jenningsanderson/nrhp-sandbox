---
nrhp_ref: '92000467'
name: Dewey Cottage
state: rhode-island
county: Washington
city: South Kingstown
address: 668 Matunuck Beach Rd.
gers_id: f4551af5-e848-4f8b-9235-3e11bd4614fd
overture_version: 2
status: held
lon: -71.5491452
lat: 41.37862668
eave_height_m: 9.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000467.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000467.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000467
sculpt: sculpt.py
anchor:
  lon: -71.5491452
  lat: 41.37862668
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001200000093c2610e27e351c0d540f33977b044409fb536e826e351c0065b368474b0444093382ba226e351c0adcdb51e74b04440d52df13625e351c01237024c74b044403a692b4025e351c0836275f574b0444059b3846b24e351c08995760f75b04440292fe87324e351c0dc4b1aa375b04440fac4f0c723e351c0650113b875b0444035817dcf23e351c0a67ad74576b04440dc97d82123e351c02f30d05a76b04440ee02ca4b23e351c0d4f2035779b04440765666a524e351c02dc83b2c79b04440f3d36eaa24e351c0211a828879b04440465964e025e351c063adeb6179b04440ab7d95d725e351c02d3e05c078b04440c8efc8b326e351c0934b2da578b0444069b97da026e351c0223a5f4777b0444093c2610e27e351c0d540f33977b04440
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e574a858-5cda-444c-962a-e0957080cb66
  judge_agent: 4bcad61a-8d04-457d-971c-bb39acd60337
  fix_agent: a7c96eb1-2558-4359-a943-8a0cdbe35fdd
  rejudge_agent: 9f09f331-2634-4496-96ec-9aabfb5bd689
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-big
---

# 92000467 — Dewey Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered `render.png` with `pipeline/render_gltf_png.py` and compared with
the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed. Held, ships with quality noted.**

## Evidence (nomination Section 7 read; photos viewed)

- 1898 large 3.5-story wood-shingled cross-gabled cottage/inn, 3 bays by 3 bays, L-shaped 2-story multi-gabled rear (east) wing with small back porch; wrap-around porch west elevation around southwest corner to south, bracketed posts, turned baluster rail.
- Even-butt shingles stories1-2, staggered butt story3, fish-scale/sawtooth dormers; flat-board belt courses and flared shingle courses delineate stories; west pent roof broken by shingled gable over centre door; 2/2 sash with shutters; exterior fire stair south. Photos ph-1 west facade, ph-3 south/east exterior viewed.

## Match decision

Stored candidates are east of the inn (71412302 score25.3 etc.), rejected as neighbours. Chosen f4551af5 from overture-ri-candidates.json at Admiral Dewey Inn exact location 41.378617,-71.549284, area263.7m2 bbox20x18m: main+wing+porch merged outline. Identity assumptive/merged, held. Mapillary panoramas: none within 200m.
Chosen GERS f4551af5-e848-4f8b-9235-3e11bd4614fd (Overture version 2, footprint area
263.7m2, Overture height 5.579532146453857). Anchor = footprint ring
vertex-mean (-71.5491452, 41.37862668), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 9.5m /
   total 13.0m from documented stories/form and photos.
Gaps/inference: unseen elevations follow the documented rhythm; fine
ornament is bands/blocks; lettering is plain bands, not modelled text.

## Stage-5 fix round (2026-12-31, neither sculptor nor judge)

regular 3x3 west and 3-bay south 2/2 sash grids with shutters, proud belt courses/flared breaks, fire stair given stepped stringer, rail posts/landing rail and foot post attached to south wall, corner board separating rear wing, weathered shingle base colour.
Common: long walls/openings panelized and offset proud (triangular
shards were painter-sorted single quads), explicit documented wall
baseColorFactor via stage-5 texture. `rounds/stage-5.gltf` = candidate
(hash-verified), `render.png` faces principal facade, compared with
nomination photo. Status held, publishable false, no scores; JUDGE.md
unedited. FOOTPRINTS/GERS/anchor unchanged.

## Stage-7 fix round (2026-12-31, neither sculptor, judge, nor stage-5 fixer)

roof hierarchy simplified: main ridge 13.0->12.5m primary, cross-gable narrowed (6.0->4.2m) with ridge 13.2->12.3m below main and attic window in its south face, rear-wing roofs lowered (9.2->8.7m, 8.4->7.9m), clean segmented roof planes; exterior fire stair built properly on the south wing wall -- upper landing, flight down east, mid landing, flight back west, foot steps, stepped stringers/handrails, landing rails and support posts to grade. Merged footprint remains, so held.
Common: glazing/opening planes subdivided into <=0.28m cells and offset further proud, wall panelization finer (0.6m), roof/box planes segmented, so painter-sorted renders no longer interleave wall panels through panes as shattered triangular shards; plain dark glazing and stage-5 colours kept. Verified: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Stage-9 fix round (2026-12-31, neither sculptor, judge, nor stage-5/7 fixer)

roof planes segmented finer (0.75m panels, 4 slope rows) so cross-gable/main/rear-wing valleys sort locally instead of overlapping as dark slabs; sash narrowed (west 1.15->0.95m, centre 1.7->1.35m, south 1.1->0.95m, shutters refit); pent-roof centre gable enlarged to documented scale with its own window (ph-1 shingled gable over centre door); shingle course lines as geometry on main block and rear wing plus course texture (TEXTURE shingle->clapboard, was flat), belt courses kept; porch fascia added. Rejected: staggered-butt tick marks on story 3 -- tried, read as damage spots at render scale, removed; even/staggered differentiation remains texture + belt-course level. Fire stair, porch and regular grids confirmed at stage-7 kept. Merged footprint remains, so held.
Verified: `rm candidate.gltf && uv run python sculpt.py` exit 0 from the building folder; `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Judge reviews

# JUDGE — 92000467 Dewey Cottage (independent critical judge, tranche W7)

Final scores: 3.5/2.5/3/2/2.5 = 2.7
Verdict: HELD
Largest discrepancy: The 3-by-3-bay shingled facades with belt courses do not read — walls are mostly blank tan with a few irregular dark windows and floating fire-stair treads.
footprintProblem: too-big

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores in 0.5 steps, 1-5 (massing/openings/features/materials/footprint).
Evidence: README match decision/identity flags, nomination Section 7 text and main photo(s) in cache-washington-7, and render.png viewed. Identity is provisional/assumptive where the README says so; verdict follows the score bar.

## Justification
- **Massing:** 3.5 — Large 3.5-story cross-gabled main block, lower 2-story multi-gabled rear wing and wrap-around porch match Section 7/photos ph-1 west facade and ph-3 exterior; roof planes are tangled and the wing reads as a separate house.
- **Openings:** 2.5 — Documented 3 bays by 3 bays, 2/2 sash with shutters, centre door under a shingled gable breaking the west pent roof. Render shows a single vertical window column, triangular shards and blank walls; bay rhythm is absent.
- **Features:** 3 — Wrap porch with rail, dormers and south exterior fire stair are attempted; fire stair is floating treads with no stringer/rail, pent-roof gable and bracketed posts/turned balusters do not read.
- **Materials:** 2 — Even-butt shingles stories 1-2, staggered butt story 3, fish-scale/sawtooth dormers, flat-board belt courses and flared shingle courses (Section 7) render as uniform tan with faint bands only.
- **Footprint:** 2.5 — README: rematch at Admiral Dewey Inn exact location, identity assumptive/merged; 263.7 m2, bbox 20x18 m merging main+wing+porch.

## Regression / detail pass
Over-complicated roof triangulation vs under-modelled regular bays. Floating stair treads are a silhouette-detail error; dormers are present but fish-scale patterning is absent.

## Concrete fixes
1. Rebuild west/south elevations as regular 3-bay grids of 2/2 sash with shutters, centre door and shingled pent-roof gable.
2. Add readable belt courses/flared shingle breaks per story and differentiate shingle patterns (even/staggered/fish-scale) by tone/texture.
3. Give the fire stair stringers, landing and rail attached to the south wall; simplify cross-gable roof planes to clean intersections.
4. Separate porch/wing volumes visually from the main block so the merged footprint does not inflate the house.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3/2.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: The merged main+wing+porch footprint and tangled oversize cross-gable roof still overwhelm the now-legible 3x3 shingled facades.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: large 3.5-story cross-gabled block, rear wing and wrap-around porch match Section 7/photo ph-1, but roof planes remain tangled and wing separation is weak. Openings 3.5: regular west 3-bay grid and south sash with shutters now read over the porch, centre pent-roof gable present; glazing is shattered. Features 3: porch posts/rail and belt-course breaks landed, fire stair is only a small green token at the south edge with stringer/rail barely legible, dormer patterning absent. Materials 2.5: weathered shingle tone plus pale belt courses, but even/staggered/fish-scale shingle differentiation is absent. Footprint 2.5: assumptive merged 263.7 m2 outline. Regression vs stage-3: grids/belt courses fixed, roof over-complication persists.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/2.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: The merged main+wing+porch footprint and still-oversize overlapping cross-gable roof planes overwhelm the legible shingled facades.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-7.gltf. Massing 3.5: 3.5-story cross-gabled main block, lower rear wing and wrap-around porch match Section 7/photos ph-1/ph-3 and the cross-gable/rear roofs are subordinate in height, but roof planes still overlap as large dark slabs. Openings 3.5: regular west/south sash grids with shutters and centre door read; glazing shards are gone, though windows are over-wide and the pent-roof centre gable is token. Features 3.5: porch posts/rail, belt courses and a proper switchback exterior fire stair with landings, stringers, rails and posts to grade on the south wing now read. Materials 2.5: weathered shingle tone and belt courses, but even/staggered/fish-scale shingle differentiation is absent. Footprint 2.5: assumptive merged 263.7 m2 main+wing+porch outline. Regression vs stage-5: fire-stair token and shard glazing fixed, roof hierarchy improved but not clean.

## Independent re-judge — stage-9
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.2
Verdict: HELD
Largest discrepancy: The merged main+wing+porch footprint and oversize cross-gable roof still overwhelm the legible shingled facades, and the rear elevation is blank.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-9.gltf (bf105ed8). Own renders az270 (west)/az0 (south+fire stair)/az180 (rear) vs photos ph-1/ph-3/Section 7. Massing 3.5: 3.5-story cross-gabled block, lower rear wing, wrap porch; finer roof segmentation ends the stage-7 dark overlapping slabs and valleys sort locally, though roof bulk remains heavy. Openings 3.5: regular west/south sash grids with shutters, narrowed sash closer to photo proportions, centre door; rear (az180) wall is blank apart from course lines. Features 3.5: pent-roof centre gable enlarged to documented scale with its own window, porch posts/rail/fascia, belt courses, switchback fire stair with landings/stringers/rails preserved. Materials 3: weathered shingle tone with geometric course lines and belt/flared breaks; even/staggered/fish-scale differentiation still absent (tick-mark rejection was right — they read as damage), courses dashed-regular. Footprint 2.5: assumptive merged 263.7 m2 main+wing+porch outline — identity/footprint cap. Regression vs stage-7: roof slabs, over-wide sash and token pent gable fixed; no shard glazing, bay rhythm intact.
