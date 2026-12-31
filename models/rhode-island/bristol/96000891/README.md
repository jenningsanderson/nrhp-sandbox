---
nrhp_ref: '96000891'
name: O'Bannon Mill
state: rhode-island
county: Bristol
city: Barrington
address: 90 Bay Spring Ave.
gers_id: 901f0a15-e33a-4318-9f5f-6c3b461c2936
overture_version: 2
status: finished
lon: -71.34489742222223
lat: 41.74761932222222
eave_height_m: 11.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000891.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000891.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000891
sculpt: sculpt.py
anchor:
  lon: -71.34489742222223
  lat: 41.74761932222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a2f8e75814d651c0808868cfc0df4440b859bc5818d651c04b395fecbddf4440a285bafe13d651c0285a03a5b2df44406692472616d651c0944440cfb0df4440ae6186c613d651c05ba09394aadf444068e90ab611d651c08af0e5f4abdf4440e1b54b1b0ed651c0b3bc06d8a2df444072ad516a0ad651c07065e487a5df4440a2f8e75814d651c0808868cfc0df4440
  bbox:
  - -71.345236
  - 41.7471571
  - -71.3443857
  - 41.7480716
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: b3d2a3c5-90a0-4f2b-b2fe-f584a389e6e5
  judge_agent: 4272c76c-41fc-4d5d-9d88-a00f04e8da75
  fix_agent: a5b2ba24-7ff2-4707-806b-d7e78e66fd9e
  rejudge_agent: cc67e2a3-d32f-42c5-82a1-7133341164b4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000891 — O'Bannon Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate, verified
by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Match decision

Chosen 901f0a15 score37.2 dist2.8m, margin huge (next 0.0). Confident. SW additions within footprint modelled as flat-roof block; later sheds/garages simplified/flagged. Anchor = footprint ring vertex-mean (-71.34489742222223, 41.74761932222222), never the NRHP point.

## Evidence

Section 7 + Photos p.1: 345x70ft red-brick mill 7x37 bays, NW 17 bays 3-story / SE 2-story, segmental-arch 8/8 windows, piers first 7 bays, NW entrance 2nd bay from east dated 1912, low-pitch tarred gable, SW engine/boiler/bleach additions.

## Model / stages / heights

1 3-story NW + 2-story SE + SW additions massing; 2 arched bay windows all elevations, entrance/steps; 3 brick palette, cornice bands, piers, keystone band, chimney. Render vs photo: long brick block, arched rows, shallow roof read; wall texture colour not shown by PNG renderer (beige), brick in glTF texture. Eave 11.0m / total 12.4m (see sculpt.py height note).
Gaps/inference: unseen elevations follow documented rhythm; fine ornament is
bands/blocks; no Mapillary used (NPS photos sufficient).

## Stage-5 fix round (2026-12-30, after judge HELD 3.40)

Addressed judge fixes 1-4: side elevations re-bayed to 37 bays (17 three-story
NW + 20 two-story SE at 2.846m spacing, step moved u3.3->-0.05; 7-bay ends and
entrance second bay from east retained). Brick piers added on NW facade and SW
first seven bays (NE retained); SW parapet walls added (SE two bays of section
1, last two bays of section 2); cornice bands recolored brick. SW additions
split into one-story bleach/dye portion (concrete-trim, filled window panels)
and two-story engine/boiler brick portion; SW main-elevation windows suppressed
behind additions. Frame rotated -63->-61deg and plan nudged (u-48.4..56.85,
v-3.8..17.4) to compromise footprint skew without changing documented
105.3x21.2m dimensions. Additions chimney verified against SW photo
(96000891-05, small stack on additions roof) and retained smaller. Step-down
wall fenestrated. Not implemented: elevator shaft/monitor garage/loading docks
remain flagged/simplified (locations not clearly evidenced in cached photos).
Regression check vs stage-3: perfectly regular arched rhythm at corrected
count, no invented silhouette detail. `rounds/stage-5.gltf` = candidate,
rebuilt exit 0. Awaiting re-judge; front-matter status/quality unchanged.

## Judge reviews

