---
nrhp_ref: '77001028'
name: Post Office
state: north-dakota
county: Richland
city: Christine
address: Main and 3rd Sts.
gers_id: 2a334194-ff96-4019-979b-42ced8562924
status: finished
held_reason: null
lon: -96.806254725
lat: 46.574921525
eave_height_m: 6.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001028.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001028.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001028
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -96.806254725
  lat: 46.574921525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000047e3f505993358c036e0980a964947407c838a05993358c0e8f461629849474017bb7d56993358c0e8f461629849474017bb7d56993358c0a5ff9bcd99494740ce05e4019b3358c03abf72ce9949474063c5ba029b3358c0a873a0e293494740ac7a5457993358c014b4c9e193494740e11ae956993358c036e0980a9649474047e3f505993358c036e0980a96494740
  bbox:
  - -96.8063361
  - 46.5748255
  - -96.8062147
  - 46.5750063
publishable: true
---

# 77001028 — Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Old Post Office, Main & 3rd, Christine. Section 7 + Photos 1-3: 25x67ft, 1.5 stories, clapboard frame, cement foundation, two brick chimneys at ridge, asphalt gable roof, flat-top false front with modillioned cornice/acanthus brackets, sealed centre door between paired second-floor facade windows, storefront framework large windows/paneled bases/carved posts, rear lean-to, east hip porch with slender columns. Facade south, footprint 9.3x20m point-in (25ft width + porch).

Chosen GERS `2a334194-ff96-4019-979b-42ced8562924` v1, score 90.0, 0.0m from
NRHP point, 168.7m2, sources ['OpenStreetMap']. Identity: certain: point-in-footprint score 90, dims 25x67ft converge.
Anchor = footprint ring vertex-mean (-96.806254725, 46.574921525), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 8.6m. Eave 6.8m, false-front/ridge 8.6m from Photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
