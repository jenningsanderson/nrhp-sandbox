---
nrhp_ref: '96000522'
name: Willows Hotel
state: north-dakota
county: Emmons
city: Linton
address: 112 S. Broadway
gers_id: 9b35ffce-7aa9-4a5e-a5af-b32182543612
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Pilasters, floor
  bands, sign board, storefronts and stucco sides improved; three-story east front/penthouse still under-read
  in render.
lon: -100.23339582222222
lat: 46.266454644444444
eave_height_m: 11.2
total_height_m: 12.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000522.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000522.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000522
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Pilasters, floor
    bands, sign board, storefronts and stucco sides improved; three-story east front/penthouse still under-read
    in render.
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -100.23339582222222
  lat: 46.266454644444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000ad57ec8af40e59c02fec7ab317224740d916540af00e59c00068debb17224740e4373b08f00e59c0a2517067152247405ed90583eb0e59c0dd0dfd6e152247402234828deb0e59c02539059e20224740c7dc103eef0e59c07e3c4f972022474073f22213f00e59c055bda195202247408b34f10ef00e59c05d5e6f511c22474095151e8ff40e59c021a2e2491c224740ad57ec8af40e59c02fec7ab317224740
  bbox:
  - -100.2336767
  - 46.2662782
  - -100.2331245
  - 46.2666204
publishable: false
---

# 96000522 — Willows Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

1922-23 three-story reinforced concrete, brick veneer east front, stucco rear/side walls, flat tar roof, concrete penthouse, light court 13ft6in x 6ft along north wall of front volume, two contiguous volumes: front N-S Broadway block + rear E-W theater block, six load-bearing pilasters east front trimmed red brick on sandstone bases, central slender bay flanked by wider bays, upper windows two center / three flanking / two outer, 9-over-1 double-hung, street storefronts/display windows/recessed entrances, parapet sign represented as sign board only, one-story late-1940s NW addition 30x26ft. Photos: east front three stories, rear/side plain stucco, chimney/penthouse. Section 7 + Photos read/viewed.

Chosen GERS `9b35ffce-7aa9-4a5e-a5af-b32182543612` v1, score 90.0, dist 0.0m,
area 1135.8m2, sources ['OpenStreetMap']. Identity: certain: point-in-footprint L/T merged hotel/theater outline 1135.8m2; volumes modelled within footprint, merged outline flagged.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-100.23339582222222, 46.266454644444444), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.2m, total 12.1m. Eave 11.2m three stories, parapet total 12.1m from photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30; candidate = `rounds/stage-5.gltf`, rendered vs nomination Photos): east pilasters project further with sandstone bases and capitals, floor bands for the three-story read, larger parapet sign board, storefront bulkheads/transoms at recessed entries, stucco side walls (light overlay) vs brick east front, enlarged concrete penthouse. Regression check: upper window grid kept regular. Awaiting independent re-judge.
