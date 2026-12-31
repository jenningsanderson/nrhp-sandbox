---
nrhp_ref: 73000475
name: Teller House
state: colorado
county: gilpin
city: Central City
address: Eureka St.
gers_id: 7cc4f355-56b3-4172-a658-c7497cf1a449
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.51336154
lat: 39.80084244
eave_height_m: 13.2
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000475.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000475.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000475
sculpt: sculpt.py
anchor:
  lon: -105.51336154
  lat: 39.80084244
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000cf3ddaeed4605ac05736bdd584e6434067f0f78bd9605ac059db148f8be643401758117fde605ac0b19b638a83e64340dc2bf356dd605ac0dbf236db81e64340caeb7717de605ac0958e28a380e6434018d41286dc605ac0c532a2597ee64340adad8ed2db605ac018a18e7d7fe6434042870a1fdb605ac0b323d5777ee643406178db3bd9605ac08e9da68581e643402030c50bd8605ac0957abbca7fe64340cf3ddaeed4605ac05736bdd584e64340
  bbox:
  - -105.5135801
  - 39.8007309
  - -105.5129964
  - 39.801134
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000475 — Teller House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Four-story+basement Romanesque Revival brick square-plan hotel, additions back south/west, 2/2 windows plain stone lintels eleven irregular front each upper floor nine west/east, front arcade Roman arches large main door off-center three smaller doors six large windows, one-story assay office west end lighter brick arcade center double door arched window either side roof balcony balustrade, rear irregular additions, central courtyard (not modelled void), promenade balconies removed. Photo 1 historic engraving viewed: 4-story arcaded ground, regular upper bays, cornice, balconies then extant.

## Match decision

Chosen GERS `7cc4f355-56b3-4172-a658-c7497cf1a449` v2, score 110.0, dist 0.0 m,
area 1191 m², sources OpenStreetMap, Microsoft ML Buildings. score110 name-sim0.80 point-in dist0; footprint 43.3x33.1m irregular incl additions/courtyard, main block+assay modelled within, flagged. Overture height 8.32m contradicts 4 stories, not used.
Anchor = footprint ring vertex-mean (-105.51336154, 39.80084244), never the NRHP point
(-105.51333383999997, 39.80081972500005).

## Model / stages / palette / heights

1 four-story brick main block front Bk side + one-story assay wing; 2 arcaded ground doors/windows, upper window rows front/sides; 3 cornice/string bands, assay roof balcony rail. Palette red brick, stone trim.

Heights eave 13.2 m / total 14.2 m: Eave 13.2/total 14.2m four stories inferred; Overture 8.32m rejected.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 73000475 Teller House (gilpin, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 2/2/2/3.5/2.5 = 2.40
Verdict: HELD
Largest discrepancy: Four-story arcaded front with eleven bays per upper floor in engraving/text rendered as sparse window rows under an oversized roof slab; ground arcade and assay-office wing barely present.
footprintProblem: merged

Footprint irregular incl additions/courtyard void not modelled. Brick palette correct.
