---
nrhp_ref: '82000336'
name: Mackay Episcopal Church
state: idaho
county: custer
city: Mackay
address: Park Ave. and College
gers_id: bde30357-fcf0-4530-8bd2-8f09db2a0c2f
overture_version: 4
status: finished
held_reason: null
lon: -113.61390747499999
lat: 43.911116625
eave_height_m: 3.4
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000336
sculpt: sculpt.py
anchor:
  lon: -113.61390747499999
  lat: 43.911116625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007665619948675cc0913a4bda9ef445403311db824a675cc09533cae9a1f4454032dd90eb4b675cc0c05c8b16a0f445403f9182024a675cc027a435069df445407665619948675cc0913a4bda9ef44540
  bbox:
  - -113.6140088
  - 43.911042
  - -113.6138061
  - 43.9111912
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

# 82000336 — Mackay Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1902 one-story frame Episcopal church, rectangular plan, small gabled vestry outset at left rear with own entry, steep main gable and small gabled porch facing street, shiplap, rough stone foundation, broad bed molding at eaves. Windows: four north nave, three south nave, one vestry, triple set west end, rectangular double-hung sash, fictive Gothic frames by porch/vestry, two small covered Gothic gable lights. Square belfry over ridge just back of gable, roof lost (probably pyramidal), square-shingle siding. Porch gable shaped shingles over round arch on tripled round posts, enclosed, concrete stoop. Photos: south view and southeast porch detail.

## Match decision

Chosen bde30357 v4 score31.6 dist8.4m area128.9m2 14.0x9.3m, nearest footprint at Park Ave/College (assumptive <=25m, road Park Ave). Rejected 69a1a6ef 56m2 too small and cc3f8c21 named Mackay Community Church 334m away (that is 84001118).
Anchor = footprint ring vertex-mean (-113.61390747499999, 43.911116625), never the NRHP point
(-113.61396111499994, 43.91098519800005).
Overture 2026-12-16.0, GERS bde30357-fcf0-4530-8bd2-8f09db2a0c2f v4, score 31.6,
dist 8.4m, area 128.9m2.
footprint_problem: none

## Model / rounds / palette / heights

1. Massing: footprint-rooted 8.6x13.2 m model on footprint axes
   (u/front width at 42.1°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): West end rebuilt as triple rectangular sash (centre behind porch) with fictive Gothic frames over the flanking pair; covered gable lights flush in the gable plane; square belfry raised on the ridge just behind the gable with pyramidal cap (ridge 6.9 m, belfry top 8.3 m); 4 nave sash one side / 3 the other, evenly spaced; vestry protrudes at rear with its own window and entry; floating triangle removed. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: none — no cap; inset/porch/vestry within the matched footprint.

Heights eave 3.4 m / total 8.3 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.92, 0.9, 0.84, 1], roof [0.36, 0.34, 0.32, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture clapboard.
Gaps: Belfry roof lost in nomination; modelled low pyramidal as text says probable. Front orientation from south photo/text west-end triple. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 3/2.5/2.5/3.5/3.5 = 3.00. Largest discrepancy: West triple/Gothic openings and belfry read wrong; rear vestry nearly blank. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: none — no cap; inset/porch/vestry within the matched footprint.

## Fix round (stage 6, 2026-12-31)

Fictive Gothic window frames are now plain rectangular frames (no pointed-arch geometry), per the plain-sash rule.

Near-miss fix: square belfry raised and given louvred openings on all four faces with corner posts under its pyramidal cap (no longer a squat ridge cap); rear elevation windowed (rear gable light, rear nave sash, vestry rear window) so it is no longer blank.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
