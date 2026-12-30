---
nrhp_ref: '77000229'
name: Nenana Depot
state: alaska
county: Yukon-Koyukuk
city: Nenana
address: A St.
gers_id: aa20041e-5bea-480c-8197-419abcbeb617
status: finished
held_reason: null
lon: -149.09585686666665
lat: 64.56440486666666
eave_height_m: 3.4
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000229.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000229.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000229
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: null
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.09585686666665
  lat: 64.56440486666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008d3743bb14a362c007f5e3e51f245040fe9364c214a362c0d91a5b191e2450405b817c640ea362c044447b061e245040b484c65d0ea362c014d1afad1f245040699082a710a362c0bacd65b41f2450409e3017a710a362c0191bbad91f2450408d3743bb14a362c007f5e3e51f245040
  bbox:
  - -149.0962841
  - 64.5643326
  - -149.0955037
  - 64.5644469
publishable: true
---

# 77000229 - Nenana Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.7 (massing/openings/features/materials/footprint 4.0/3.5/4.0/4.0/3.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'The total building is 98 feet in length and 24 feet in width'; centre section '30\'6" in width', 3ft wider north, 3\'6" south
- 'medium (30 degree) hip roof is shingled and has a wide overhand all around, with a 12 foot porch-like extension at the east end'; shiplap siding 'painted a light tan, the roof and trim are painted green'
- Photo: long low depot, wide hip roof on knee braces, bay window at centre, doors/windows along track side

## Match decision

NRHP point candidates rejected (nearest 189m, no identity); reassigned footprint at published depot coordinates 64.56437,-149.09589 / 900 A Street (Wikipedia Nenana Depot, checked 2026-12-30), 438m2/37.4x12.8m vs documented 98x24ft (29.9x7.3m) + wider centre section: footprint too-big (platform/porch traced), documented depot modeled inside
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 98ft depot + wider centre section, hip roofs.
2. Openings: track-side windows/door, centre bay window.
3. Materials: tan shiplap, green roof/trim, knee brackets, east porch.

## Palette / heights

Wall [0.78, 0.7, 0.55, 1], roof [0.25, 0.38, 0.3, 1], accent [0.18, 0.3, 0.24, 1], texture clapboard. Eave 3.4m, total 5.9m.

## Gaps

- Footprint too-big (438 vs ~240m2 documented incl. centre bay); east porch extension modeled at +u end, orientation provisional

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.7 (massing/openings/features/materials/footprint 4.0/3.5/4.0/4.0/3.0), footprintProblem `too-big`.
