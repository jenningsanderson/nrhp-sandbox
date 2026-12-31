---
nrhp_ref: '86002155'
name: Twin Falls Bank and Trust Company Building
state: idaho
county: twin-falls
city: Twin Falls
address: 102 Main Ave. S
gers_id: 8ff07ad5-6902-4108-8c79-2a0bfa0a2d95
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.470114875
lat: 42.55544835
eave_height_m: 8.4
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002155
sculpt: sculpt.py
anchor:
  lon: -114.470114875
  lat: 42.55544835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000758f6cae1a9e5cc00c16985f17474540a1d56e60179e5cc0d33da18d12474540207fc40a129e5cc0f2c7597d1a474540bf982d59159e5cc02ca0504f1f474540758f6cae1a9e5cc00c16985f17474540
  bbox:
  - -114.4703785
  - 42.5552537
  - -114.4698512
  - 42.555643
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

# 86002155 — Twin Falls Bank and Trust Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Twin Falls Bank and Trust, 102 Main Ave S: two-story, original 1909-10 steel/Bedford-stone ashlar section three bays Main, five bays Shoshone, two-bay 1956 SE addition repeating fenestration, 1978 concrete/glass addition perceived separate; all flat roofs. Classical detailing: Doric columns/denticulated entablatures over entrances, denticulated cornice with carved medallion frieze, outset belt course, deep reveals, lower rusticated/upper flush stone, 1917 corner clock below belt course, large fixed first-floor panes with transoms, Chicago windows second Main, single one-over-one second Shoshone. Photos from north/corner.

## Match decision

Chosen 8ff07ad5 v1 score30.6 dist9.4m area877.0m2 38.0x23.2m, nearest defensible <=25m at Main/Shoshone; near-duplicate 2b0ebe70 849.8m2 rejected as same building variant. Footprint includes 1978 glass addition; modelled original+1956 stone inset, footprint_problem too-big. Beige stone baseColor.
Anchor = footprint ring vertex-mean (-114.470114875, 42.55544835), never the NRHP point
(-114.46986445099998, 42.55562426400007).
Overture 2026-12-16.0, GERS 8ff07ad5-6902-4108-8c79-2a0bfa0a2d95 v1, score 30.6,
dist 9.4m, area 877.0m2.
footprint_problem: too-big

## Model / rounds / palette / heights

1. Massing: footprint-rooted 27.0x19.0 m model on footprint axes
   (u/front width at 45.1°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Inset original+1956 only at documented bay counts (3 Main front, 5 Shoshone side + 2-bay addition marked by a pilaster); rusticated lower (roof-mat overlay) / flush upper stone, outset belt course, denticulated cornice with medallion frieze discs, Doric entrance columns + entablatures, Chicago windows front, 1/1 side, visible corner clock discs on a projecting corner block; rear/west fenestrated. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: too-big — cap stands; 15x22 m original+1956 inset in the footprint that also includes the 1978 glass addition (omitted as a separate-perceived section).

Heights eave 8.4 m / total 8.9 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.8, 0.76, 0.68, 1], roof [0.42, 0.4, 0.38, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture ashlar.
Gaps: 1978 glass addition omitted as separate-perceived section; clock as small disc, lettering/signs not modelled; flat slab roof. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 3/3/2.5/3.5/2.5 = 2.90. Largest discrepancy: Bay counts inflated and Classical stone detail/clock missing; oversize footprint. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: too-big — cap stands; 15x22 m original+1956 inset in the footprint that also includes the 1978 glass addition (omitted as a separate-perceived section).

## Fix round (stage 6, 2026-12-31)

Footprint-capped (too-big, includes 1978 addition): Doric entrance columns enlarged with capitals under their entablatures, corner clock enlarged in pale trim with hands on both faces, medallion frieze/belt course/denticulated cornice retained; original+1956 stone block only, 1978 addition not modelled. Cap stands.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
