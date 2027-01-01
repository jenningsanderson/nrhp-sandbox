---
nrhp_ref: '88000566'
name: Park, David, House
state: minnesota
county: beltrami
city: Bemidji
address: 1501 Birchmont Dr.
gers_id: 789df23f-4521-46cf-941f-223110f20945
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.87586577
lat: 47.48325954
eave_height_m: 6.3
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000566.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000566.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000566
sculpt: sculpt.py
anchor:
  lon: -94.87586577
  lat: 47.48325954
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000070140fde0db857c0a99d06b1d8bd4740883fd4c70db857c05b2ed10fd9bd47404c8347c00db857c01edc9db5dbbd47401dd198a40db857c03c7f7fefdbbd4740be83447f0db857c08473fc06dcbd4740a747aef60bb857c05af44e05dcbd47407ddf09070cb857c0b2eb2818dfbd4740bdc85fb50db857c017276321dfbd47409a65aabb0db857c058ce39d3dfbd474051966b1b10b857c04c9649c3dfbd47403f70952710b857c065cae259ddbd47403a2927350fb857c0008fa850ddbd47400a7778190fb857c05b8af557d9bd4740f82290010fb857c0c10de7d0d8bd4740db96b7d90eb857c062a98999d8bd47404076cd9a0eb857c0a33cf372d8bd4740cfbd874b0eb857c0e5fd6e70d8bd4740edbf29070eb857c0f0355f80d8bd474070140fde0db857c0a99d06b1d8bd4740
  bbox:
  - -94.875986
  - 47.4831677
  - -94.8757302
  - 47.4833931
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000566 — Park, David, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1936 two-story flat-roofed white poured-concrete Streamline Moderne house, humpbacked L plan with concave curved SE entrance, semicircular one-story wing whose roof is a balcony, rear garage/wing, grouped 2-over-2 windows in horizontal bands/striations, crenated parapet, two half-round fluted entrance columns with fan-shaped false balcony, black railings/grillwork, glass-block transom, tall narrow window above entry.

## Match decision

Chosen GERS `789df23f-4521-46cf-941f-223110f20945` v2, score 54.4, dist 2.8 m,
area 279.1 m², margin 30.0 over next candidate, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
evidence ['dist 2.8m', "name-sim 0.69 'David Park House'"]. Anchor = footprint ring vertex-mean
(-94.87586577, 47.48325954), never the NRHP point (-94.87594043199994, 47.48316042400006).
Identity confidence / flags: awaiting judge; curved plan approximated from footprint prism.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/signage band as documented; lettering not modelled.

Heights eave 6.3 m / total 6.9 m from nomination form and photo
proportion. Palette wall [0.93, 0.91, 0.86, 1], roof [0.55, 0.54, 0.5, 1], accent/trim [0.12, 0.12, 0.13, 1],
texture concrete. Gaps/inference flagged in held_reason and Evidence;
unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 88000566

Scores: 3/3/2/4/4 = 3.2
Verdict: HELD
Largest discrepancy: horizontal striation bands float as oversized rectangular rings extending well beyond all facades
footprintProblem: none

Section 7/photos: two-story flat-roof white poured-concrete Streamline Moderne, humpbacked L plan, concave curved SE entrance, semicircular one-story wing/balcony, grouped 2-over-2 windows, striations encircling facades, crenated parapet, half-round fluted columns, fan-shaped false balcony, black railings. Footprint prism gives L/curved plan and white concrete/black accent, grouped windows and entrance columns/balcony are coded, but band() calls use full bounding rectangle (-9..10.2, -10.2..14.8) so striations detach and encircle empty space; crenation row likewise floats on one side. Semicircular wing/balcony and curved entrance read poorly. Footprint match strong (54.4/2.8m, name-sim). Regression/detail: this is over-complication without fidelity—remove/replace floating bands with facade-following striations; window regularity otherwise grouped as documented.

Judge: independent mn19j, cache-mn19 evidence + candidate.gltf render (pipeline/render_gltf_png.py). Pass bar mean>=3.5, none<3, footprint>=3. No sculpt.py edits.
