---
nrhp_ref: '90001463'
name: Nashville American Legion Building
state: arkansas
county: howard
city: Nashville
address: AR 27 W of Main St.
gers_id: f55485bd-ebbb-47d1-a349-97d68a8f50e2
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -93.8506085
lat: 33.93355375
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001463.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001463.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001463
sculpt: sculpt.py
anchor:
  lon: -93.8506085
  lat: 33.93355375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000066834c32727657c01781b1be81f74040e9335651727657c09772bed87bf740402716f88a6e7657c0cdcd37a27bf74040a465ee6b6e7657c04ddc2a8881f7404066834c32727657c01781b1be81f74040
  bbox:
  - -93.8507274
  - 33.9334605
  - -93.8504896
  - 33.933647
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001463 — Nashville American Legion Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Nashville American Legion Building: single-story rubble stone (conglomerate 'natural aggregate') masonry, Craftsman influences, rectangular plan, small later rear shed, two exterior stone side chimneys opposite on E/W elevations, stone foundation, gable roof composition shingles; north front double-leaf Craftsman entry (3 vertical panes/leaf) + concrete stairs, facade 3 bays divided by four projecting stone buttresses, flanking 6/6 windows, box cornice with five exposed purlins, exposed rafters sides; E/W elevations 2 windows north + 3 south of chimney; south central single entry, shed west, one window east. Section 7 read; Photos PDF placeholder, text photos not rendered.

## Match decision

Chosen GERS `f55485bd-ebbb-47d1-a349-97d68a8f50e2` v4, score 27.0, dist 13.0 m,
area 423.9 m², sources Microsoft ML Buildings.
score 27.0, dist 13.0 m, area 423.9 m2, margin 6.8 over 22.9 m2 sliver; nearest <=25 m, large rectangular hall footprint fits single-story Legion hall; assumptive identity_held. 208 m2 neighbour east rejected (smaller, farther).
Anchor = footprint ring vertex-mean (-93.85060850, 33.93355375), never the NRHP point
(-93.85051468399996, 33.93375866100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.3×19.9 m frame (u at -1.9°), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: porch/chimney/bands/signage/identity features as documented.

Heights eave 4.2 m / total 7.0 m from nomination form and photo
proportion. Palette wall [0.62, 0.55, 0.45, 1], roof [0.42, 0.4, 0.38, 1], accent [0.3, 0.26, 0.2, 1], texture ashlar.
Gaps/inference: Identity assumptive; stone colour inferred; rear shed position approximate. Mapillary not used — NPS text/photo pages sufficient.

## Judge reviews

# Judge — 90001463 Nashville American Legion Building

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/4/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: near-square 21.3x19.9 m footprint makes the rectangular hall read squat/square, and rubble-stone texture/colour are generic
footprintProblem: none

Identity: identity_held: assumptive nearest 13.0 m, east neighbour rejected, f55485bd-ebbb-47d1-a349-97d68a8f50e2.

Critique: Single-storey gabled hall, north three-bay front with four stone buttresses, double-leaf entry, side elevations split 2+3 around opposed exterior stone chimneys, south entry, rear shed, exposed-purlin brackets and ashlar palette match Section 7 well. Regression/detail: openings regular, chimney/buttress counts correct, no invented dormers/signage.
