---
nrhp_ref: '82000324'
name: Idaho State Sanitarium Administration Building
state: idaho
county: canyon
city: Nampa
address: NE of Nampa on 11th Ave., N.
gers_id: 537c2f71-aa47-415f-819e-8295c3b7c36d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-big
identity_confidence: high
lon: -116.530922321
lat: 43.60269541
eave_height_m: 8.2
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000324
sculpt: sculpt.py
anchor:
  lon: -116.530922321
  lat: 43.60269541
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e0000004750a15f00225dc02b6c06b820cd4540c3c771f101225dc03c2de4b622cd454069458ab704225dc03235ae241ecd454036bdd584fe215dc03625b44016cd4540afcb95e6fb215dc0bd3ece8f1acd4540605628d2fd215dc0748698011dcd454032d8c34dfc215dc00e87a5811fcd45402ece739ff7215dc08240c28b19cd45406577dc4bf5215dc0bbd639611dcd454045d95bcaf9215dc0d67be01923cd454052a456f3f7215dc09fb8d22126cd4540b8729b15f6215dc01d28a6c123cd45409b311697f4215dc0bd2da23726cd4540d192c7d3f2215dc07c8c03f923cd4540bfb10c16f3215dc0e842f68b23cd45406ce45f70f2215dc065ac91b822cd4540a91f8ab8ef215dc027b04a3327cd4540c8e8256bf9215dc06946f58c33cd454090af4edffc215dc01e1db2dc2dcd4540b9fab149fe215dc0e2b611aa2fcd4540a1702cdefe215dc01e311fb52ecd4540ad044136ff215dc089b9ff232ecd454085d9ba8afb215dc0e5cef17629cd45408680327cfa215dc09c3061342bcd45401510a49cf9215dc0857e01182acd4540fc23c275fb215dc06943b40c27cd4540374d4464fd215dc07489d98129cd4540b37ff9bffe215dc05d67e84427cd45403d693c6cfd215dc0f3fee49425cd45404750a15f00225dc02b6c06b820cd4540
  bbox:
  - -116.5315379
  - 43.6022416
  - -116.5302564
  - 43.6031357
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000324 — Idaho State Sanitarium Administration Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 5. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

two-story stone, rectangular 124ft8in x 47ft2in, hip-and-ridge roof long lateral ridge, shallow outset front, fifteen bays, middle eleven outset five round-arched windows each side of broader Tudor-arched entrance, monumental portico four Tuscan columns three bays low hipped roof, hip dormers pairs rectangular windows clapboard, modillion eaves, rock-faced stone alternating courses, first floor round-arched, second rectangular bracketed sills, terrace front/sides, very large utilitarian rear addition. Photo view from west.

## Match decision

point-in campus merged outline score90 area3917m2; documented 38x14.4m block inset at west/front near NRHP point u22..60, campus additions demoted low slabs.
Anchor = footprint ring vertex-mean (-116.530922321, 43.602695410), never the NRHP point
(-116.53125472299996, 43.60241719100003). Overture 2026-12-16.0, GERS 537c2f71-aa47-415f-819e-8295c3b7c36d v2,
score 90.0, dist 0.0m, area 3917.3m2.
footprintProblem: too-big. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u -131deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 8.2 m / total 12.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.56, 0.52, 0.47, 1], roof [0.34, 0.32, 0.3, 1], accent [0.10, 0.14, 0.18, 1], texture stone.
Gaps: campus addition forms demoted, not modelled in detail; dormer count from photo. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Demoted campus slab shrunk from 56x34 m/3.0 m high to 28x18 m/1.35 m; solid portico block replaced by open four-column portico with entablature and hip roof, Tudor entrance on the outset facade behind it; documented 38x14.4 m administration block dominant. footprintProblem: too-big. Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.

## Judge reviews

Scores: 3.0/4.0/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Demoted campus slab is larger than the documented 38x14.4 m administration block inset within the merged outline
footprintProblem: too-big

Final scores: 3.0/3.0/3.0/3.0/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Monumental two-story portico and paired hip dormers are miniaturised and outer bays are blank dark stone
footprintProblem: too-big
