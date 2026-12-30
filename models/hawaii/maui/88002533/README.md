---
nrhp_ref: 88002533
name: Wananalua Congregational Church
state: hawaii
county: Maui
city: Hana
address: Hana Hwy. and Haouli St.
gers_id: db9f97cf-6a01-4032-a96f-34d8dd6b39c9
status: finished
held_reason: null
lon: -155.9866044111111
lat: 20.752085211111112
eave_height_m: 4.3
total_height_m: 19.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002533.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002533.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002533
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 783528c8-6ebe-464b-bf66-e7ce6518f276
  judge_agent: 3a374ba9-49ce-4db6-b5e6-71eb0d10c9de
  fix_agent: 0a4ddeb0-503a-459f-9671-2a52f0e91ab6
  rejudge_agent: 45c6a495-bbef-43a2-8c81-81f60486bd10
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.9866044111111
  lat: 20.752085211111112
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000009000000f19b6791927f63c0f42911f28bc0344017c5611f937f63c0f415a4198bc034402f66f09c927f63c0e0e8746a78c034405c10db27917f63c038cce1a47ac03440f170f1a6917f63c017b83cd68cc03440d0775cf9917f63c0e27668588cc03440c77b7a11927f63c02ec088c78fc03440aff1f4a5927f63c034b10ae58ec03440f19b6791927f63c0f42911f28bc03440
  bbox:
  - -155.9867093
  - 20.7518374
  - -155.9864692
  - 20.7521939
publishable: true
---

# 88002533 - Wananalua Congregational Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: large plastered lava-rock stone church; outset bell tower as entry; front-facing shake-shingled gable roof, closed eaves; square wood/stucco tower (1897 remodel) with corner buttresses, octagonal steeple with Victorian shingles above crenelated parapet, round-arched doors front and right, 2nd-story narrow round-arched 10-pane lancets, 3rd-story similar louvers; main body basilica plan 50 x 100 ft, plastered walls ~2.5 ft thick rising ~14 ft, five round-arched windows either side (sashes replaced by wood louvers).
- Photo #1 of 3 (Feb 1988, looking E at front): tall white tower + steep steeple at W end, long plastered nave with dark shake roof and round-arch side windows.

## Match decision

Point-in candidate `b80ebd19` (1974.8 m2) **rejected**: it sits ~260 m north of the church - the NRHP locator point is misplaced. Reassigned to `db9f97cf` (644.8 m2, 37.3 x 18.9 m): Overture name is exactly 'Wananalua Congregational Church', its centroid (20.75201, -155.98659) matches published church coordinates (20.752077, -155.986589; 10 Hauoli Rd), and its length fits the documented 100 ft nave + outset tower. Name + coordinate + size convergence outweighs point-in-footprint. Anchor unverified.

## Stages

1. Massing: 30.5 x 15.2 m nave (50 x 100 ft) under shake gable, outset square tower with crenelated parapet, octagonal steeple, corner buttresses.
2. Openings/features: round-arch front/right doors, tower lancets + louvers on three faces, five round-arch windows per side, chancel window.
3. Materials/refinement: plastered stone (ashlar texture), tower string courses, stone plinth, closed-eave band, entry steps. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

White plaster over lava rock, dark shake roof/steeple, dark louvered openings. Nave walls 4.3 m (documented ~14 ft), ridge 8.4 m, tower parapet 11.2 m, steeple 17.8 m.

## Gaps

- Reassignment rests on name/coordinate/size convergence (above); footprint is irregular (645 m2 vs 464 m2 nave+tower), likely includes hall/additions.
- Victorian steeple shingle pattern and louver slats approximated.

## Stage 5 fix round (judge PASS borderline 3.50)

Steeple slimmed (base r 3.1->2.15 m, cone r 2.0 m), raised (17.8->19.3 m
with finial) and lightened to cream trim with eave ring, matching the tall
slender light steeple in Photo 1; parapet merlons slimmed. Side/chancel
window arch heads lowered clear of the closed-eave band (3.9->3.55 m),
roof overhang reduced, wall colour factor set (cream plaster), panelized
planes. Candidate = stage 5 (`rounds/stage-5.gltf`), render re-viewed:
slim light steeple, five side arches clear of eave. No GERS/match change;
reassignment/anchor flag unchanged.

## Judge reviews

# Judge review — 88002533 Wananalua Congregational Church

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Octagonal steeple is too short, wide and dark vs the tall slender light steeple in Photo 1; crenellations are chunky.

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (/5, 0.5 steps). Pass bar: mean>=3.5, none<3, footprint>=3.

Independent judge (did not sculpt). Read README/sculpt.py, viewed render.png, Section 7 and photos.
- Massing/roof 3.5: documented 50x100 ft nave (30.5x15.2 m), 14 ft walls, front-facing shake gable and outset square tower all correct; steeple proportion is the main miss.
- Openings/bays 3.5: five round-arched windows/side in code at regular t, front+right round-arch doors, tower 2nd-story lancets and 3rd-story louvers; in render eave/roof plane clips window arches and only three side windows read clearly.
- Features 3.5: corner buttresses, crenelated parapet, string courses, steps present; parapet merlons oversized, Victorian shingle pattern/louver slats absent.
- Materials/color 3.5: cream plastered lava rock and dark shake coherent with Section 7/B&W photo; steeple should be lighter/weathered.
- Footprint fit 3.5: reassignment is plausible and well evidenced — rejected point-in b80ebd19 ~260 m N as locator error; db9f97cf exact Overture name, centroid matches published coordinates, 37.3 m length fits 100 ft nave + outset tower. 645 m2 vs ~521 m2 modelled suggests hall/additions in footprint, anchor unverified, hence not higher.
Regression/detail: regular bay rhythm preserved, no invented ornament beyond chunky merlons. Borderline pass; next round should slim/raise/lighten steeple and lower window heads clear of eave.

## Re-judge (independent, stage-5 fix)

Re-judge scores: 4.0/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Footprint 645 m2 vs modelled nave+tower (~521 m2) suggests hall/additions included and anchor unverified; some side-window arches still wedge-distort in render.

Independent re-judge (did not sculpt). Read JUDGE.md/README/sculpt.py, viewed render.png, nomination cache text/photos. Massing 4.0: documented 50x100 ft nave, front shake gable, outset square tower and now tall/slender/light octagonal steeple (19.3 m) match Photo 1 proportion. Openings 3.5: five round-arch side windows clear of closed eave, tower lancets/louvers and arched doors read; render wedging on some arches. Features 3.5: slimmed crenelated parapet, corner buttresses, string courses, steps; Victorian shingle pattern absent. Materials 3.5: cream plastered lava rock, dark shake roof, light steeple coherent. Footprint 3.5: name/coordinate/size reassignment to db9f97cf well evidenced, anchor unverified caps score.
Regression check: no regression; steeple slimming/raising/lightening and lowered window heads verified, regular five-bay rhythm preserved, no invented ornament. PASS: mean>=3.5, none<3, footprint>=3.
