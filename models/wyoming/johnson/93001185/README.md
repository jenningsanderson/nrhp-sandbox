---
nrhp_ref: '93001185'
name: Holland House
state: wyoming
county: Johnson
city: Buffalo
address: 312 N. Main St.
gers_id: 6293d94c-8b65-4b9e-8c8a-0696320684be
status: held
lon: -106.69939345
lat: 44.3508268
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001185.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001185.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001185
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; provisional identity: exact-named footprint 45.6m
    from NRHP point; simplified outline omits bay/porch protrusions'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.69939345
  lat: 44.3508268
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000003ec45098c1ac5ac0eecad35ee92c46401381ea1fc4ac5ac0ac095861e92c464072a02c21c4ac5ac084c42c6ae62c46409de39299c1ac5ac0c685a867e62c46403ec45098c1ac5ac0eecad35ee92c4640
  bbox:
  - -106.6994708
  - 44.3507814
  - -106.6993161
  - 44.3508722
publishable: false
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; provisional identity: exact-named footprint 45.6m from NRHP
  point; simplified outline omits bay/porch protrusions'
---

# 93001185 - Holland House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **HELD at stage 3 (mean 2.7, JUDGE.md); stage-5 fix round complete, PENDING-REJUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (all 200,
no 429), Section 7 read, photos viewed; Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: 1883 1.5-story L-shaped red-brick hall-parlor house, rectangular rear addition, main side gable intersected by smaller front/rear gables, decorative shingles in front gable, boxed cornice/overhanging eaves, cedar shingles, rowlock arches, two 1/1 windows flanking off-centre entry, 1930s colonial-revival door/fanlight/gabled hood, south bay (3 windows, hipped cap) with round-headed 2/2 window above, south sun porch, rear 4-window gabled dormer (1956), north shed dormer + 3 rowlock windows, red stucco foundation.
- Photos 1,3,5,7 viewed: front cross gable + hood, south bay + round window, rear dormer/porch, north dormer/sun porch.

## Match decision

Exact-named candidate `6293d94c` 'Holland House' (12.3x10.0 m, 123.8 m2) accepted despite 45.6 m from the NRHP point; nearer unnamed rectangles (`6610e62c` 7.3 m, `f5682ad6`, `09e7537b`, `72d2d88d`) explicitly rejected on exact-name + dimension convergence (10.0 m facade, 12.3 m depth incl. rear addition). **Footprint-fit evidence for coordinator (footprintProblem): NRHP point appears ~50 m north of the named house; simplified rectangle omits south bay/sun-porch protrusions, modelled slightly outside the outline as identity features.** Anchor unverified.

## Stages

1. Massing: brick main block + front cross gable, rear frame addition, south bay, sun porch.
2. Openings/features: front door/fanlight/windows, bay + round-headed window, north windows/dormer, rear dormer, porch glass.
3. Materials/refinement: stucco foundation band, rowlock arch heads, gabled hood + posts, boxed cornice, shingled gable panel, chimney, stoop. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Desaturated local red brick, cream frame addition/trim, dark cedar-shingle roof, dark-red stucco foundation. Eave 3.6 m, main ridge 7.4 m (1.5-story photo proportion).

## Gaps

- Match rests on exact Overture name vs offset NRHP point (above); bay/porch protrude beyond simplified footprint.

## Judge reviews

# Judge review — 93001185 Holland House (stage 3)

Independent judge (not the sculptor), very critical. Evidence: nomination
Section 7 + Photos 1/3/5/7 from the NPS cache; stage-3 `render.png`.
Wireframe triangulation / X-window marks are render artifacts, not
geometry, and were not scored. Pass bar (SKILL.md): mean >= 3.5,
no category < 3, footprint fit >= 3.

Identity flag: PROBABLE but flagged — match rests on exact Overture name
'Holland House' ~45.6 m from the NRHP point (nearer unnamed rectangles
rejected); simplified rectangle omits the south bay and sun-porch
protrusions, modelled outside the outline. Coordinator must confirm
the offset point is a locator error, not a wrong building.
Anchor unverified (sculpt origin).

| Category | Score /5 |
|---|---|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.5 |
| **Mean** | **2.7** |

Verdict: HELD

