---
nrhp_ref: '83000292'
name: Kunze, Rudolf, Barn
state: idaho
county: twin-falls
city: Buhl
address: NE of Buhl
gers_id: 21b79d3b-e46e-4c7b-8c20-255dc1ca4c88
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.712647
lat: 42.584843
eave_height_m: 4.4
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000292
sculpt: sculpt.py
anchor:
  lon: -114.712647
  lat: 42.584843
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cfc0c8cb9aad5cc0f67ccd72d94a4540cfc0c8cb9aad5cc070ce88d2de4a4540098b8a389dad5cc070ce88d2de4a4540098b8a389dad5cc0f67ccd72d94a4540cfc0c8cb9aad5cc0f67ccd72d94a4540
  bbox:
  - -114.712721
  - 42.584761
  - -114.712573
  - 42.584925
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

# 83000292 — Kunze, Rudolf, Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate);
no stage-4 (judge gate scores stage 3; stage 5 is the first fix round).
Status held: stage-3 judge HELD (see Judge reviews); stage-6 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Rudolf Kunze Barn: rectangular two-story balloon-frame, flared gambrel roof, red-painted wood siding (original), white barge/corner boards and frames, tin over shingles, square cupola centred. East and west facades six fixed four-light windows each. South gable square hay hood, bottom-hinged hay door flanked by two four-over-four sash, sliding first-floor door with two fixed windows each side. North gable centre entrance, casement each side. No concrete foundation. Photo from southeast, silo left (not described in text).

## Match decision

REJECTED nearest f57f5d6e 99.8m2 near-square 10.1x9.9m as too small/square for rectangular gambrel barn. Chosen 21b79d3b v4 score20.7 dist19.3m area219.9m2 18.1x12.1m, assumptive <=25m, rectangular barn proportions; footprint_problem unsure-match.
Anchor = footprint ring vertex-mean (-114.712647, 42.584843), never the NRHP point
(-114.71253729699998, 42.58458873300003).
Overture 2026-12-16.0, GERS 21b79d3b-e46e-4c7b-8c20-255dc1ca4c88 v4, score 20.7,
dist 19.3m, area 219.9m2.
footprint_problem: unsure-match

## Model / rounds / palette / heights

1. Massing: footprint-rooted 12.1x18.1 m model on footprint axes
   (u/front width at 180.0°, centre offset CU=0.0, CV=0.0),
   roof/tower massing per nomination.
2. Openings/features: documented bay/window/door counts per Section 7/photos,
   plain dark sash (accent), no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, cupolas/silos
   as documented; lettering not modelled.

5. Stage-5 fix (2026-12-31, worker): Smooth flared gambrel with closed gable ends, centred square cupola with louvred faces; south square hay hood/bottom-hinged door flanked by sash, sliding door + windows below; six fixed windows each side regular and flush; white (trim-mat) barge/corner boards and frames. Ridge 10.8 m. Openings are plain dark sash (accent) built as quad strips — no fan X/star, no invented grids; roof slopes are single quads (no panel zigzag/slab dominance); explicit face normals so inset openings sit flush, not floating. footprint_problem: unsure-match — cap stands; assumptive rectangular-barn match after rejecting the nearer square footprint, identity/dimensions still to verify.

Heights eave 4.4 m / total 12.5 m from nomination form,
documented dimensions/stories and photo proportion.
Wall [0.62, 0.28, 0.22, 1], roof [0.58, 0.57, 0.55, 1], accent [0.1, 0.14, 0.18, 1] (dark sash), texture clapboard.
Gaps: No documented dimensions; silo in photo not in text, modelled plain cyl at gable side. Verify match. Mapillary not used — NPS text/photos were sufficient
(Rogerson photos are embedded in its Text PDF; its Photos PDF is a placeholder).

## Judge reviews

Stage-3 independent judge (2026-12-30): HELD, scores 2.5/2.5/2.5/3.5/2.5 = 2.70. Largest discrepancy: Assumptive barn match unproven; gambrel zigzag and open gable gaps. Full text in `JUDGE.md` (unchanged by the fix worker).

Stage-5 fix applied 2026-12-31 addressing the judge's fix instructions; awaiting independent re-judge. Quality remains held with the stage-3 scores above until re-judged — no new scores claimed. footprint_problem: unsure-match — cap stands; assumptive rectangular-barn match after rejecting the nearer square footprint, identity/dimensions still to verify.

## Fix round (stage 6, 2026-12-31)

True two-slope flared gambrel: steep lower slope (~58 deg, eave 4.4 to mid 7.5 m, inset 1.6 m) and shallower upper slope to ridge 10.7 m; silo (photo only) demoted. Match remains assumptive; cap stands.

Common stage-6 correction (all tranche 2-11 models): every planar wall/roof/gable quad is panelized into <=1.25 m coplanar panels and openings/outset bands sit prouder, so painter/centroid-sorted renders no longer mis-sort building-size quads as colliding slabs or triangular/floating openings (geometry unchanged, panels are not features); wall colour now reads via baseColorFactor (write_model stage=6, texture_from_stage=3, wall_color_from_stage=3) instead of beige textured default; plain flat/segmental sash, dark glazing accent [0.10,0.14,0.18], no X/star grids. Rendered 4 azimuths and compared with stage-5 and nomination evidence; no regression in massing/opening regularity. Status remains held pending independent re-judge; no new scores claimed.
