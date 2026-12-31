---
nrhp_ref: '84001142'
name: Avery Depot
state: idaho
county: shoshone
city: Avery
address: Chicago, Milwaukee, St. Paul, and Pacific RR track
gers_id: 22d7d3e0-6c3b-4e27-a977-1a3d215eb8e0
overture_version: 3
status: finished
held_reason: null
lon: -115.80732683333333
lat: 47.250801249999995
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001142
sculpt: sculpt.py
anchor:
  lon: -115.80732683333333
  lat: 47.250801249999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005344e10eaff35cc032ab77b81da04740bec6890ab0f35cc0ec4ca1f31aa04740dfb595a8a8f35cc0f535261f16a047404b862d87a7f35cc0e71fd84c19a04740fcc80803aaf35cc04650ebec1aa047402676c828aaf35cc0040539831aa047405344e10eaff35cc032ab77b81da04740
  bbox:
  - -115.8076197
  - 47.2506751
  - -115.8071001
  - 47.250907
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 84001142 — Avery Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: high (exact name).

## Evidence (Section 7 read; Photos PDF viewed)

1910 one-story frame depot, long rectangular, passenger/office one end, freight other, outset sections on non-track side, small shed-roofed frame addition at former freight dock, thin two-tone horizontal/vertical siding, gable roof on large figure-four brackets extending at eaves to shelter track side, 1/1 double-hung sash simple frames, panel doors with large upper lights, three interior brick chimneys. Photo view from southwest, track facade with repeated windows/doors.

## Match decision

Chosen 22d7d3e0 (name 'Avery Depot (Milwaukee Road)', 37.8x12.2 m, axis -26deg along track) by exact-name identity and depot proportion, rejecting nearest small sheds cc2b9ae8/f92974e6/8bc18343 (40-56 m2) and 5d19111f 'Avery Depot Train Car' (24.8x2.6 m rail car, not the building). NRHP point sits south of the named footprint toward the track.
Anchor = footprint ring vertex-mean (-115.80732683333333, 47.250801249999995), never the NRHP point
(-115.80635505499998, 47.25019544200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.8x10.5 m model on footprint axes (u at -26°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.6 m / total 6.2 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.78, 0.72, 0.6, 1], roof [0.3, 0.27, 0.24, 1], accent [0.35, 0.3, 0.25, 1], texture wood.
Gaps: Passenger/freight split point from photo rhythm; outset sections on north side approximated. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 84001142

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Non-track side is sparse/invented and model depth is inset to 10.5m from the 12.2m named footprint; chimneys reach 6.9m vs 6.2m total.
footprintProblem: none

Long one-storey depot, gable roof on brackets sheltering track side, outset non-track sections, shed addition, repeated sash/doors and three chimneys match text/photo; two-tone siding is only a crude dark base band.