# Judge review — 96000891 O'Bannon Mill

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos (photo 1 NW facade/NE side, SW additions/elevation
views; cache extracts 96000891-01/03/05) and the candidate render in
`judge-render.png`. Note on render provenance: the judge's own
`pipeline/render_gltf_png.py` runs for this ref (via `~/.local/bin/uv` and
via python3) timed out repeatedly under shared-CPU contention, so
`judge-render.png` is the sculptor's cache render of the identical
`candidate.gltf` (candidate = rounds/stage-3.gltf, md5 verified), viewed
by the judge; the other three tranche-C renders were produced by the
judge directly. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

Final scores: 4/3/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Side elevations have 34 bays (17+17) instead of the documented 37, so the bay rhythm is ~8% too wide
footprintProblem: none

## Per-category justification

- Massing/roof 4/5: Long brick block at documented size (105.3 x 21.2 m
  vs 345 ft 3 in x 70 ft), NW 17 bays three stories (eave 11.0 m) stepping
  down to two stories SE (eave 7.6 m), low-pitch tarred end-gable roofs
  and flat-roof SW additions all match Section 7 and photo 1; the render
  reads immediately as the mill. Deductions: SW additions are one uniform
  two-story flat block, whereas Section 7 describes two-story engine
  room/boiler house plus a one-story bleach/dye house (and later
  concrete-block/metal sheds); roof ridge is centred throughout, whereas
  the third section's ridge is documented off-centre (centred for the
  earlier five-bay width); the step-down wall between 3- and 2-story
  portions is blank in the render.
- Openings/bays 3/5: Segmental-arch windows in regular rows on all
  elevations, 7-bay ends, and NW entrance in the second bay from the east
  with steps and keystone band match Section 7/photo 1; rhythm is regular
  with no irregular-window regression. Deductions: side bays total 34
  (17 at 3.05 m + 17 at 3.14 m) against the documented 37 bays at ~10 ft,
  so spacing is visibly too wide; SW elevation shows full window rows
  where additions cover/fill them (Section 7: SW additions "almost
  completely cover the southwest elevation of the two-story section",
  bleach-house windows filled); below-grade first story on NW/NE/SE with
  light-well trenches is modelled as a full ground floor; concrete sills
  not distinguished.
- Features 3/5: Brick piers, cornice bands, entrance keystone band and
  steps present. Deductions: piers only on the NE side's first seven bays
  — Section 7 says "the facade and the first seven bays on each side
  elevation feature brick piers", so NW facade and SW side piers are
  missing; SW parapet walls (southeastern two bays of sections 1-2)
  missing; elevator shaft, monitor-roof metal garage and loading docks
  omitted (flagged/simplified — acceptable but noted); chimney on the
  additions roof is plausible for the boiler house but not clearly
  evidenced in photo 1 — verify or remove. No invented signage (window
  signs in photo 1 correctly not modelled as architecture).
- Materials/color 3.5/5: Red-brick wall texture and dark tarred roof are
  correct (beige in the PNG render only because the renderer does not
  show wall texture; brick is in the glTF). Deductions: cornice bands use
  near-black accent instead of brick; additions are uniform brick whereas
  later SW additions are concrete block/metal-clad; cast-concrete sills
  and the dated 1912 keystone are only a cream band above the door.
- Footprint fit 3.5/5: Length, width and the SW additions protrusion
  (u -4..20, v -16.5..-4.4) match the Overture footprint
  (u -48.6..56.7, v -16.9..18.8 in the sculpt frame at -63 deg) and the
  documented 345x70 ft plan. Deductions: the model rectangle does not
  follow the footprint polygon's skew — it overhangs the SW face by up to
  ~2.4 m at the SE end and underfills the NW SW corner by a similar
  amount, and sits ~2 m inside the NE face at the SE end. Some of this is
  Overture polygon coarseness (documented width supports the rectangle),
  hence 3.5 rather than lower.

## Identity assessment

Confident match (score 37.2, 2.8 m, next candidate 0.0); not assumptive,
not wrong-footprint. Partial-complex note: the model is the main mill
plus SW additions; smaller complex buildings west of the pond, water
tower (not extant), sheds/garages and the gate structure are flagged or
simplified, which is appropriate. Anchor verified flag justified.

