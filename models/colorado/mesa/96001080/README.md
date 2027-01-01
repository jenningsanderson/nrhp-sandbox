---
nrhp_ref: 96001080
name: Fruita Museum
state: colorado
county: mesa
city: Fruita
address: 432 E. Aspen
gers_id: 8f2391b0-1663-485d-85de-10de42b07f6e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.72956175
lat: 39.1497185
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001080
sculpt: sculpt.py
anchor:
  lon: -108.72956175
  lat: 39.1497185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003AF6A22CB22E5BC0152BB4BD279343401DE6CB0BB02E5BC04BE251CF27934340945EE51AB02E5BC019F0E8352C934340B16EBC3BB22E5BC0E3384B242C9343403AF6A22CB22E5BC0152BB4BD27934340
  bbox:
  - -108.7296285
  - 39.1496503
  - -108.729495
  - 39.1497867
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 4.0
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

# 96001080 — Fruita Museum

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Fruita Museum one-story masonry full basement irregular fieldstone/sandstone, main 26x21ft wing, stripped log/plank asphalt roof center north gable, sandstone lugsills/lintels Museum carved, casements steps ramp.

## Match decision

assumptive nearest score27 dist13m 168m2; flagged.
Chosen GERS `8f2391b0-1663-485d-85de-10de42b07f6e` v4, score 27.0, dist 13.0 m,
area 168 m², margin 21.5, sources Microsoft ML Buildings, Overture height 3.3757965564727783, name None, evidence ['dist 13.0m'].
Anchor = footprint ring vertex-mean (-108.72956175, 39.1497185), never the NRHP point [-108.72977583399995, 39.14966412100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.9×11.2 m block (u at -88.8°, front +v), gable_u roof, 1 story.
2. Openings/features: 3 front/back bays, 2 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 3.8 m / total 6.4 m — Overture 3.38m ~eave; ridge form.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 96001080 Fruita Museum (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/4/3.5 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: fieldstone masonry palette good but main/wing and center north gable simplified; casements and carved Museum lintel weak/absent
footprintProblem: none — assumptive match
