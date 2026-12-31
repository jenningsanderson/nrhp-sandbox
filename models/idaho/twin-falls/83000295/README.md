---
nrhp_ref: '83000295'
name: Dau-Webbenhorst Barn
state: idaho
county: twin-falls
city: Buhl
address: SE of Buhl
gers_id: 45e488f1-d8e0-4510-86d9-eaa3c00d505f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.740193
lat: 42.5780225
eave_height_m: 4.3
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000295
sculpt: sculpt.py
anchor:
  lon: -114.740193
  lat: 42.5780225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fe7f9c3061af5cc02c634337fb494540355d4f745daf5cc02c634337fb494540355d4f745daf5cc0fb761211fe494540fe7f9c3061af5cc0fb761211fe494540fe7f9c3061af5cc02c634337fb494540
  bbox:
  - -114.740307
  - 42.577979
  - -114.740079
  - 42.578066
publishable: false
footprint_problem: unsure-match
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

# 83000295 — Dau-Webbenhorst Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Dau-Wuebbenhorst Barn (nomination spelling Dau-Wuebbenhorst/Dau-Webbenhorst): rectangular two-story balloon-frame, flared gambrel tin roof, 8.5ft concrete foundation, 52ft long x 31.5ft wide x 34ft high, red wood siding. North and south facades six six-over-six sash each (south door southwest corner). West gable centre sliding door flanked by six-over-six sash, bottom-hinged hay door top with pointed hay hood; east gable same without hood/door. Two molded filigreed tin ventilators at roof ends. Photo from northwest.

## Match decision

Chosen 45e488f1 v4 score20.3 dist19.7m area179.7m2 18.7x9.6m: width matches documented 31.5ft exactly, length oversize; assumptive <=25m. Rejected nearer 94.4/34.8m2 fragments too small for 52x31.5ft barn. footprint_problem unsure-match.
Anchor = footprint ring vertex-mean (-114.740193, 42.5780225), never the NRHP point
(-114.74032347899998, 42.57780077900003).
Overture 2026-12-16.0, GERS 45e488f1-d8e0-4510-86d9-eaa3c00d505f v4, score 20.3,
dist 19.7m, area 179.7m2.
footprint_problem: unsure-match

## Model / rounds / palette / heights

1. Massing: footprint-rooted 9.6x15.8 m model on footprint axes
   (u/front width at 90.0°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Smooth flared gambrel tin roof, 8.5 ft concrete foundation band; six sash per long side regular and flush (south door at the corner bay); west sliding door flanked by sash with pointed hay hood over the hay door; east gable simplified as documented (no hood/door); two filigreed ventilators (lathe strips) at the roof ends. Ridge 10.4 m (34 ft). Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: unsure-match — cap stands; documented width matches, length modelled inside the oversize footprint, match/length still to verify.

Heights eave 4.3 m / total 11.9 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.62, 0.28, 0.22, 1], roof [0.58, 0.57, 0.55, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture clapboard.
Gaps: Documented 15.8m length modelled inside 18.7m footprint; verify match. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 2.5/2/3/3.5/2.5 = 2.70. Largest discrepancy: Assumptive match; gambrel zigzag, chaotic gable openings. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: unsure-match — cap stands; documented width matches, length modelled inside the oversize footprint, match/length still to verify.

## Fix round (stage 6, 2026-12-31)

True two-slope flared gambrel: steep lower slope (~60 deg, eave 4.3 to mid 7.2 m, inset 1.35 m) and shallower upper slope to ridge 10.35 m (34 ft documented); ventilators reseated, total lowered to 11.45 m. Six-per-side sash regular; match remains assumptive, cap stands.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
