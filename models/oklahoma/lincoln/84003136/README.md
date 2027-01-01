---
nrhp_ref: "84003136"
name: Wolcott Building
state: oklahoma
county: lincoln
city: Chandler
address: 725 Manvel Ave.
gers_id: 3e074d4f-3945-40d7-be48-3de97a8ebe14
overture_version: 2
status: held
held_reason: "awaiting independent judge; identity_held: NRHP point ~500m east of Manvel Ave; corrected corner strip y-30..-20 in merged east-Manvel block, identity_held merged/shared GERS"
lon: -96.88125075
lat: 35.70297133
eave_height_m: 7.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003136
sculpt: sculpt.py
anchor:
  lon: -96.88125075
  lat: 35.70297133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f4a44c6a683858c0984d8061f9d941400e4faf94653858c0984d8061f9d941400e4faf94653858c0faf19716f5d94140596abddf683858c0ca6dfb1ef5d94140596abddf683858c0e9ee3a1bf2d9414045460724613858c01973d712f2d9414075caa31b613858c0759483d904da41400e4faf94653858c04510e7e104da4140f60ce198653858c0f451465c00da41404128efe3683858c0c4cda96400da41404128efe3683858c0e48233f8fbd94140f4a44c6a683858c0e48233f8fbd94140f4a44c6a683858c0984d8061f9d94140
  bbox:
  - -96.881402
  - 35.7027
  - -96.880927
  - 35.703274
---

# 84003136 — Wolcott Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story red brick Victorian Wolcott corner building, display window+awning Manvel side, angled double entrance SE corner transom/sidelights, two gently arched upper windows east, many side windows, four-foot parapet (photo).

## Match decision

Chosen GERS `3e074d4f-3945-40d7-be48-3de97a8ebe14` v2. NRHP point ~500m east of Manvel Ave; corrected corner strip y-30..-20 in merged east-Manvel block, identity_held merged/shared GERS. Overture height 5.162286758422852.
Anchor = footprint ring vertex-mean (-96.88125075, 35.70297133), never the NRHP point
(-96.87548242399998, 35.70271501800005).
Frame u at 0.0deg, model rect u -13.5..29.1 v -30.0..-20.0, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 7.6 m / total 8.8 m.
2. Openings/features: 2 front bays, 6 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.56, 0.3, 0.24, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.82, 0.76, 0.66, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band and awning brackets; sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point ~500m east of Manvel Ave; corrected corner strip y-30..-20 in merged east-Manvel block, identity_held merged/shared GERS") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.