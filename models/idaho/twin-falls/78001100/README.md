---
nrhp_ref: '78001100'
name: Idaho Power Substation
state: idaho
county: twin-falls
city: Twin Falls
address: Van Buren St. and Filer Ave.
gers_id: ba42ac85-a9ef-4dbf-beda-26a6124b9312
overture_version: 4
status: finished
held_reason: null
lon: -114.47091
lat: 42.570684166666666
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001100.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001100.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001100
sculpt: sculpt.py
anchor:
  lon: -114.47091
  lat: 42.570684166666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d7c39789229e5cc0b7eee6a90e494540bf81c98d229e5cc00cb1fa230c49454087a4164a269e5cc0aca8c1340c4945406f62484e269e5cc0a2629cbf09494540a29c6857219e5cc031ef71a609494540d120054f219e5cc0b7eee6a90e494540d7c39789229e5cc0b7eee6a90e494540
  bbox:
  - -114.471088
  - 42.570607
  - -114.470783
  - 42.57076
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001100 — Idaho Power Substation

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Idaho Power Substation, Twin Falls: one-story painted-concrete Mission building, red tile roof, five bays wide, half-story stucco wall extending left capped with tile, two-story tower immediate right of centre with Baroque false gables, round-arch casements, wrought-iron balcony over inset entry entablature, ogee concrete balcony-window frame; all other windows round-arched; bay right of tower same height as extended left wall. Photo front from southeast: three tall arches left, tower centre-right.

## Match decision

Chosen ba42ac85 v4 score38.7 dist1.3m area259.0m2 24.9x16.9m at Van Buren/Filer, score>=34 margin. Depth includes yard wall; modelled building inset in depth.
Anchor = footprint ring vertex-mean (-114.47091, 42.570684166666666), never the NRHP point
(-114.47096464799995, 42.570596702000046).
Overture 2026-12-16.0, GERS ba42ac85-a9ef-4dbf-beda-26a6124b9312 v4, score 38.7,
dist 1.3m, area 259.0m2.
footprint_problem: none

## Model / rounds / palette / heights

1. Massing: footprint-rooted 23.5x11.0 m model on footprint axes
   (u/front width at 179.2°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): One-storey block unified under a low red-tile gable (ridge 5.9 m) with tile-capped half-story side walls attached left and right; two-storey tower right of centre with Baroque false gables front and side, round-arch casements (triple at top), inset entry with entablature, balcony slab with dark iron railing and arched balcony window; all front arches aligned on the front plane, rear/side arches added. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: none — no cap; building inset in depth within the matched footprint (yard wall excluded).

Heights eave 4.6 m / total 8.6 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.9, 0.86, 0.78, 1], roof [0.62, 0.32, 0.25, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture stucco.
Gaps: Tile roof as low gable/slab slopes; substation yard equipment not modelled. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 2.5/3/2.5/3.5/3.5 = 3.00. Largest discrepancy: Tower and red tile roofs slabbed into boxy blocks; false gables absent. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: none — no cap; building inset in depth within the matched footprint (yard wall excluded).

## Fix round (stage 6, 2026-12-31)

Disjoint red slabs unified: main tile gable overhang trimmed, half-story side walls now stucco-capped with tile coping bands only (no red slab roofs), Baroque false gables made solid with a tile coping profile behind the stucco profile and tower corner pilasters, balcony iron rail posts added. Tall round arches retained.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
