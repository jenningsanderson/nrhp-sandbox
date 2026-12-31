---
nrhp_ref: 94001622
name: Iao Theater
state: hawaii
county: Maui
city: Wailuku
address: 68 N. Market St.
gers_id: 680e7f3e-edb7-4fe6-a13c-a66c681a4845
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; fragment footprint 79m2 vs documented 695m2; outline/orientation
  inferred
lon: -156.5021388
lat: 20.890554
eave_height_m: 8.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001622.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001622.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001622
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; fragment footprint 79m2 vs documented 695m2; outline/orientation
    inferred
  sculptor_agent: 783528c8-6ebe-464b-bf66-e7ce6518f276
  judge_agent: 3a374ba9-49ce-4db6-b5e6-71eb0d10c9de
  fix_agent: 0a4ddeb0-503a-459f-9671-2a52f0e91ab6
  rejudge_agent: 45c6a495-bbef-43a2-8c81-81f60486bd10
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.5021388
  lat: 20.890554
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000003eaf78ea119063c0730f09dffbe33440c7f143a5119063c08716d9cef7e33440e04db7ec109063c0e5b67d8ffae334404bea0434119063c0d1afad9ffee334403eaf78ea119063c0730f09dffbe33440
  bbox:
  - -156.502187
  - 20.8905
  - -156.502066
  - 20.890604
publishable: false
---

# 94001622 - Iao Theater

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7 pp.1-2: two-story reinforced poured-concrete theater (1928), Spanish Mission/Hawaiian-Oriental, pink stucco, rolled-metal roofing; symmetrical facade, square turret at each corner with balconettes and arched transom windows above arched double-door entries to small commercial spaces, slightly hipped flat red-tile turret caps; second-story segmented-arched arcade between turrets capped with red tile, rounded false gable with three intersecting circular attic vents, iron railing over corrugated-metal canopy sheltering entry lanai; hexagonal ticket booth centered in lanai between double doors; auditorium seven bays with pilasters. Boundary: building 7,475 sq ft fronting N. Market St.
- Photo 1 of 1 (1989, front view): twin turrets, central arcade + false gable with circular vents, canopy, vertical IAO blade sign, cars for scale.

## Match decision

Point-in candidate `680e7f3e` (78.8 m2) is a fragment, not the theater: documented building is 7,475 sq ft (695 m2). Other candidates also fragments - `6cf7e6a3` (74.5 m2, 8.5 m), `e10c5070` (151.9 m2, 16.6 m), `969d591f` (180.3 m2, 17.3 m) - none converges on 695 m2, so no reassignment. Theatre modelled at documented area (19 m facade x 36 m deep) rooted on the point-in fragment, facade W to Market St, auditorium extending E past neighbouring fragments. Held; anchor unverified.

## Stages

1. Massing: facade block + twin square turrets with hipped red-tile caps, false gable, long auditorium body under rolled-metal gable.
2. Openings/features: turret arched doors/transoms/balconettes, five arcade arches + red-tile cap, entry canopy + iron railing, hexagonal ticket booth, theatre doors, seven-bay pilasters, clerestory windows, blade sign.
3. Materials/refinement: pink stucco, three circular attic vents, tile wainscot zone, cornices, plinth. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Pink stucco, red tile caps/arcade, muted red-grey rolled-metal roof, green tile/accent, cream trim. Auditorium eave 8.0 m, turrets 10.2 m, false gable 11.6 m.

## Gaps

- Footprint fragment: true outline/orientation inferred from documented area + Market St frontage; model overlaps neighbouring Overture fragments.
- Blade-sign lettering, stencil work, interior not modelled; false gable approximated as stepped block.

## Stage 5 fix round (judge HELD 2.80)

Auditorium roof: dominant red-brown gable (8->10 m) replaced with a low
rolled-metal roof (8->8.8 m, muted grey-green accent, distinct from red
tile caps/arcade). False gable rebuilt as a true rounded segmental arch
profile (11-point arc extruded, crown 11.6 m) instead of stepped blocks;
three circular vents enlarged on its face. Pink stucco strengthened,
arcade arches/pilasters/clerestory enlarged and regularised, blade sign
given a pale panel inset, panelized planes. Candidate = stage 5
(`rounds/stage-5.gltf`), render re-viewed: rounded false gable and low
roof read, facade colours distinct. Fragment-footprint held flag kept;
no GERS/match change.

## Judge reviews

# Judge review — 94001622 Iao Theater

Final scores: 3.0/3.0/3.5/3.0/1.5 = 2.80
Verdict: HELD
Largest discrepancy: 79 m2 point-in fragment vs documented 7,475 sq ft (695 m2) theatre; model rooted on fragment and overlaps neighbouring fragments, anchor unverified.

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (/5, 0.5 steps). Pass bar: mean>=3.5, none<3, footprint>=3.

Independent judge (did not sculpt). Read README/sculpt.py, viewed render.png, Section 7 continuation pp.1-2 and 1989 front photo.
- Massing/roof 3.0: twin square turrets, facade block and long auditorium present in code, but render is dominated by a large red-brown gabled auditorium roof; Section 7 says rolled-metal roofing and photo shows facade, not a prominent pitched roof. False gable is stepped blocks, not rounded.
- Openings/bays 3.0: turret arched doors/transoms, five-arch arcade, theatre doors, seven-bay pilasters and clerestory in code; facade barely visible in render, clerestory windows tiny/irregular, pilasters thin sticks.
- Features 3.5: balconettes, canopy+railing, hexagonal ticket booth, blade sign, three circular vents, tile wainscot/cornices all attempted; blade sign has no IAO lettering/shape, vents/arcade not verifiable from render viewpoint.
- Materials/color 3.0: pink stucco renders pale beige, red tile/rolled metal conflated into one red-brown roof, green/ochre tile only as accent band.
- Footprint fit 1.5: fragment footprint (78.8 m2) is ~1/9 documented area, no candidate converges, 19x36 m model inferred from area+Market St frontage and overlaps neighbours. Identity of fragment plausible by point-in/address, outline/orientation unverified.
Regression/detail: facade detail is evidence-based, but auditorium roof complexity is unsupported. Fix: verify true outline/orientation, flatten/lower rolled-metal roof, render from Market St photo viewpoint, round false gable.

## Re-judge (independent, stage-5 fix)

Re-judge scores: 3.5/3.0/3.5/3.5/1.5 = 3.00
Verdict: HELD
Largest discrepancy: 79 m2 point-in fragment vs documented 7,475 sq ft (695 m2) theatre; 19x36 m model rooted on fragment, overlaps neighbouring fragments, outline/orientation and anchor unverified.

Independent re-judge (did not sculpt). Read JUDGE.md/README/sculpt.py, viewed render.png, nomination cache text/photos. Massing 3.5: twin square turrets with red-tile caps, facade block, true rounded false gable and low rolled-metal auditorium roof (8->8.8 m) now correct, no dominant gable. Openings 3.0: turret arches, five-arch arcade, theatre doors, seven-bay pilasters/clerestory in code, but facade barely visible in render and clerestory windows small/irregular. Features 3.5: circular vents on rounded gable, balconettes, canopy/railing, hexagonal ticket booth, blade sign with pale inset, tile wainscot/cornices attempted; arcade/blade lettering not verifiable from viewpoint. Materials 3.5: pink stucco strengthened, red tile caps distinct from muted grey-green rolled metal and green/ochre accent. Footprint 1.5: unchanged fragment issue above.
Regression check: no regression; low roof, rounded false gable and colour separation verified, seven-bay pilaster rhythm preserved, no new unsupported roof complexity. HELD on footprint (<3) and mean (<3.5).
