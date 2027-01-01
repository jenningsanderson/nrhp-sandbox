---
nrhp_ref: "95000036"
name: Crane Motor Company Building
state: oklahoma
county: lincoln
city: Chandler
address: 722 Manvel Ave.
gers_id: 87e2767d-313c-4d4f-9115-4e0a741eb536
overture_version: 2
status: held
held_reason: "awaiting independent judge; identity_held: shared merged west-Manvel block with Flynt 07000516; model is Crane south strip y-38.5..-22.9 (50x140ft), identity_held merged/shared GERS"
lon: -96.88037144
lat: 35.70307331
eave_height_m: 7.8
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000036.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000036.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000036
sculpt: sculpt.py
anchor:
  lon: -96.88037144
  lat: 35.70307331
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000007d3d5fb35c3858c0a86dc32808da4140adc1fbaa5c3858c0728a8ee4f2d94140b1df13eb543858c04206f2ecf2d94140999d45ef543858c034bc5983f7d941409ca4f9635a3858c034bc5983f7d941409ca4f9635a3858c039454772f9d94140815b77f3543858c039454772f9d94140815b77f3543858c0730f09dffbd941404f3bfc35593858c0730f09dffbd941404f3bfc35593858c0fa0e7ee200da41404f2157ea593858c0fa0e7ee200da41404f2157ea593858c0dbc1887d02da4140b1df13eb543858c0ab3dec8502da4140b1df13eb543858c06d6fb72407da4140984f560c573858c06d6fb72407da4140984f560c573858c079e9263108da41407d3d5fb35c3858c0a86dc32808da4140
  bbox:
  - -96.880658
  - 35.702725
  - -96.880183
  - 35.703375
---

# 95000036 — Crane Motor Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1917 two-story Crane Motor Co Ford dealership, 50ft wide 140ft deep, brick north lower sandstone, corbelled cornice dentils, front three small bays+one large bay brick pilasters two stories, large display windows clerestories (photo).

## Match decision

Chosen GERS `87e2767d-313c-4d4f-9115-4e0a741eb536` v2. shared merged west-Manvel block with Flynt 07000516; model is Crane south strip y-38.5..-22.9 (50x140ft), identity_held merged/shared GERS. Overture height 5.84913444519043.
Anchor = footprint ring vertex-mean (-96.88037144, 35.70307331), never the NRHP point
(-96.88045334099996, 35.70280260900006).
Frame u at 0.0deg, model rect u -25.6..17.0 v -38.5..-22.9, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 7.8 m / total 8.5 m.
2. Openings/features: 4 front bays, 8 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.56, 0.32, 0.26, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.8, 0.73, 0.6, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: shared merged west-Manvel block with Flynt 07000516; model is Crane south strip y-38.5..-22.9 (50x140ft), identity_held merged/shared GERS") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.