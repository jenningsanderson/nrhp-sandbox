---
nrhp_ref: '88003071'
name: Sibley County Courthouse and Sheriff's Residence and Jail
state: minnesota
county: sibley
city: Gaylord
address: 400 Court St. and 319 Park Ave.
gers_id: 47610932-4a3e-44af-b2a2-3f820ca8e5bb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.22063443
lat: 44.55613926
eave_height_m: 11.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003071.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003071.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003071
sculpt: sculpt.py
anchor:
  lon: -94.22063443
  lat: 44.55613926
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000007b32ffe81b8e57c0ae81ad122c4746409890c5ec1b8e57c0f81a82e3324746409e9218a91c8e57c0635babe23247464068f283a91c8e57c0f12900c6334746408ae76c01218e57c074acf7c033474640bf870101218e57c0f8489407334746400679e2de218e57c06389bd0633474640b37a87db218e57c007b309302c474640848659c3208e57c09c72e0302c474640ba26eec2208e57c008cdae7b2b474640b04225091d8e57c05bcb097f2b4746407aa290091d8e57c0840200112c4746407b32ffe81b8e57c0ae81ad122c474640
  bbox:
  - -94.2208173
  - 44.5560145
  - -94.2204535
  - 44.5562675
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88003071 — Sibley County Courthouse and Sheriff's Residence and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1916 three-story Neoclassical Revival courthouse 96x100ft, Indiana limestone over concrete/steel, seven bays/side, six two-story Ionic columns + classical pediment/entablature over elevated coursed-stone basement, large two-level glass behind portico, engraved architrave (lettering not modelled), triglyph/circle frieze, sculptured pediment with clock, low dome, slate/ceramic-tile roof (materials list). Sheriff residence/jail separate NE building not in matched footprint.

## Match decision

Chosen GERS `47610932-4a3e-44af-b2a2-3f820ca8e5bb` v2, score 104.8, dist 0.0 m,
area 764.2 m², sources OpenStreetMap, Microsoft ML Buildings, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.59 'Sibley County Courthouse'"].
Point-in+name GERS 47610932 score104.8 area764m2, bbox 28.9x28.0m vs documented 29.3x30.5m; margin 84 over emergency-management neighbour. Complex: matched courthouse only.
Anchor = footprint ring vertex-mean (-94.22063443, 44.55613926), never the NRHP point [-94.22079478899997, 44.556169139000076].

## Model / stages / palette / heights

1. Massing: footprint-rooted 28.9×28.0 m block on footprint axes (u at 180°, front at +v, centre offset 0.08,-0.19), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 11.5 m / total 14.5 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.82, 0.78, 0.68, 1], ROOF [0.45, 0.42, 0.38, 1],
texture ashlar. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — sibley 88003071 Sibley County Courthouse and Sheriff's Residence and Jail

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text in cache-mn12; cached photo extract truncated; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: portico pediment is a rectangular wall slab (degenerate prism) rather than a triangular sculptured pediment, and low dome reads as a cone on a drum
footprintProblem: none

Critique: Square three-story limestone block, six portico columns, regular seven-bay rhythm (6+centre front, 6 sides), basement windows, bands, steps and clock disc match Section 7. Triglyph/circle frieze, engraved architrave (lettering not modelled) and two-level glass behind portico are weak/absent; sheriff residence/jail is a separate building not in this footprint. Regression/detail: openings regular, clock is a disc not statue, dome silhouette needs flattening. Cached photo extract is truncated, so text was primary.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
