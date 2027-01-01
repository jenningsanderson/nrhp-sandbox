---
nrhp_ref: '85000932'
name: Citizens Banking Company
state: georgia
county: appling
city: Baxley
address: 112-116 N. Main St.
gers_id: c15a6801-0880-47c3-89c4-6c96e6826b0c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.34871648
lat: 31.77741178
eave_height_m: 8.4
total_height_m: 9.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000932.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000932.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000932
sculpt: sculpt.py
anchor:
  lon: -82.34871648
  lat: 31.77741178
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000600000019051c9d4e9654c025896f7209c73f40e8717385529654c053019c830cc73f40a07a5a34539654c0f9c08eff02c73f4076b691fc529654c08ece54e300c73f404ed026874f9654c03106d671fcc63f4019051c9d4e9654c025896f7209c73f40
  bbox:
  - -82.3488284
  - 31.7772895
  - -82.3485482
  - 31.7775347
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000932 — Citizens Banking Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 2/3/2/3/4 = 2.80 HELD (JUDGE.md, footprintProblem: none); stage-5 fix awaiting re-judge.

## Evidence

1911/12 two-story ochre-brick (Flemish bond) trapezoidal bank, 60ft Main St facade, oblique clipped-corner banking entrance with pedimented parapet tablet 'Citizens Banking Company 1911', large display windows and two arched cast-concrete entrances on Main, segmental-arched 2/1 sash with keystones/sills giving rhythm to south/east facades, bracketed cornice. Photo 1 corner/Main+south viewed.

## Match decision

Chosen score 39.5, dist 0.5m, area 484.2m2, margin 2.4 over 779.5m2 neighbour; trapezoidal outline with clipped corner converges with nomination plan, so chosen despite thin margin. Identity flagged for margin.
Chosen GERS `c15a6801-0880-47c3-89c4-6c96e6826b0c` v1, score 39.5, dist 0.5 m,
area 484.2 m², Overture height None, sources ['OpenStreetMap'].
Identity confidence: score>=34 but thin margin, plan convergence.
Anchor = footprint ring vertex-mean (-82.34871648, 31.77741178), never the NRHP point [-82.34858158499998, 31.77734821200005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 76.5°), roof/tower/portico massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices/parapets, chimneys, porch/portico/steps, dormers/discs as documented; lettering not modelled.
5. Fix (judge largest): dark hip-reading cap replaced by light flat roof cap with parapet+coping segments following trapezoidal clipped-corner plan, clipped-corner tablet rebuilt as diagonal parapet panel (to 9.72 m) over enlarged oblique arched entrance, Main display windows enlarged.

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: tablet lettering not modelled; Flemish bond palette-only; thin-margin match flagged.
Mapillary not used — NPS text/photos
were sufficient, or (courthouses) photos not digitized and labelled text-only.

## Judge reviews

# Judge review - 85000932 (Georgia j-ga12, independent judge, local only)

Scores: 2/3/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: flat/parapet roof renders as a huge hip pyramid and clipped-corner pedimented tablet entrance is mangled
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga12 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Two-story trapezoidal mass and segmental-arched sash rhythm on Main/south facades are attempted against Photo 1, with arched entrances present. Bracketed cornice, large display windows, oblique clipped-corner banking entrance and 'Citizens Banking Company 1911' tablet do not read; ochre Flemish-bond brick is palette-only. Thin margin (39.5, margin 2.4) but trapezoidal clipped-corner plan converges with nomination, so footprint fits.
Regression/detail check: Arched windows regular; no lettering invented, tablet absent rather than faked. Flatten roof/parapet and clarify corner entrance.

## Re-judge — rj-ga12 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/2/2/3/4 = 2.8
Verdict: HELD
Largest discrepancy: Light flat cap still reads as a pale pyramid, the clipped-corner pedimented tablet/oblique entrance is mangled at the render edge with floating strips, and the long facade is effectively blank.
footprintProblem: none

Evidence: Re-read Section 7 in cache-ga12 (two-story trapezoidal brick/concrete bank, 60 ft Main facade, oblique clipped-corner banking entrance with pedimented parapet/tablet, large display windows and two arched entrances, segmental-arched 2/1 sash with keystones/sills on south/east, bracketed cornice, ochre Flemish-bond brick) and viewed Photo 1. Fresh render /tmp/rj-ga12/85000932-cand.png viewed vs stage-3; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — trapezoidal two-story mass and parapet/coping following the clipped plan are correct, but triangulated flat cap shades as a pyramid. Openings/bays 2 — only a few segmental windows read on the short facade; display windows/arched entrances are on the far/mangled edge and the long elevation is blank/clipped. Features 2 — diagonal tablet panel and enlarged corner arch are coded, tablet lettering correctly not faked, but neither tablet nor bracketed cornice reads. Materials/color 3 — ochre brick palette plausible, Flemish bond palette-only. Footprint fit 4 — thin margin (39.5, margin 2.4) but trapezoidal clipped-corner plan converges with nomination.
Regression/detail check: Arched windows regular where visible, no lettering invented; floating strips at clipped corner are a detail regression to remove. Next fix: flatten cap shading, rebuild clipped-corner entrance/tablet cleanly, and populate Main/south/east fenestration so it renders.
