---
nrhp_ref: 06000081
name: Bates School
state: arkansas
county: scott
city: Bates
address: 1074 Bates School Rd.
gers_id: dc7d73d1-ae6e-472e-8ca4-c1976ad156ff
overture_version: 4
status: held
held_reason: 'identity held: see README match decision'
lon: -94.381787
lat: 34.9069893
eave_height_m: 7.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000081
sculpt: sculpt.py
anchor:
  lon: -94.381787
  lat: 34.9069893
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000039b5334c6d9857c06a1261681a7441404f75c8cd709857c069caa9f81a744140a2cf4719719857c00140040b167441408c0fb3976d9857c00188bb7a1574414039b5334c6d9857c06a1261681a744140
  bbox:
  - -94.381903
  - 34.9069055
  - -94.381671
  - 34.9070731
publishable: false
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000081 — Bates School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos in Text PDF viewed where present; Photos PDF returned a placeholder image, not digitized separately)

1916-17 rectangular two-story red brick school, hip roof, stone foundation, front/north facade 60 ft with central double doors (each 3 ft), 8-pane transom, brick arch, seven steps, flanked by two 4/4 double-hung windows, four windows second floor. East/west sides 50 ft: four windows first floor, five second (fifth stair window), side door at south end reached by nine steps. South rear: eight evenly spaced windows over two floors, full-height doorway below grade, basement windows. Small louvered wood cupola approx 5x5x10 ft centered above front door, decorative metal roof and spire. Photos: south and south/west elevations viewed; Photos PDF placeholder.

## Match decision

Assumptive identity_held: nearest candidate score 15.5, dist 24.5 m (<=25 m), address 1074 Bates School Rd; 19.6x16.7 m / 328 m2 vs documented 60x50 ft (18.3x15.2 m, 278 m2) - size convergence supports it, margin 15.5 over next candidate at 65 m.
Chosen GERS `dc7d73d1-ae6e-472e-8ca4-c1976ad156ff` v4, score 15.5, dist 24.5 m,
area 328 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.3817870, 34.9069893), never the NRHP point
(-94.38156007599997, 34.90671136700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.6×16.7 m frame (u at -5.6°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign panel as documented; lettering not modelled.

Heights eave 7.8 m / total 10.6 m. Eave 7.8 m/total 10.6 m (cupola to approx 12.2 m) from two-story form, documented cupola size and photo proportion.
Gaps/inference flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
for a held candidate, with gaps flagged rather than filled from imagery.

## Judge reviews

# Judge - scott/06000081

Scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: assumptive identity_held match (score 15.5, 24.5 m) and footprint 328 m2 vs documented 60x50 ft (278 m2); front first floor modelled with four windows where text gives two flanking the doors
footprintProblem: too-big

Massing/roof: two-storey hip roof with centred cupola above front door matches text/photos. Openings: side 4-below/5-above and rear 4x2 rhythms correct; front first-floor count over-modelled (see largest discrepancy). Features: louvered cupola with pyramid metal roof and spire finial (not a statue), steps, foundation band present; brick arch/transom simplified. Materials: red-brick wall texture, dark roof, stone foundation band correct. Footprint: size convergence with 60x50 ft and margin over next candidate support the assumptive match, but identity remains held and polygon is ~18% large. Regression/detail: regular window grid retained, cupola silhouette correct, no invented chimneys.

Evidence: nomination Section 7 text and photos in Text PDF from sculptor cache cache-scott-newton (Photos PDFs are placeholders, not digitized separately); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with README evidence summary. Pass bar: mean>=3.5, none<3, footprint>=3. Independent judge, did not sculpt; sculpt.py not edited.
