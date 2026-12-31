---
nrhp_ref: 84000897
name: Goldfield City Hall and Fire Station
state: colorado
county: teller
city: Goldfield
address: Victor Ave. and 9th St.
gers_id: 40fba90b-9deb-4816-928a-c86b3e08a28c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.1240475
lat: 38.718416149999996
eave_height_m: 7.0
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000897.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000897.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000897
sculpt: sculpt.py
anchor:
  lon: -105.1240475
  lat: 38.718416149999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ebcc98ddee475ac0234333f4f45b4340c02d0e1df1475ac02828452bf75b43405b0641ecf1475ac0eee7b92af55b434085a5cbacef475ac0e902a8f3f25b4340ebcc98ddee475ac0234333f4f45b4340
  bbox:
  - -105.1241408
  - 38.7183518
  - -105.1239542
  - 38.7184805
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 1.0
  - 2.0
  - 3.0
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000897 — Goldfield City Hall and Fire Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Two-story detached clapboard frame rectangular 25x46ft2in flat roof elongated eave brackets, large story-high double doors front NW bell tower rear SW corner, double-hung window either side doors second double window center+one each side, wood belt courses sill/window tops brackets to roof, SW wall no openings, bell tower base lookout windows three sides open belfry pyramidal roof, NE wall window+door first three second windows. Photo 1 viewed weathered clapboard, big doors, sign band, small pyramidal belfry behind.

## Match decision

Chosen GERS `40fba90b-9deb-4816-928a-c86b3e08a28c` v1, score 39.4, dist 0.6 m,
area 113 m², sources OpenStreetMap. score39.4 dist0.6m margin13.9; footprint 14.1x8.0m vs text 14.1x7.6m excellent.
Anchor = footprint ring vertex-mean (-105.1240475, 38.718416149999996), never the NRHP point
(-105.12413178599996, 38.71840890400006).

## Model / stages / palette / heights

1 two-story flat-roof frame block front NW short end; 2 story-high double doors flanking windows upper windows side windows; 3 belt courses brackets rear bell tower pyramid. Palette weathered clapboard.

Heights eave 7.0 m / total 7.7 m: Eave 7.0/total 7.7m two-story, belfry 10.0m photo.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 84000897 Goldfield City Hall and Fire Station (teller, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/1/2/3/4.5 = 2.70
Verdict: HELD
Largest discrepancy: Story-high double doors, flanking/upper windows, belt courses and rear bell tower in photo are absent/tiny under roof slab; walls are blank in render.
footprintProblem: none

Footprint 14.1x8.0 vs text 14.1x7.6m excellent. Weathered clapboard palette plausible.
