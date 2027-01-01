---
nrhp_ref: '82002412'
name: DeLoach, George W., House
state: georgia
county: evans
city: Hagan
address: S. Railroad Ave., and Strickland St.
gers_id: a0715997-b94a-48c4-bcd3-595af27e1015
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.93333715
lat: 32.15528755
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002412.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002412.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002412
sculpt: sculpt.py
anchor:
  lon: -81.93333715
  lat: 32.15528755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009a3b9fa6bb7b54c0abcc94d6df1340406b44d554bb7b54c0ca7be6f6dc134040592437d4b97b54c0acbe5f71dd1340404d17bdaeba7b54c031282e22e51340402edb98e8bd7b54c0a32bc71ae41340409f7f715fbd7b54c094d27d4adf1340409a3b9fa6bb7b54c0abcc94d6df134040
  bbox:
  - -81.9334661
  - 32.1551808
  - -81.9332171
  - 32.1554301
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002412 — DeLoach, George W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: HELD by independent judge (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence

George W. DeLoach House (1896): two-story Victorian Eclectic, multi-gabled balloon frame, weatherboards, brick pier foundation with brick lattice infill front, two-story porch wrapping front and part of both sides with sawn/turned woodwork, lattice frieze, turned balusters/supports, rear wing with one-story porch, three interior corbeled chimneys, 5V crimp tin roof, 1/1 sash, bay window + large stained-glass front window, lighted door with transom/sidelights. Photo 1 (front facade, photographer facing southeast) viewed.
NPS PDFs fetched cache-first into tranche cache-ga9 (sequential, paced; no 429).
Mapillary not used — NPS text/photos sufficient except where photos not digitized (flagged above).

## Match decision

Chosen GERS `a0715997-b94a-48c4-bcd3-595af27e1015` v4, score 38.9, dist 1.1 m,
area 398.8 m², sources Microsoft ML Buildings.
Score 38.9, dist 1.1m, area 398.8m2 (house+wrap porch), margin 32.9 over 110.3m2 outbuilding-scale candidate. Identity confident.
Anchor = footprint ring vertex-mean (-81.93333715, 32.15528755), never the NRHP point
(-81.93324509199994, 32.155373799000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.4×18.9 m frame (u at 100.7°, front at +v),
   roof/porch/addition massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: columns/rails/bands/chimneys/steps and documented features; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): shrank main block 18×12→15×9.5 m, replaced big hip with main+front cross gables + rear-ell gable (multi-gabled silhouette), enlarged two-story wrap porch (front+sides, turned supports/rails/frieze), bay and stained-glass window, deepened weatherboard/tin; footprint unchanged.
   Regression check vs stage-3: no unevidenced complexity added; openings remain regular.

Heights eave 6.4 m / total 9.8 m from story count and photo proportion
(see sculpt.py SPEC note). Palette/texture `weatherboard` from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Simplified details are noted inline in sculpt.py comments.

## Judge reviews

# Judge review — 82002412 (independent judge j-ga9, separate from sculptor)

Scores: 3/3/3/3/3.5 = 3.1
Verdict: HELD
Largest discrepancy: multi-gabled Victorian Eclectic silhouette is flattened into a big hip roof; two-story wrap porch, sawn/turned woodwork, bay and stained-glass windows do not dominate as in Photo 1
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Stage-3 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7 and cache-ga9 photos where digitized. Sculpt.py not edited.

Section 7 + Photo 1 viewed. Cross gable, rear ell, two-level porch decks/supports/rails, bay, stained-glass window, three chimneys and foundation band are coded, but main block/roof are overscaled and side walls blank. Match confident enough (38.9, 1.1 m, margin 32.9). Regression/detail: front bays regular; chimney count right, dormers/signage none documented; porch ornament simplified to bands/rails.

## Re-judge — rj-ga9 (independent, separate from sculptor/fixer)

Final scores: 3.5/3/3/3/3.5 = 3.2
Verdict: HELD
Largest discrepancy: side walls remain blank and the big grey roof still flattens the multi-gabled Victorian Eclectic silhouette; sawn/turned porch woodwork simplified to bands/rails
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified identical to rounds/stage-5.gltf (md5) and rendered with pipeline/render_gltf_png.py; compared with stage-3 render, nomination Section 7 and cache-ga9 photos (80001018 text-only, photos not digitized). Sculpt.py not edited.

Stage-5 fix verified vs stage-3: main block shrunk, hip replaced by main+front cross gables and rear-ell gable, two-story wrap porch/bay/stained-glass window enlarged. Regression/detail: front bays regular, chimney count documented (three), no dormers/signage. Match confident enough (38.9, 1.1 m, margin 32.9); below pass on openings/features relief, not footprint.
