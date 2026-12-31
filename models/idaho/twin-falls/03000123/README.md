---
nrhp_ref: '03000123'
name: Union School
state: idaho
county: twin-falls
city: Filer
address: 21337 US 30
gers_id: b79f5dc1-9f33-460a-af51-ed59c22474c1
overture_version: 2
status: finished
held_reason: null
lon: -114.5497600375
lat: 42.5635743625
eave_height_m: 4.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000123
sculpt: sculpt.py
anchor:
  lon: -114.5497600375
  lat: 42.5635743625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c988b08630a35cc08335cea623484540877ce1df31a35cc006b8c5a1234845400affd8da31a35cc0cc63cdc820484540606e9cb92ca35cc02b9a18dc20484540a84b10bf2ca35cc0715413e923484540dd723ff12da35cc0f4d60ae4234845403c9281f22da35cc0700c5c792448454029a8f28730a35cc076114b6f24484540c988b08630a35cc08335cea623484540
  bbox:
  - -114.5499191
  - 42.5635005
  - -114.5496048
  - 42.5636131
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000123 — Union School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1914 Union School, Filer: one-story yellow-brick pavilion plan, central projecting portal, symmetrical massing/fenestration, concrete foundation, ~2400sqft main floor. Pair of two-over-two windows each side of recessed entry above eight concrete steps, transom over paired wood doors, fluted brick pilasters, name panel above. Roof overhang with false beams encircles, brick parapet capped concrete, triangular parapet over portal. East/west and south: two sets of three two-over-two windows below segmental transoms; concrete ledgement/bandcourses, engaged corner columns. Brick chimney west. Photos front (north), entry, west, east/south.

## Match decision

Chosen b79f5dc1 v2 score38.3 dist1.7m area284.9m2 25.7x12.3m at 21337 US30, score>=34 margin over 41912027. Yellow brick = beige baseColor per instruction.
Anchor = footprint ring vertex-mean (-114.5497600375, 42.5635743625), never the NRHP point
(-114.54982561999998, 42.563485498000034).
Overture 2026-12-16.0, GERS b79f5dc1-9f33-460a-af51-ed59c22474c1 v2, score 38.3,
dist 1.7m, area 284.9m2.
footprint_problem: none

## Model / rounds / palette / heights

1. Massing: footprint-rooted 24.5x11.4 m model on footprint axes
   (u/front width at 0.6°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Central portal projects with triangular parapet, recessed paired doors + transom over eight steps, fluted-pilaster blocks and dark name panel; brick parapet with concrete cap and false-beam eaves all round (beam ends, not a roof slab); symmetrical sash pairs front, two sets of three with segmental transoms on sides and rear; engaged corner columns and ledgement bands; yellow brick saturated, not beige. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: none — no cap; documented plan fits the matched footprint.

Heights eave 4.6 m / total 6.2 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.82, 0.72, 0.52, 1], roof [0.45, 0.44, 0.42, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture brick.
Gaps: Flat/parapet roof modelled as slab behind parapet, not gable. Name lettering not modelled. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 2.5/2.5/2/3.5/4 = 2.90. Largest discrepancy: Central projecting portal, parapet and symmetry lost in flat slab block. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: none — no cap; documented plan fits the matched footprint.

## Fix round (stage 6, 2026-12-31)

Central portal strengthened: taller triangular parapet, wider fluted pilasters, name panel as a pale panel; front window pairs moved symmetrical beside the portal and side/rear three-window sets spread to regular spacing. False-beam eaves and parapet retained.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
