---
nrhp_ref: '76000682'
name: Ramona Theater
state: idaho
county: twin-falls
city: Buhl
address: 113 Broadway
gers_id: 846117e2-9d29-4a01-b2ce-ca7e9834ad8f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.759943375
lat: 42.598450275
eave_height_m: 7.6
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000682.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000682.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000682
sculpt: sculpt.py
anchor:
  lon: -114.759943375
  lat: 42.598450275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000969e9f98abb05cc05aeac5f5944c45408dd71764a6b05cc0174273428d4c454070e93d3a9ab05cc01a1e56139f4c45404310316f9fb05cc0f2857fc7a64c4540969e9f98abb05cc05aeac5f5944c4540
  bbox:
  - -114.7604734
  - 42.5980609
  - -114.7594133
  - 42.5988397
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000682 — Ramona Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1928 Ramona Theater, Buhl: Spanish Mission/Islamic movie palace, pink stucco (originally light beige with red/green/pink), four-story corner tower 41ft tall topped by mosque-like dome, finials at tower corners and dome top, crenellated battlements, Moorish-arch and quatrefoil windows, Baroque false gable balancing tower, red tile caps on facade walls. Photo street facade facing west: false-gable left, arched loggia over marquee centre, domed tower right.

## Match decision

Chosen 846117e2 v2 score90 point-in-footprint but area3145.6m2 85.8x36.8m is whole merged block, far oversize for theater. Modelled 17x30m theater inset offset toward NRHP point within footprint, footprint_problem too-big. Rejected other merged blocks 8501c8b1/acd32caf.
Anchor = footprint ring vertex-mean (-114.759943375, 42.598450275), never the NRHP point
(-114.75949998199997, 42.59861916700004).
Overture 2026-12-16.0, GERS 846117e2-9d29-4a01-b2ce-ca7e9834ad8f v2, score 90.0,
dist 0.0m, area 3145.6m2.
footprint_problem: too-big

## Model / rounds / palette / heights

1. Massing: footprint-rooted 17.0x30.0 m model on footprint axes
   (u/front width at 44.7°, centre offset CU=-14.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Auditorium roof lowered behind parapet (flat cap, red tile caps only on facade-wall bands — no red gable slab); tower to 41 ft incl. lathe-strip mosque dome (12.5 m, finial 12.9 m) with corner finials and crenellated merlons; Baroque false-gable profile balancing the tower; Moorish-arch loggia and quatrefoil discs regular over the marquee; side/rear openings modest and flush. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: too-big — cap stands; 17x30 m theater inset offset toward the NRHP point within the merged-block footprint, position approximate.

Heights eave 7.6 m / total 12.9 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.88, 0.76, 0.68, 1], roof [0.55, 0.36, 0.3, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture stucco.
Gaps: Inset position/size approximate within merged block; marquee/sign lettering not modelled; dome is documented mosque dome, finials plain. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 2.5/3.5/3/3.5/2.5 = 3.00. Largest discrepancy: Huge red auditorium gable behind facade; 41ft domed tower proportions wrong. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: too-big — cap stands; 17x30 m theater inset offset toward the NRHP point within the merged-block footprint, position approximate.

## Fix round (stage 6, 2026-12-31)

Footprint-capped (too-big merged block): mosque dome made rounder/taller to the documented 41 ft tower (total 12.5 m, was 12.9 m), crenellation and corner finials enlarged, rear auditorium elevation windowed. Historic facade/tower dominate the inset; cap stands.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
