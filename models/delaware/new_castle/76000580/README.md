---
nrhp_ref: '76000580'
name: St. Mary of the Immaculate Conception Church
state: delaware
county: new_castle
city: Wilmington
address: 6th and Pine Sts.
gers_id: 309ade27-a3d2-4b22-9b05-8c61115be69f
overture_version: 2
status: finished
lon: -75.54408032352941
lat: 39.73913811764706
eave_height_m: 9.5
total_height_m: 17.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000580
anchor:
  lon: -75.54408032352941
  lat: 39.73913811764706
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000000bfd0230d4e252c087b2a6689bde434070f32103d4e252c010f80d5d9ade43407c5cc070d3e252c01c5e10919ade4340f59b2e30d0e252c0477364e597de43409506239bd0e252c0a1342fe296de434072d7b738cfe252c09087bebb95de43409dbb5d2fcde252c0a4839ac69bde434012ddb3aed1e252c079b0c56e9fde43401e2cadd0d1e252c0e9375d60a0de434005e7429bd2e252c00d56f723a0de434000862f5dd2e252c03dc626439fde43405f0196a6d2e252c0680355489ede4340ed2eab0bd3e252c07369577c9ede434088abb992d3e252c0b02b1cf79cde43409a756b3ed3e252c06e0e7cb19cde4340cf882d98d3e252c0f853e3a59bde43400bfd0230d4e252c087b2a6689bde4340
  bbox:
  - -75.5442009
  - 39.7389445
  - -75.5437735
  - 39.7392693
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000580 — St. Mary of the Immaculate Conception Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (unjudged).

## Evidence

Section 7: 'brick building fronting on Pine Street... pressed brick, sparingly trimmed with limestone. Window openings have semi-circular arches; between are plain brick pilasters. Surmounting each bay between pilasters are brick dentils. There are three brick towers on the Pine Street facade. The two corner ones are set diagonally, with onion-shaped domes topped with crosses. The center square tower, now used as a belfry, has arched louvred openings, and a flat roof' (wooden belfry/third dome lost in 1966 fire - modelled as documented at listing); 'clerestory... skylights set flush in the gabled roof'; rectory attached rear, school south (school candidate 4109a019, NOT modelled); 'about 100 feet long and 60 feet wide with an arched ceiling 36 feet high'. Photo p.1 (facade from northwest) viewed: three towers, pale onion domes with crosses, large arched front window, side arched windows.

## Match decision

Top candidate chosen: Overture name 'Saint Mary of the Immaculate Conception Church', point-in-footprint, score 114.2, dist 0.0 m, area 624.1 m2. Identity confident. Footprint nave 18.8x29.3 m matches 60x100 ft; west strip at rear is rectory/sacristy annex, modelled lower; school flagged, not modelled.

Chosen GERS 309ade27-a3d2-4b22-9b05-8c61115be69f v2, score 114.2, dist 0.0 m,
area 624.1 m2, Overture height 7.148956775665283, name 'Saint Mary of the Immaculate Conception Church',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.97 'Saint Mary of the Immaculate Conception Church'"]. NRHP point [-75.54395551299996, 39.73909951400003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.54408032352941, 39.73913811764706), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Brick nave u-7.5..11.3 v-23.8..5.5 with gable roof and flush skylights, three Pine Street towers (diagonal corner towers with pale onion domes and crosses, taller centre square belfry tower with flat roof), arched side windows between pilasters, dentil eave band, lower rear west annex.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/porticos as documented; lettering not modelled.

Heights: eave 9.5 m, total 17.9 m. Nave eave 9.5 m ridge 14.0 m (100x60 ft, 36 ft ceiling per text), centre tower flat roof 16.8 m, corner onion domes+crosses to 17.9 m from Photo p.1; Overture height 7.15 m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring and match decision above.

## Judge reviews

# Judge review — 76000580 St. Mary of the Immaculate Conception Church (tranche NJ10, separate critical judge)

Final scores: 3.5/4.0/3.5/3.5/4.0 = 3.7
Verdict: PASS
Largest discrepancy: Corner towers are axis-aligned squares with cone caps rather than diagonally set towers with true onion domes.
footprintProblem: none

Identity confidence: high — Overture name match, point-in-footprint, and nave dimensions match the documented 100x60 ft; school correctly excluded, rear rectory annex modelled lower.

Justification: Massing/roof 3.5 — gabled nave with three Pine Street towers, taller flat-roofed centre belfry and crossed corner domes reads clearly against Photo p.1, though domes are conical. Openings/bays 4.0 — regular tall semicircular-arched side windows between pilasters, large arched front window, arched tower/belfry openings and entrance. Features 3.5 — crosses, dentil eave band, pilasters and flush clerestory skylights present; limestone trim and louvres are schematic. Materials/color 3.5 — pressed-brick palette, pale domes/trim, dark roof. Footprint fit 4.0 — nave/annex rooting matches text dimensions and footprint.
