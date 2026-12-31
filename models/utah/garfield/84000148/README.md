---
nrhp_ref: 84000148
name: Panguitch Carnegie Library
state: utah
county: garfield
city: Panguitch
address: 75 E. Center St.
gers_id: 92e6638a-0fd3-4287-a179-a348d664a765
overture_version: 3
status: finished
held_reason: null
lon: -112.4345061
lat: 37.8229847
eave_height_m: 5.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000148
anchor:
  lon: -112.4345061
  lat: 37.8229847
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000097cd774bcd1b5cc0386ff7cd58e94240cba6b79ad01b5cc0793073cb58e9424036e7e099d01b5cc0862c1c5256e94240020ea14acd1b5cc0456ba05456e9424097cd774bcd1b5cc0386ff7cd58e94240
  bbox:
  - -112.4346072
  - 37.8229468
  - -112.434405
  - 37.8230226
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000148 — Panguitch Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Panguitch Carnegie Library (c.1918), 75 E Center St: one-story rectangular brick, raised basement, flat roof, symmetrical facade, raised central entrance between two 3-panel window bands with elliptical transoms/stickwork, decorative ledges on brackets, paired basement double-hung windows, dark-brick relieving arches, brick-and-frame frontispiece with piers, truncated frame piers, dentilled entablature (Section 7; Photos pp.1-2 viewed).

## Match decision

Point-in-footprint 92e6638a score 90, 148 m2; named Panguitch Social Hall candidate west is the neighbouring hall, rejected. Anchor verified.
Anchor = footprint ring vertex-mean (-112.4345061, 37.8229847), never the NRHP
point [-112.43442508099997, 37.82297980900006]. Footprint 148.2 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 5.4 m, total 6.0 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

spurious porch canopy/deck/rail removed; symmetrical facade rebuilt: raised central entrance with steps, frontispiece piers + entablature, flanking 3-panel window bands with elliptical transoms, paired basement windows, relieving-arch side/rear windows, dentilled entablature, flat roof.

## Judge reviews

# Judge — 84000148 (UT-7, garfield)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/2.5/2/3.5/4.5 = 3.20
Verdict: HELD
footprintProblem: none

Largest discrepancy: Spurious porch canopy across facade; raised central entrance, 3-panel elliptical-transom window bands, frontispiece/piers and dentilled entablature missing.

Fix instructions: Remove canopy, build symmetrical facade: raised central entry, flanking 3-panel bands with elliptical transoms, basement paired windows, relieving arches, dentilled entablature, flat roof.

## Re-judge (stage 5)

Re-judge scores: 3.5/3/3.5/4/4.5 = 3.70
Verdict: PASS
Largest discrepancy: Entrance steps appear detached below raised basement in render and one 3-panel band is partly obscured by roof-triangle render artifact; elliptical transom reads as fan.
footprintProblem: none
Regression check: Facade windows/bands regular and symmetrical in sculpt; steps floating in render noted; flat roof correctly flat; frontispiece/piers/entablature silhouette present.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Verified point-in-footprint, brick texture/palette, raised central entry, 3-panel elliptical-transom bands, basement pairs and dentilled entablature meet pass bar.
