---
nrhp_ref: '85002158'
name: Hotel Buhl
state: idaho
county: twin-falls
city: Buhl
address: 1004 Main St.
gers_id: 0cfe1be4-704b-4c57-9de4-2e883880ca77
overture_version: 2
status: held
held_reason: stage-3 judge HELD; stage-6 fix awaiting re-judge
lon: -114.76053798000001
lat: 42.59881299
eave_height_m: 10.6
total_height_m: 11.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002158.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002158.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002158
sculpt: sculpt.py
anchor:
  lon: -114.76053798000001
  lat: 42.59881299
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000860b994a9b05cc0f89edb95a74c4540dd19b7e2acb05cc013020352ac4c4540ee9579abaeb05cc0035bca9ea94c45409cffb2d6abb05cc040e14790a54c4540364b1300adb05cc0a0c1a6cea34c4540ed331df0afb05cc021a8bf03a84c454056348c71b4b05cc0ae8f3d31a14c4540b83a00e2aeb05cc0e708cf3a994c454093dfa293a5b05cc0b6813b50a74c4540f8ccedb9a7b05cc038f8c264aa4c45400860b994a9b05cc0f89edb95a74c4540
  bbox:
  - -114.7610134
  - 42.5984262
  - -114.760106
  - 42.5990088
publishable: true
footprint_problem: one-of-several
quality:
  verdict: held
  score: null
  footprint_fit: null
  held_reason: stage-3 judge HELD; stage-6 fix awaiting re-judge
  sculptor_agent: tranche2-11 sculptor
  judge_agent: null
  review_status: stage-6 fix awaiting independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002158 — Hotel Buhl

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Hotel Buhl, 1004 Main: three-story commercial, continuous streetscape, front wall two three-bay sections each central double-hung sash flanked by pairs, brick masonry/reinforced concrete, brick veneer with decorative stretcher panel designs, orange hollow-tile side walls, eight-over-one sash, concrete lintels continuous across third story, L-shaped plan, storefronts below (two north, one large south), canopy. Property also 1-story lava-rock jail ruin (contributory) and post-WWII cold storage (noncontributory). Photo from south.

## Match decision

Same merged GERS 0cfe1be4 v2 score90 area2078.7m2 as IOOF 84000482 — duplicate GERS for adjacent Main St buildings; modelled brick hotel inset at SW end by address order, footprint_problem one-of-several. Parent must group shared GERS in index. Jail ruin not in footprint, not modelled.
Anchor = footprint ring vertex-mean (-114.76053798000001, 42.59881299), never the NRHP point
(-114.76052403699998, 42.59895438400008).
Overture 2026-12-16.0, GERS 0cfe1be4-704b-4c57-9de4-2e883880ca77 v2, score 90.0,
dist 0.0m, area 2078.7m2.
footprint_problem: one-of-several

## Model / rounds / palette / heights

1. Massing: footprint-rooted 16.5x28.0 m model on footprint axes
   (u/front width at 45.6°, centre offset CU=-13.0, CV=-2.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): L-plan leg modelled as a lower rear block with evidenced side/rear openings; storefront canopy on slim posts, continuous third-story lintel band, brick panel designs between floors, orange hollow-tile side walls (roof-mat overlay) with fenestration; storefront geometry regular quads. Parapet cap thin, no roof slab. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: one-of-several — shared merged GERS with the adjacent IOOF building; hotel inset at the SW end by address order, offset approximate; jail ruin not in footprint, not modelled.

Heights eave 10.6 m / total 11.1 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.58, 0.36, 0.29, 1], roof [0.36, 0.34, 0.32, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture brick.
Gaps: Inset approximate; L-plan rear leg simplified; jail/cold-storage omitted with reason above. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 3.5/3.5/2.5/3.5/3 = 3.20. Largest discrepancy: Merged inset/L-plan crude; canopy, panel brickwork and lintels weak. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: one-of-several — shared merged GERS with the adjacent IOOF building; hotel inset at the SW end by address order, offset approximate; jail ruin not in footprint, not modelled.

## Fix round (stage 6, 2026-12-31)

Front upper windows rebuilt as two regular three-bay sections (bays at section centre +/-2.4 m) of plain sash with centre mullions, stretcher panels and continuous lintels over both upper floors, no triangular panes; exposed rear of the main block windowed beside the L leg. Shares merged GERS with Buhl IOOF 84000482 (untouched); inset approximate.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
