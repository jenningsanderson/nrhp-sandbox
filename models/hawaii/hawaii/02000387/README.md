---
nrhp_ref: 02000387
name: Waiakea Mission Station--Hilo Station (Haili Congregational Church)
state: hawaii
county: Hawaii
city: Hilo
address: 211 Haili St.
gers_id: 2cac87d8-0ec2-4bd8-b731-3a2898214b4f
status: held
held_reason: merged church+recreation-hall footprint; church/hall split inferred,
  unverified
lon: -155.08898897777777
lat: 19.723675455555554
eave_height_m: 6.4
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000387.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000387.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000387
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: merged church+recreation-hall footprint; church/hall split inferred,
    unverified
  sculptor_agent: 6c01d218-1250-4736-b9c9-7dcbe2662e3b
  judge_agent: 3e502f40-10d8-4cc6-9d80-1776b2edf474
  fix_agent: f5cee1ca-cb0e-46a5-94dd-b033e9954551
  rejudge_agent: 8cd5ae3b-63c4-4cb2-82f2-4bf7e7d13663
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.08898897777777
  lat: 19.723675455555554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000053358b61d86263c0c8e1dddb3eb9334044d8953bd86263c092109b7e3fb933401acc1594d86263c00749fa0f44b93340d62ab0b6d86263c08a13a97a43b93340f9cfe4acd96263c0843f0d2950b9334099c40f84da6263c0a90df38a4cb933400bc8a87cd96263c063d4b5f63eb93340f9179c1cd96263c07dcc07043ab93340c7719648d86263c0e08508933db9334053358b61d86263c0c8e1dddb3eb93340
  bbox:
  - -155.0891743
  - 19.7235415
  - -155.0888956
  - 19.7238794
publishable: false
---

# 02000387 - Waiakea Mission Station--Hilo Station (Haili Congregational Church)

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

50x75 ft wood-frame Greek Revival church (1859), north pedimented facade, 3-tier central tower, 4 pilasters/3 bays, two double doors, four 12/12 windows per side, corrugated-metal low-pitch gable, stone foundation, concrete terrace. Photos 1-6 viewed (front/left/right/rear/interior).

## Match decision

Top-scored 73f38d87 (77.7 m2, 8.9x8.9 m ML square at NRHP point) REJECTED: contradicted by nomination 50x75 ft (15.2x22.9 m, 348 m2). Chosen 2cac87d8 (OSM, 465.4 m2, 7.0 m): in UV frame (121 deg) a 36.4x14.6 m rectangle; width matches 50 ft, NW 22.8 m modelled as the church, SE remainder is the merged recreation hall 10 ft to the rear (not modelled, flagged merged/complex). 897acf4a (365 m2, east) treated as school buildings, not included in nomination.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/tower features.
3. Materials/refinement: trim bands, pilasters/posts/steps, palette.

## Palette / heights

Eave 6.4 m, total 13.9 m (evidence in sculpt.py/README above).

## Gaps

Merged footprint: church/hall split at u=1.2 inferred from 75 ft length, not surveyed. Tower cap is pyramidal approximation of pedimented cap in photo. Wall colour from B/W photos assumed warm white.

## Stage 5 (fix round, re-judge pending)

Addressing the independent judge's largest discrepancy first: pyramidal
tower cap replaced with a pedimented gable cap, ridge front-to-back over
the louver tier, with paired block modillions below the tower cornice on
all four faces. Added the missing side/rear pilaster order: corner +
intermediate pilasters on both side walls with the four 12/12 windows
centred between them, and corner + central pilasters on the rear gable
end. Added pilaster-and-cornice surrounds framing both facade double
doors. Stone foundation differentiated in a dark stone tone and raised
to photo height (was a same-tone trim band). Terrace steps widened/split
to serve both doors, and a stepped concrete ramp added at the NE corner
of the terrace. Width shortfall noted, not forced: modelled width is
13.0 m vs the stated 50 ft (15.2 m); the merged footprint is 14.6 m wide
in this frame and the front corners already sit slightly outside the
outline, so widening to 15.2 m would worsen footprint fit against an
unverified church/hall split. Quality verdict unchanged (HELD,
re-judge pending).

## Judge reviews

# JUDGE — 02000387 Waiakea Mission Station--Hilo Station (Haili Congregational Church)

Independent judge (did not sculpt). Agent identity note: independent judge (did not sculpt); sculptor was a different agent (see README front matter).

