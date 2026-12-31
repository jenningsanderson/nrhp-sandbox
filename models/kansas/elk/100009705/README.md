---
nrhp_ref: '100009705'
name: Elk Falls High School Gymnasium
state: kansas
county: elk
city: Elk Falls
address: 1014 Montgomery
gers_id: 29ebc425-ea8a-4532-a678-b14dba120ee5
overture_version: 2
status: finished
held_reason: null
lon: -96.1942841
lat: 37.3738638
eave_height_m: 3.7
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009705.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009705.pdf
  kshs_nomination: https://www.kshs.org/resource/national_register/nominationsNRDB/ElkCo_ElkFallsHSGymnasium_listed_01052024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009705
sculpt: sculpt.py
anchor:
  lon: -96.1942841
  lat: 37.3738638
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f6d03e56700c58c0ca479c5fdeaf4240f6d03e56700c58c0f846be5cd5af4240ce8b135f6d0c58c0f846be5cd5af4240ce8b135f6d0c58c0ca479c5fdeaf4240f6d03e56700c58c0ca479c5fdeaf4240
  bbox:
  - -96.1943565
  - 37.3736988
  - -96.1941755
  - 37.3739738
publishable: true
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009705 — Elk Falls High School Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1935 WPA poured-concrete Art Deco gym 94x62ft, arched catenary roof asphalt/tar, 12ft walls, pilasters ~6ft S/E/W, 22 metal-casement single-pane windows, E/W 9 high windows +1 small N + double doors 15ft from N, S centred 16x9ft ticket/vestibule jut, paired single doors, metal awning, HIGH SCHOOL GYMNASIUM relief above, semicircular S/N roofline, N 2 windows. KSHS nomination text+aerial viewed; photo pages not in PDF.

## Match decision

Chosen GERS `29ebc425-ea8a-4532-a678-b14dba120ee5` v2, score 90.0, dist 0.0 m,
area 489.7 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in-footprint margin76.9 area489.7m2 vs 94x62ft=541m2, 16.0x30.4m bbox long N-S matches S short facade.
Anchor = footprint ring vertex-mean (-96.1942841, 37.3738638), never the NRHP point [-96.19425199999995, 37.37375300000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.0×30.4 m bbox on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/turret/steps/sign bands as documented;
   lettering not modelled.

Heights eave 3.7 m / total 7.6 m from nomination form and
photo proportion (see sculpt.py). Gaps/inference flagged in match decision;
unseen elevations follow the documented rhythm. Mapillary not used — nomination
text/photos (KSHS where NPS not digitized) were sufficient.

5. Stage-5 fix (judge HELD 3/3/3/4/3=3.2): semicircular end walls closed with fan triangles under arched roof at both ends; side-door/window rhythm respaced clear of ninth window; inferred south main-wall windows removed; relief sign band lowered/widened above vestibule. Regression check vs stage-3: no complexity added without evidence; window regularity preserved. Verified no-arg run writes candidate.gltf = rounds/stage-5.gltf; render viewed.

## Judge reviews

# Independent judge — 100009705

Scores: 3/3/3/4/3 = 3.2
Verdict: HELD
Largest discrepancy: semicircular south/north end walls are not closed above the eave - render shows an open white void under the arched roof at the south facade
footprintProblem: too-small

Evidence: KSHS Section 7 + aerial (cache-ks2-6; photo pages not in PDF) vs candidate render.
Massing/roof 3: long concrete box, segmented catenary/barrel asphalt roof, 12ft walls and centred south ticket/vestibule jut correct in kind; end gable closure missing.
Openings/bays 3: nine high windows per E/W side, side double doors near north, paired south doors with ticket window, two north windows; side door overlaps the ninth-window rhythm and south main-wall windows are inferred. Windows regular, no overlap regression beyond door bay.
Features 3: pilasters S/E/W, metal awning, steps and relief sign band present; HIGH SCHOOL GYMNASIUM lettering not modelled and band sits high/behind vestibule. No chimneys/dormers documented.
Materials/color 4: poured-concrete walls and dark asphalt/tar roof match text.
Footprint fit 3: score90 point-in-footprint and long N-S axis correct, but 16.0x30.4m/489.7m2 is narrower and smaller than documented 62x94ft/541m2.
Regression/detail: pilaster rhythm regular; arched silhouette correct, end-wall void is the defect.

## Independent re-judge (stage-5)
Final scores: 4/3.5/3.5/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Footprint remains too small/narrow (16.0x30.4 m vs documented 62x94 ft); model geometry is now sound but rooted in the undersized outline, and HIGH SCHOOL GYMNASIUM relief lettering is unmodelled.
footprintProblem: too-small
Critique: Semicircular end walls are closed with fan triangles under the segmented catenary/barrel roof at both ends — stage-3 void fixed; side door/window rhythm respaced, inferred south windows removed, sign band lowered above centred ticket vestibule. Pilasters, high side windows, metal awning, poured-concrete/dark asphalt palette match. Regression/detail: pilaster/window regularity preserved, arched silhouette correct, no invented chimneys/dormers. Candidate == rounds/stage-5.gltf verified.
