---
nrhp_ref: 90001503
name: Florissant School
state: colorado
county: teller
city: Florissant
address: 2009 Co. Rd. 31
gers_id: cf2d12ff-bbfb-4f54-9e38-1c1bd8507e64
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.29576069999999
lat: 38.94851985
eave_height_m: 3.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001503.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001503.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001503
sculpt: sculpt.py
anchor:
  lon: -105.29576069999999
  lat: 38.94851985
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000075bc13fdeb525ac07016e5886b794340203c7f7fef525ac07016e5886b794340203c7f7fef525ac0e94482a96679434075bc13fdeb525ac0e94482a96679434075bc13fdeb525ac07016e5886b794340
  bbox:
  - -105.2958678
  - 38.9484455
  - -105.2956536
  - 38.9485942
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001503 — Florissant School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; assumptive nearest beyond score/distance rule. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1887 one-story gabled frame L-plan school one room 36'6x34'5 rock/mortar foundation red brick chimney pine/fir siding wood shingles, original bell two-story bell tower near entry pyramidal roof spire, original double-hung arched pediment molding windows, 1889 east addition room 13x26ft+stage similar materials, small gable coal building north contributing not modelled. Photo 1 viewed white L school steep gables bell tower spire chimney arched windows.

## Match decision

Chosen GERS `cf2d12ff-bbfb-4f54-9e38-1c1bd8507e64` v2, score 5.5, dist 34.5 m,
area 306 m², sources OpenStreetMap, Microsoft ML Buildings. score5.5 dist34.5m nearest, footprint 306m2 18.5x16.4m vs L-plan school+addition envelope plausible; assumptive nearest beyond rule flagged identity held.
Anchor = footprint ring vertex-mean (-105.29576069999999, 38.94851985), never the NRHP point
(-105.29527252799994, 38.94835606400005).

## Model / stages / palette / heights

1 L-plan gable school main+ east addition; 2 arched windows door; 3 two-story bell tower pyramid spire brick chimney. Palette white siding dark shingle.

Heights eave 3.6 m / total 6.4 m: Eave 3.6/total 6.4m, tower 8.6m+spire photo.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 90001503 Florissant School (teller, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/2.5/2/3/2.5 = 2.60
Verdict: HELD
Largest discrepancy: L-plan steep gables present but intersecting roofs garble, two-story bell tower lacks pyramidal spire (plain pillar), and arched windows are sparse/red.
footprintProblem: too-big

Nearest footprint identity unverified, envelope larger than text L-plan, beyond score/distance rule. White siding palette plausible.
