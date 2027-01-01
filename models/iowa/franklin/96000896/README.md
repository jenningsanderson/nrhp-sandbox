---
nrhp_ref: '96000896'
name: "Franklin County Sheriff's Residence and Jail"
state: iowa
county: Franklin
city: Hampton
address: "18 E. Central Ave."
gers_id: 7b600818-9f43-40ce-99d8-45702a0762c7
status: finished
held_reason: null
footprint_problem: none
lon: -93.20659018125001
lat: 42.74213524375
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000896.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000896.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000896
  nomination_digitized: true
quality:
  verdict: PASS
  mean: 3.70
  scores: {massing_roof: 4.0, openings_bays: 3.0, features: 3.5, materials_color: 4.0, footprint_fit: 4.0}
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31 Iowa W3-17+18; agent bd09adb8-03d8-423f-9a91-69c129a1ae6a"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.20659018125001
  lat: 42.74213524375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000011000000b389dd88384d57c0bd1ea743025f45404d3162fa394d57c046a68d34025f4540125ecce0394d57c02b8b1de8fc5e45401edbd7263a4d57c06d4c99e5fc5e454047437c163a4d57c009c1aa7af95e45405450f63b394d57c06efce483f95e454078b3ab35394d57c0ced60b4ff95e4540435e6adf374d57c0b08f4e5df95e4540aeb59cf0374d57c01f813ffcfc5e4540c037972c384d57c0f60192fafc5e454037b0b03b384d57c065694c2d005f45403c28cd8b384d57c0126bf129005f454025e6fe8f384d57c0c4b30419015f4540c6b24fb6374d57c0942f6821015f454078d0ecba374d57c02f36ad14025f45401fca0688384d57c05eba490c025f4540b389dd88384d57c0bd1ea743025f4540
  bbox:
  - -93.2066743
  - 42.7419833
  - -93.2065254
  - 42.7422566
publishable: true
---

# 96000896 - Franklin County Sheriff's Residence and Jail

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(+openings/features), `stage-3.gltf` (+materials/refinement, = candidate).
Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with
the evidence. No generic generator, no photo textures. County index not
edited by the sculptor; coordinator folds status in.

## Evidence and match

1880 Italianate: two-story hip-roof residence 33x32 ft with projecting front (south) gable on east half, small inset southwest porch, broad denticulated metal cornice, segmental-arch 2/2 sash with hoodmolds, limestone foundation/watertable; rear one-story gable jail wing 28x36 ft extending north, five short segmental windows each side plus east door, brick stringcourse; later 18x22 ft gable garage north. Red brick covered in creamy-yellow stucco with brown details (1980s). Photos viewed (front elevation).

Footprint: Overture 2026-12-16.0 GERS `7b600818-9f43-40ce-99d8-45702a0762c7` v1,
288.5 m2, match score 90.0, distance 0.0 m.
Anchor is the footprint ring vertex-mean (-93.20659018125001, 42.74213524375),
embedded in `sculpt.py` as FOOTPRINTS + WKB. Nomination digitized at NPS
pdfhost: true.

## Stages

- Stage 1: footprint-rooted massing and roof forms as documented above.
- Stage 2: openings, doors, porch/tower/entrance features and bay rhythm.
- Stage 3: materials/colors, foundation/cornice/stringcourse bands,
  brackets/lintels/crosses and other refinement; candidate for judging.

## Status

**Held pending independent judge.** Held pending independent judge; footprint outline traces residence, jail wing and garage, so footprint_problem none, but quality unjudged. No quality scores are
claimed by the sculptor.
