---
nrhp_ref: 83001333
name: Frisco Schoolhouse
state: colorado
county: summit
city: Frisco
address: 120 Main St.
gers_id: 65b6eff6-cb7c-48b1-9e66-33a4825a71f9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.1005114
lat: 39.575260275
eave_height_m: 3.8
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001333
sculpt: sculpt.py
anchor:
  lon: -106.1005114
  lat: 39.575260275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f13048556e865ac0105dab98a5c94340c7f07d1670865ac011a56208a5c9434014bf73396f865ac04413cda89ec943403fff3d786d865ac0d88aec399fc94340f13048556e865ac0105dab98a5c94340
  bbox:
  - -106.1005913
  - 39.5751544
  - -106.1004315
  - 39.5753661
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001333 — Frisco Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.
Evidence quality: text+photos.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Three-bay log schoolhouse dovetail notching overall incl addition 92x26ft, central north entrance Main Street large flathead cottage windows either side stained-glass transoms, diamond window north front gable scalloped shingles, open bell tower bell-cast roof semicircular sunburst arches weathervane, corrugated tin main roof, east three windows+double door gabled porch, west three rear windows, one-story 1950s rear frame addition plank siding board-batten gable. Photo 1 viewed dark log front, white trim, diamond gable window, ornate bell tower.

## Match decision

Chosen GERS `65b6eff6-cb7c-48b1-9e66-33a4825a71f9` v2, score 47.1, dist 6.3 m,
area 207 m², sources OpenStreetMap, Microsoft ML Buildings. score47.1 name Frisco Historic Park & Museum dist6.3m margin11.2; footprint 22x9.4m vs text 28x7.9m incl addition, shorter/wider flagged. Smaller candidates rejected fragments.
Anchor = footprint ring vertex-mean (-106.1005114, 39.575260275), never the NRHP point
(-106.10047615399998, 39.57510672900003).

## Model / stages / palette / heights

1 log front-gable block ridge along u + rear addition; 2 north door/flanking windows, side windows/door; 3 diamond disc approx, bell tower arches/bell-cast pyramid, porch. Palette dark log white trim.

Heights eave 3.8 m / total 7.0 m: Eave 3.8/total 7.0m steep gable, tower 10.3m photo; Overture 3.7m eave corroborates.
Mapillary not used unless noted above.

## Judge reviews

# Independent judge — 83001333 Frisco Schoolhouse (summit, Colorado)

Judge agent: independent judge (did not sculpt this building), 2026-12-31. Scored candidate.gltf rendered with pipeline/render_gltf_png.py against README evidence and NPS nomination photos (cache-nps) / nomination text as noted. Categories in order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean>=3.5, no category<3, footprint>=3. Note: the PNG renderer ignores the embedded wall texture, so materials/color is scored from the README palette/texture and roof/trim colors, not the render's tan walls.

Scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Log front, door/flanking windows and bell tower present, but diamond gable window is a round disc, ornate bell-cast/sunburst tower is crude, and rear addition/porch geometry is garbled/transparent.
footprintProblem: too-small

Footprint 22x9.4 vs text 92x26ft incl addition, shorter/wider. Dark log/white trim palette correct.