Evidence: Nomination Text Section 7 (pp.1-2 continuation) + Photos 1-6 (front, left, right, rear, interior x2) viewed. Digitized, B/W photos only. Render + opposite (front) elevation viewed.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | 50x75 ft Greek Revival massing, low-pitch front-to-back gable and 3-tier tower read correctly; length 22.8 m = 75 ft, but modelled width 13.0 m vs stated 50 ft (15.2 m), and tower cap is a pyramid where text/photos show a pedimented (gable) cap over the louver tier. |
| Openings/bays | 3.5 | Four tall 12/12 windows per side at regular rhythm, two facade double doors in side bays with solid centre bay, rear stained-glass pair, tall tower louvers on each face: counts/rhythm right. Door surrounds (pilasters + cornices per text) absent; stained glass indistinguishable from side sash. |
| Features | 3.0 | Facade pilasters/architrave/terrace/steps present, but the equally-spaced pilasters on east/west side walls and rear gable end (corners + central sections, windows centred between them) are missing entirely, as is the terrace ramp at the NE corner; steps are centred where terrace serves both doors. |
| Materials/color | 3.5 | Warm-white clapboard + grey corrugated roof plausible from B/W; stone foundation rendered as same-tone trim band, not differentiated stone, and low vs photo. |
| Footprint fit | 3.0 | Merged church+recreation-hall footprint; church/hall split at u=1.2 inferred from 75 ft length, front corners sit slightly outside outline (v=8.6 vs 8.2). Identity plausible, split unverified. |

Mean: 3.30 — Verdict: **HELD** (pass bar mean>=3.5, none<3, footprint>=3).

Largest discrepancy: Missing side/rear pilaster order (the Greek Revival identity on three elevations) combined with pyramidal tower cap vs pedimented cap in Photo 1.

Specific fix instructions:
- Replace pyramid cap with a pedimented gable cap aligned front-to-back over the louver tier, with paired block modillions under the tower cornice.
- Add corner + intermediate pilasters on both side walls and rear gable end, windows centred between them; add door pilaster/cornice surrounds on facade.
- Differentiate stone foundation (darker stone tone, photo height), widen terrace steps to serve both doors and add NE ramp; note width shortfall vs 50 ft in README if footprint cannot support it.

Regression/detail pass: Window regularity: regular, no regression. Silhouette: tower cap shape is the detail error (pyramid vs pediment). No over-complication; if anything under-detailed on sides.

## Re-Judge (stage-5, independent — did not sculpt or fix)

Evidence re-read: Section 7 continuation pp.1-2 + Photos 1-6 (front, left,
right, rear, interior x2; B/W, digitized). Viewed `render.png` (rear/side)
and opposite (front/side) elevation rendered from `candidate.gltf`
(= stage-5, hash-identical); compared with `rounds/stage-3.gltf` both ways.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 4.0 | Pedimented gable tower cap (ridge front-to-back) replaces pyramid, per text/Photo 1; 3-tier tower, low-pitch front-to-back gable, length 22.8 m = 75 ft. Still 13.0 m wide vs stated 50 ft (15.2 m), tower tiers squatter than Photo 1, facade pediment shallower than photo. |
| Openings/bays | 4.0 | Four tall 12/12 windows/side centred between pilasters, two facade double doors in side bays with solid centre bay and new pilaster/cornice surrounds, tall tower louvers each face. Rear stained-glass pair still reads as small dark marks on a panelled rear wall, not the tall Tiffany windows of text/interior photos. |
| Features | 3.5 | Side/rear pilaster order, paired block modillions, terrace steps serving both doors and NE ramp all now present. Ramp is a long thin stepped slab projecting well beyond the facade (bounds extend 1.9 m past stage-3) with no rail/terrace mass; rear wall panel grid over-reads. |
| Materials/color | 3.5 | Warm-white clapboard, grey corrugated roof, stone foundation now differentiated dark and raised. Trim/pilaster contrast vs siding weaker than Photos 1-3 (white order on mid-grey siding); doors modelled dark vs white panelled doors in Photo 1. |
| Footprint fit | 3.0 | Unchanged: merged church+recreation-hall footprint, church/hall split inferred from 75 ft length, front corners slightly outside outline, ramp outside footprint. Identity plausible, split unverified. |

Mean: 3.60 — Verdict: **PASS** (pass bar mean>=3.5, none<3, footprint>=3).

Largest remaining discrepancy: Width/footprint — 13.0 m modelled vs 50 ft
(15.2 m) stated on a merged, unverified-split footprint; next is the crude
projecting NE ramp and weak rear stained-glass expression.

Regression/detail pass vs stage-3: No regression — window rhythm stays
regular, pilasters align with bays, tower-cap silhouette corrected
(pediment, not pyramid/spire). Added complexity (pilasters, modillions,
surrounds) is evidence-based; ramp form is the only over-simple addition.
