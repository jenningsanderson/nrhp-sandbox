---
nrhp_ref: '93001094'
name: Poteau Work Center
state: arkansas
county: scott
city: Waldron
address: Poteau Work Center Access Rd., off AR 80
gers_id: 93287cca-9cb9-440c-aa42-bd53a861ed0d
overture_version: 4
status: finished
held_reason: null
lon: -94.0686211
lat: 34.8944713
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001094
sculpt: sculpt.py
anchor:
  lon: -94.0686211
  lat: 34.8944713
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000037b4b74a668457c06c770fd07d72414098b1570e638457c0ebe6e26f7b724140f7d33549628457c07e3e25427e724140cc762a85658457c000cf51a28072414037b4b74a668457c06c770fd07d724140
  bbox:
  - -94.0687434
  - 34.894392
  - -94.0684989
  - 34.8945506
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001094 — Poteau Work Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos in Text PDF viewed where present; Photos PDF returned a placeholder image, not digitized separately)

c.1939 CCC two-story wood-frame rectangular work center / repair shop, large gabled roof running east-west covered with composition shingles, corresponding garage doors on northern and southern sides, multiple window sets on all sides (no original windows remain), brick enclosed flue on west end, novelty siding, concrete foundation, asphalt roof material listed. Section 7 text read; exterior photos are inside Text PDF, Photos PDF placeholder - bay counts inferred from shop function, flagged.

## Match decision

Chosen score 90.0 point-in-footprint, area 206 m2, margin 70.9. 19.7x10.4 m rectangle, long axis -24 deg; gable ridge along long axis.
Chosen GERS `93287cca-9cb9-440c-aa42-bd53a861ed0d` v4, score 90.0, dist 0.0 m,
area 206 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-94.0686211, 34.8944713), never the NRHP point
(-94.06857832399999, 34.894445122000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.7×10.4 m frame (u at -24.0°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign panel as documented; lettering not modelled.

Heights eave 5.6 m / total 8.2 m. Eave 5.6 m/ridge 8.2 m from two-story shop form; Overture height 4.0 m appears low for two stories and was not used.
Gaps/inference flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
for a held candidate, with gaps flagged rather than filled from imagery.

## Judge reviews

# Judge - scott/93001094

Scores: 4/3/3/3/5 = 3.6
Verdict: PASS
Largest discrepancy: window bay counts are inferred - nomination says only 'multiple window sets on all sides' with no counts, and garage doors are modelled as plain large doors
footprintProblem: none

Massing/roof: two-storey rectangular shop, large gable along the long (E-W) axis, correct. Openings: corresponding garage doors N/S plus regular window sets all sides; counts unverifiable from text (flagged). Features: brick enclosed flue on west end present; little else documented. Materials: novelty-siding texture with brown tone inferred, composition-shingle roof, concrete foundation band. Footprint: point-in-footprint, 206 m2, margin 70.9 - excellent fit. Regression/detail: windows regular, no invented dormers/signage; flue silhouette correct.

Evidence: nomination Section 7 text and photos in Text PDF from sculptor cache cache-scott-newton (Photos PDFs are placeholders, not digitized separately); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with README evidence summary. Pass bar: mean>=3.5, none<3, footprint>=3. Independent judge, did not sculpt; sculpt.py not edited.
