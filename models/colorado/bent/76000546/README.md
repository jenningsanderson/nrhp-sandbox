---
nrhp_ref: 76000546
name: Bent County Courthouse and Jail
state: colorado
county: bent
city: Las Animas
address: 725 Carson Ave.
gers_id: 61bcc11b-b930-4231-9028-05d9091dc86b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.22064058000001
lat: 38.06437022222222
eave_height_m: 10.6
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000546.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000546.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000546
sculpt: sculpt.py
anchor:
  lon: -103.22064058000001
  lat: 38.06437022222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002d0000001b834e081dce59c0be2b27463b08434003b4ad661dce59c053ebfd463b084340385442661dce59c0c41671f03b084340fdf675e01cce59c02f579aef3b08434009185dde1cce59c0fe3c57a53e084340447529641dce59c093fc2da63e084340afb552631dce59c0e0dbf4673f0843408cc866fd1cce59c04b1c1e673f084340c268fbfc1cce59c0b570b43e40084340862238891cce59c021b1dd3d400843402703f6871cce59c0b53c6aa741084340c1374d9f1dce59c0debb17a94108434056f723a01dce59c05c53c5f9400843403e6d9e341ece59c0f1129cfa40084340740d33341ece59c09799886d41084340aec387c81fce59c0ea97e37041084340aec387c81fce59c04411f7fd4008434019ea0b7c20ce59c0d9d0cdfe40084340842a357b20ce59c0a9328cbb41084340192c8b7821ce59c0677110be41084340784bcd7921ce59c0687748314008434037e911fe20ce59c0d3b771304008434001497dfe20ce59c01b98816f3f084340c014d4a620ce59c086d8aa6e3f0843408a743fa720ce59c0a4390dac3e0843400765750621ce59c039f9e3ac3e084340fb438e0821ce59c06a1327f73b0843407e5358a920ce59c06a1327f73b08434049b3c3a920ce59c0f9e7b34d3b084340607fc81121ce59c08ea78a4e3b0843402bdf331221ce59c03b95c2723a0843400d22ad8c21ce59c0d05499733a0843406c41ef8d21ce59c042cefbff38084340ef81678c20ce59c0184f4efe380843402522fc8b20ce59c08fadc2c139084340c00067ce1fce59c0652e15c0390843408b60d2ce1fce59c0e3f3d4343908434050aa7d3a1ece59c024b5503239084340854a123a1ece59c0a7ef90bd390843403e8743801dce59c07d70e3bb3908434009e7ae801dce59c0e99c9fe238084340925a28991cce59c0bf1df2e038084340333be6971cce59c00ce313573a084340b04225091dce59c0a1a2ea573a0843401b834e081dce59c0be2b27463b084340
  bbox:
  - -103.220798
  - 38.0642358
  - -103.2204914
  - 38.0645063
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000546 — Bent County Courthouse and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; none; jail separate, footprint complex outline. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

Red brick courthouse beige stone trim rusticated basement, modified mansard main roof hipped lesser roofs, Romanesque arches, symmetrical setbacks open corner towers arches, double-hung stone surrounds; jail separate building not modelled. Photo1 viewed.

## Match decision

Chosen GERS `61bcc11b-b930-4231-9028-05d9091dc86b` v2, candidate #0, score 53.7, dist 11.3 m,
area 622.2 m², name Bent County Courthouse and Jail, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 11.3m', "name-sim 1.00 'Bent County Courthouse and Jail'"].
Footprint problem: none; jail separate, footprint complex outline.
Anchor = footprint ring vertex-mean (-103.22064058000001, 38.06437022222222), never the NRHP point [-103.22052053099998, 38.06413427000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.9×26.8 m block on footprint axes (u at 89.9°,
   front at +v), hip roof, eave 10.6 m / total 14.0 m.
2. Openings/features: 5 front bays, 2 floor(s), arch windows, central door;
   features: towers2,steps,chimney.
3. Refinement: foundation/belt/cornice bands and documented features above;
   lettering/signage text not modelled. Palette wall [0.52, 0.26, 0.2, 1] roof [0.45, 0.45, 0.48, 1],
   texture brick/stone. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 76000546 Bent County Courthouse and Jail

Independent judge (did not sculpt this model), Colorado tranche E, 2026-12-31.
Evidence: README/NPS text+photos; candidate.gltf render compared against nomination
photo (where digitized) and Section 7 summary in README. Regression/detail
pass included: window regularity/bay rhythm and silhouette details
(spire/tower/dome/cupola vs token) checked against text+photo.

Scores: massing/roof 3, openings/bays 3, features 2.5, materials/color 3.5, footprint fit 3 (mean 3.00)
Verdict: HELD-QUALITY (shipped, noted) (pass bar mean >=3.5, no category <3, footprint fit >=3)
Largest discrepancy: modified mansard roof, setbacks and open corner towers replaced by plain hip with oversized rear chimneys; jail is separate building not modelled
footprintProblem: one-of-several
