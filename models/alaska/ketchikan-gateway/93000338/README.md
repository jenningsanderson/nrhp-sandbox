---
nrhp_ref: '93000338'
name: Chief Kashakes House
state: alaska
county: Ketchikan Gateway
city: Saxman
address: Mile 2.5 S. Tongass Hwy.
gers_id: c8a09dd2-dfa7-41d1-b4f0-1db73de507ef
status: finished
held_reason: null
lon: -131.59744320000001
lat: 55.31864186666667
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000338
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: null
  sculptor_agent: tranche-d sculptor
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -131.59744320000001
  lat: 55.31864186666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cc0de1f31e7360c0bbd7a436cca84b400d3fee11207360c04b3ca06ccaa84b402967de601e7360c0cbb7e3f2c4a84b4065cd7e931c7360c06a4716d5c7a84b40ee7fdb6e1d7360c0da249a9bcaa84b4071e82d1e1e7360c0ab306c83c9a84b40cc0de1f31e7360c0bbd7a436cca84b40
  bbox:
  - -131.5976648
  - 55.3185104
  - -131.5972383
  - 55.3187321
publishable: true
---

# 93000338 - Chief Kashakes House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 4.0/3.5/3.0/4.0/3.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- "square, two story balloon-framed house on a log pile foundation with a hipped roof. It measures approximately 28 feet by 28 feet. It faces southwest"
- "front elevation had three evenly spaced 6/6 double hung sash windows on the second floor, and a nine light door... flanked by 6/6 windows"
- "one car, flat roof, frame garage, detached but abutting the left elevation... non-contributing"
- Photo p.1: weathered shiplap house, porch remnants, tall eagle totem pole in front.

## Match decision

Chosen c8a09dd2 nearest at 3.1m (score 36.9, margin over 35m next); 313m2 covers house+garage+porch vs documented 73m2 house, footprintProblem=too-big.
footprintProblem: `too-big` (provisional, sculptor assessment).

## Stages

1. Massing: square two-story house, hipped roof, abutting flat-roof garage.
2. Openings: 6/6 sash per Section 7 all elevations, front/back doors, garage door.
3. Materials/refinement: porch deck/roof/columns, log piles, chimney, flanking totem poles.

## Palette / heights

Weathered shiplap gray-brown, dark asphalt-over-cedar hip roof. Eave 5.6m, ridge 8.2m.

## Gaps

- Footprint too-big; house/garage split inside it approximate.
- Totem carving approximated as pole+wing slab; porch extent partly removed per text.

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 4.0/3.5/3.0/4.0/3.0), footprintProblem `too-big`.
