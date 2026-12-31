---
nrhp_ref: 85001320
name: Scranton House
state: new-hampshire
county: sullivan
city: Goshen
address: Brook Rd.
gers_id: 596f7584-0532-47e6-b440-0425dd6806df
overture_version: 2
status: finished
lon: -72.1299491
lat: 43.3124613
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001320.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001320.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001320
sculpt: sculpt.py
anchor:
  lon: -72.1299491
  lat: 43.3124613
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000618907944d0852c029a787b201a845405e297057540852c09aaa20ab00a845401c23d923540852c0bf16aa51fea74540358584de510852c01371299dfea74540adb882b7510852c0a245b6f3fda74540dd3fbbe8500852c0cbf27519fea745409b3924b5500852c03df60e12fda74540d8bc056d4d0852c05bc70270fda74540618907944d0852c029a787b201a84540
  bbox:
  - -72.1301478
  - 43.3124106
  - -72.1297257
  - 43.3125518
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 91b43ba4-17e2-4eb4-9131-0676409844f7
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001320 — Scranton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1850 1.5-story dwelling 53x43ft 7x3 bays gable, 12/12 sash plain surrounds, central door 3-pane sidelights granite steps, west-end entrance, clapboard over plank, cut granite foundation, exposed chimney east end, rear shed dormer; ell+garage 41x28ft 5x2 recessed 16ft, 3 overhead garage doors. Photo: long south front, garage ell left/west, chimney east.

## Match decision

Chosen 596f7584 (4th by score, all 30.0 polygon-overlap in 85-acre parcel; NRHP point is parcel-scale, dist77.5m not building-scale) area379m2 complex outline with south recess matching main+recessed ell/garage; assumptive identity_held. Rejected 69a0abcf 199m2 rectangle (main only, no ell recess), 3479b568 165m2 (barn-scale NW), cbe21d72 181m2 far east separate house.
Anchor = footprint ring vertex-mean (-72.1299491, 43.3124613), never the NRHP point [-72.12994616710186, 43.31171005784111].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs per nomination dimensions, u at 0.5°.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: chimneys, bands, steps, dormers/porch/tower detail as documented; lettering not modelled.
5. Fix round (stage-5, awaiting re-judge): west-end entrance added on exposed main west wall with granite steps; 16 ft (4.9 m) ell/garage recess sharpened with corner boards, ell foundation band and regular garage transoms; rear shed dormer narrowed 3.2→2.4 m.

Heights eave 3.6 m / total 7.4 m (1.5-story, 43ft depth steep gable from photo; eave/ridge estimated). Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 85001320 Scranton House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Add west-end entrance and differentiate ell/garage recess (16 ft) more clearly from the main block.
footprintProblem: complex

Main block dimensions match 53x43 ft nomination; 7-bay south front with central door/sidelights, shutters, east-end chimney and rear shed dormer present.
Ell/garage with three overhead doors recessed west, as documented.
Rear dormer is very wide; west-end entrance missing; white/black palette correct.
Complex parcel outline with south recess supports identity; assumptive within 85-acre parcel.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Rear shed dormer still reads as a raised gablet/cupola in silhouette; verify its documented shed form.
footprintProblem: complex
Independent re-judge: west-end entrance with steps is present, the 16 ft ell/garage recess and regular garage transoms read clearly, and dormer narrowing helps vs stage 3.
Main/ell dimensions and 7-bay south front match nomination; complex outline supports identity despite parcel-scale match.
Mean improves 3.20 -> 3.60 and clears the pass bar.
