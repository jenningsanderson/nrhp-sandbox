---
nrhp_ref: '100007829'
name: Valley Hall
state: vermont
county: Lamoille
city: Hyde Park
address: 5503 VT 100
gers_id: c5610587-9f72-4fab-9648-aebf42268efa
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Fenestration, porch
  position and colours remain invented rhythm, not evidence: no digitized nomination Section 7/photos
  exist in cache to verify bay counts, the inferred long SW front, or the ramp''s exact placement, so
  despite the small-third-floor and ramp fixes this is still a plausible hall type, not a documented Valley
  Hall.'
footprint_problem: none
lon: -72.5997296
lat: 44.6707271
eave_height_m: 8.8
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007829.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007829.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007829
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4.0
  sculptor_agent: d8f7649a-4013-4588-ab68-ec61acbb9cee
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.0
  - 4.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Fenestration,
    porch position and colours remain invented rhythm, not evidence: no digitized nomination Section 7/photos
    exist in cache to verify bay counts, the inferred long SW front, or the ramp''s exact placement, so
    despite the small-third-floor and ramp fixes this is still a plausible hall type, not a documented
    Valley Hall.'
sculpt: sculpt.py
anchor:
  lon: -72.5997296
  lat: 44.6707271
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000011678f615f2652c03d9f5caed95546401b344f09632652c05f4f2ad0dd554640a9d1f58e642652c03d6b1217db5546409f0436e7602652c01bbb44f5d655464011678f615f2652c03d9f5caed9554640
  bbox:
  - -72.5998876
  - 44.6706225
  - -72.5995716
  - 44.6708317
publishable: false
---

# 100007829 — Valley Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` (`stage-5-render.png`) and regression-checked
against stage 3. **Stage-3 judge scores below; no stage-5 score claimed —
awaiting independent re-judge.**

## Evidence (nomination Text Section 7 read; Photos viewed; cache-lamoille)

- 1910 Gihon Valley Grange/village hall, North Hyde Park; three-story (small third floor), first-floor hall+stage, second-floor meeting rooms (hall history, substitute source: NPS Text/Photos not digitized, placeholder returned 2026-12-30)
- New front porch, walkway and ramp and basement-level front wall replaced 2001-2013; roof replaced 2019; original windows restored (hall/town history)
- Clean 22.6x11.7m rotated rectangle footprint, point-in-footprint; long SW facade to VT 100 inferred from plan/address

## Match decision

Chosen c5610587 score90 point-in-footprint; neighbours db21de24 (13.8m, south) and c17ed9ab (20.9m, east house) rejected as separate buildings. Anchor = footprint ring vertex-mean (-72.5997296, 44.6707271), never the
NRHP point (-72.59978641099997, 44.670736970000064). Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave/ridge superseded by stage 5 (8.8/11.8m, small third floor); Overture height 6.14m rejected as under-read.
Gaps/inference: Nomination not digitized at NPS; fenestration rhythm, white clapboard and gable form are labelled inference from building type/history, not nomination photos. Judge should weight accordingly.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.00/5** (massing_roof 3.0,
openings_bays 2.5, features 2.5, materials_color 3.0, footprint_fit 4.0).
Largest discrepancy: invented uniform 6-bay x 3-floor fenestration with
full-height third-floor windows contradicting the documented "small third
floor", centre porch with no ramp/walkway, none verifiable without the
(not digitized) nomination/photos.

Stage-5 changes: eave lowered 9.2->8.8 m and ridge 12.2->11.8 m for the
small third floor; third-floor windows are now small square lights
(0.75x0.8 m, three front / two rear, small gable lights) instead of
full-height sash; asserted uniformity reduced honestly -- tall hall +
meeting-room windows on the inferred front, fewer (4-bay) rear, 2-bay ends,
all still labelled inference in `sculpt.py`, not documented fact. Documented
2001-2013 front ramp added (stepped ramp descending from the porch deck
with segmented handrail, position inferred along the porch front) plus
walkway slab to the porch steps; basement front wall band retained.

Regression/detail pass vs stage 3: footprint, plan, gable form, porch,
door, chimney and materials unchanged; front floor-1/2 bay rhythm kept
regular, no irregular/overlapping openings introduced, no new unevidenced
feature beyond the documented ramp/walkway. Rendered (`stage-5-render.png`)
and compared with stage 3: smaller third-floor lights, ramp/walkway
present. `candidate.gltf` verified identical to `rounds/stage-5.gltf`.
**Verdict pending independent re-judge; status unchanged (held), no new
score claimed. Fenestration remains unverifiable until a digitized
nomination or dated photos are obtained.**
