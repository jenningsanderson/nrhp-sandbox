---
nrhp_ref: '77000452'
name: Pocatello Federal Building
state: idaho
county: bannock
city: Pocatello
address: Arthur Ave. and Lewis St.
gers_id: a585e87e-6b66-42b6-b6bb-0dd4a8bb915c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.450831817
lat: 42.861111433
eave_height_m: 12.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000452.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000452.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000452
sculpt: sculpt.py
anchor:
  lon: -112.450831817
  lat: 42.861111433
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000029644227df1c5cc03cdd79e2396e45401468661cd91c5cc02ff834272f6e45400557d4bbd31c5cc0d3382fa9356e4540a30b4515d91c5cc0da7ae1293f6e454000643266dc1c5cc03b7b1d273b6e4540ad4b3217dd1c5cc0401eb0613c6e454029644227df1c5cc03cdd79e2396e4540
  bbox:
  - -112.4511202
  - 42.860814
  - -112.4504232
  - 42.8613026
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000452 — Pocatello Federal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Three-story brick/terra-cotta federal building, original main facade seven-bay front, main entry centered, brick pilasters separate windows two top stories, terra-cotta Greek Key course above ground floor, terra-cotta cornice, egg-and-dart pilaster capitals/mouldings/modillions, later addition left of principal facade matching style, third extension one-story ell + truck platform rear. Photo: long 3-story facade, pilasters, cornice, centered entry steps.

## Match decision

Chosen a585e87e v2 score90 point-in-footprint area1515m2 merged main+addition+rear ell. Historic main+matching addition inset as 38x20m block on NE frontage; rear one-story ell demoted (low block), not full merged rectangle at 3 stories. Rejected a3815e4e/f4af2be7 neighbors.
Anchor = footprint ring vertex-mean (-112.450831817, 42.861111433), never the NRHP point
(-112.45072534299999, 42.861102749000054). Overture 2026-12-16.0, GERS a585e87e-6b66-42b6-b6bb-0dd4a8bb915c v2,
score 90.0, dist 0.0m, area 1515.2m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 47.3x34.7 m frame u at 129.7° (see sculpt.py), roof/tower massing per nomination. Front NE -v; inset block offset -v, rear ell low +v.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 12.6 m / total 13.4 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.66, 0.42, 0.32, 1], roof [0.4, 0.36, 0.32, 1], accent [0.86, 0.8, 0.68, 1], texture brick.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

Stage-5 fix (judge defects): plain dark sash/arch openings via local seated-box helpers (outward from historic block centre, no fan/X muntins); flat roof now roof-coloured (was brick-coloured wall slab); end-elevation windows reseated on the actual end faces (were floating at frame extremes), Greek-key course blocks and cornice cap seated on the seven-bay pilastered front. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. FOOTPRINTS/anchor unchanged. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.
footprintProblem: merged — point-in 1515m2 main+addition+rear ell, historic block inset

## Judge reviews

# Independent judge — 77000452

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 3/2/2/2/3 = 2.40
Verdict: HELD
Largest discrepancy: Multiple window slabs float detached around the building and flat roof is brick-coloured wall material.
footprintProblem: merged — point-in 1515m2 main+addition+rear ell, historic block inset

Seven-bay pilastered front and rear ell are present in outline, but floating openings and roof material are major defects.

## Independent re-judge (stage-5)

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Pilasters, Greek-key course and cornice are only faint trim lines on the merged main-plus-addition block; rear is blank.
footprintProblem: too-big