## Largest discrepancy
The south bay — the house's signature feature (substantial three-window
bay with boxed cornice and low hipped cap, round-headed 2/2 window with
circular brick arch directly above) — does not read: in the render it is
nearly flush under a small awning-like cap, and the round-headed window
appears as a distorted teardrop high in the gable. The cream rear
addition meanwhile dominates with dormer windows punched into the roof
slope (red triangular cheeks), the documented north *shed* dormer is
modelled gabled, and the front facade (off-centre entry, fanlight,
gabled hood, front cross-gable with decorative shingles) is not
verifiable from this render. Brick is over-saturated orange-red.

## Fixes (stage 5+)
1. Project the south bay properly: three tall 1/1 windows, rowlock
   arches, boxed cornice, low hipped cap; place a true round-headed
   window centred above it in the brick wall, not the gable.
2. Fix rear dormer as a proper four-window gabled dormer with cheeks/
   roof of its own; change north dormer to the documented shed form
   with paired windows.
3. Supply/verify a front render: two 1/1 windows flanking off-centre
   entry, segmental arch, fanlight door, gabled hood on posts, front
   gable window in decorative shingle panel, boxed cornice/overhang.
4. Desaturate brick to local red brick; red stucco foundation band to
   ~1/4 of facade wall height; cream addition subordinate to brick mass.
5. Resolve identity/footprint: confirm NRHP-point offset with
   coordinator; if confirmed, note bay/porch protrusion beyond the
   simplified outline explicitly in the index (footprintProblem).

## Re-judge (stage 5)

Independent judge (not the sculptor/fixer), very critical. Evidence: SKILL.md judge loop, README, prior JUDGE.md, stage-5 `render.png`, `sculpt.py`, cached NPS Photos 1/3 / Section 7 summary. `candidate.gltf` verified byte-identical to `rounds/stage-5.gltf` (sha256 d6f7f857...). Triangulation not scored; stray roof triangle, bay cap and glass proportions are geometry.

Identity flag: provisional — match rests on exact Overture name 'Holland House' 45.6 m from the NRHP point with nearer unnamed rectangles rejected, anchor unverified, and bay/sun-porch protrude beyond the simplified footprint. Coordinator confirmation that the NRHP point is a locator error is still required; do not PASS on component appearance alone.

| Category | Score /5 |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 2.9 |

Verdict: HELD

Pass-bar assessment: mean 2.9 < 3.5 fails and footprint 2.5 <3 fails; no category <3. Ship only with provisional identity + honest quality noted.

## Largest remaining discrepancy
Identity/footprint uncertainty remains largest, followed by the south bay: it now projects, but as a flat/shed-capped glass box with oversized multi-pane windows, whereas Photo 3 shows a brick bay with three tall narrow 1/1 windows, white boxed cornice/frieze and a low hipped cap, round-headed window centred above in the brick gable. The front door/fanlight are obscured by a grey slab/hood posts, front gable is plain grey rather than decorative shingles, and a stray white triangle shard sits on the main roof slope.

Comparison vs stage 3 (mean 2.7, HELD): improved to 2.9 (bay projection, brick desaturation, dormer forms in code); regressed/unchanged in bay glazing scale, roof shard, and identity. Prior fixes: (1) project south bay/rowlock/boxed cornice/hipped cap/round-headed window — partly addressed; projection and round head present, cap/glazing/cornice form not addressed. (2) rear four-window gabled dormer + north shed dormer — addressed in `sculpt.py`, not verifiable in this front/south render. (3) front render off-centre entry/fanlight/hood/front gable/cornice — partly addressed; hood present, fanlight/door/decorative shingles not legible. (4) desaturate brick, stucco foundation ~1/4 facade, subordinate cream addition — partly addressed; brick now brown, foundation near-black and heavy. (5) resolve identity/footprint offset — not addressed; still provisional.

Regression/detail check: bay/front window rhythm is regular, but bay panes are over-complicated/oversized versus documented 1/1 windows. Silhouette check fails on flat bay cap, stray roof triangle, hood form, and chimney scale. No signage documented. Dormers cannot be verified from supplied render and must not be credited beyond code inspection.

Concrete next fixes: coordinator to confirm/reject identity offset first; rebuild bay in brick with three tall 1/1 windows, white frieze/boxed cornice and true low hipped cap; remove roof shard; make front door + fanlight legible under a triangular gabled hood, decorative-shingle front gable panel, lighten red stucco foundation; supply front, south, north and rear renders for re-judge.