## Regression/detail check

Window regularity/bay rhythm: perfectly regular arched rows — no
regression — but the count is wrong (34 vs 37), which is a rhythm error,
not irregularity. Silhouette: low gable, step-down and flat additions
correct; no spire/finial/statue confusion; chimney is the only
silhouette element needing evidence. Complexity is not excessive; if
anything the additions are over-simplified into one block.

## Concrete fix instructions (fix round)

1. Re-bay the side elevations to 37 bays total (~2.85 m spacing): keep
   17 three-story bays NW and put 20 two-story bays SE (or redistribute
   per sections 7+10+15+6 with the documented overlap reconciled), keeping
   7-bay ends and the entrance in the second bay from the east.
2. Add brick piers to the NW facade and SW side first seven bays; add SW
   parapet walls; recolor cornice bands to brick.
3. Split the SW additions block into two-story engine/boiler portion and
   one-story bleach/dye portion, suppress/fill SW windows behind
   additions, and verify the additions chimney against photos.
4. Nudge the rectangle to better compromise with the footprint skew
   (rotate/offset so neither end overhangs the SW face by >1 m) without
   changing documented 345x70 ft dimensions.

## Independent re-judge — stage 5 (2026-12-30)

Independent re-judge (did not sculpt or fix stage 5). Rendered
`candidate.gltf` (= `rounds/stage-5.gltf`, md5 identical) to
`rejudge-render.png` with `pipeline/render_gltf_png.py` via
`~/.local/bin/uv` (first attempt in a batch timed out under shared-CPU
contention; single retry succeeded), compared with cached nomination
photos 96000891-01 (NW/NE) and 96000891-05 (SW additions), README
stage-5, `sculpt.py`, and stage-3 geometry for regression. Pass bar:
mean >= 3.5, no category < 3, footprint >= 3.

Re-judge scores: 4/4/3.5/3.5/4 = 3.80
Verdict: PASS
Largest discrepancy: Elevator shaft (prominent in SW photo 96000891-05) and loading docks/monitor garage remain omitted/simplified, and the one-story bleach/dye addition walls are cream trim rather than the grey concrete block photographed
footprintProblem: none

- Massing/roof 4/5: 105.3 x 21.2 m block, 17-bay three-story NW portion
  stepping to two-story SE, low-pitch tarred gables, SW additions now
  split into one-story bleach/dye and two-story engine/boiler portions
  with flat roofs. Deduction: elevator shaft omitted; third-section
  off-centre ridge still centred.
- Openings/bays 4/5: Side elevations re-bayed to the documented 37
  (17 + 20 at 2.846 m), 7-bay ends, entrance second bay from east,
  SW windows suppressed behind additions, filled bleach panels,
  step-down wall fenestrated. Deductions: concrete sills not
  distinguished; below-grade first story still modelled as full ground
  floor.
- Features 3.5/5: Brick piers now on NW facade and first seven bays of
  both side elevations, SW parapet walls, keystone band/steps, small
  additions chimney verified against SW photo. Deductions: elevator
  shaft, monitor garage and loading docks omitted (flagged).
- Materials/color 3.5/5: Red-brick texture, dark tarred roof, cornice
  bands recolored brick (near-black accent gone from cornices).
  Deduction: bleach/dye walls in cream trim vs grey concrete block in
  photo 05; later metal/concrete additions not differentiated beyond
  that.
- Footprint fit 4/5: Frame rotated to -61 deg and plan nudged
  (u -48.4..56.85, v -3.8..17.4) against footprint u -48.8..57.4,
  v -16.8..17.4; additions u -4.8..20.3, v to -16.5 match footprint
  additions (u -4.9..20.5, v to -16.8). SW face now sits inside the
  footprint edge by ~0.2-1.3 m instead of overhanging ~2.4 m.
- Prior discrepancy fixed? Yes — 37 bays at documented spacing replace
  the 34-bay rhythm; piers, parapets, brick cornice, split additions
  and footprint compromise also landed.
- Regressions vs stage 3: None. Arched window rows remain perfectly
  regular at the corrected count; no irregular/overlapping complexity,
  no invented signage or silhouette detail; chimney retained smaller
  with photo evidence.
