---
nrhp_ref: '87001582'
name: Caribou County Courthouse
state: idaho
county: caribou
city: Soda Springs
address: 159 S. Main
gers_id: 80f06c29-668e-417c-8bf5-f90bb420ec72
overture_version: 1
status: finished
held_reason: null
lon: -111.603294425
lat: 42.6556628
eave_height_m: 9.3
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001582.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001582.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001582
sculpt: sculpt.py
anchor:
  lon: -111.603294425
  lat: 42.6556628
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000044a09f4e9ee65bc0f1d187d3ee534540cd5598639ee65bc01a14724ae55345406a1261689ae65bc0791cab39e5534540e15c68539ae65bc050dac0c2ee5345406321df4a9be65bc03898f2c6ee5345407b63ad469be65bc050a6762bf0534540d3461a819de65bc0b5e1b034f0534540d3461a819de65bc09ed32cd0ee53454044a09f4e9ee65bc0f1d187d3ee534540
  bbox:
  - -111.6034173
  - 42.6554329
  - -111.6031693
  - 42.655768
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 87001582 — Caribou County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1919 detached two-story Neoclassical courthouse on raised basement, long rectangle, nine-bay front with centred entrance, corner bays slightly outset with stepped-up roofline, buff pressed-brick veneer, flat roof, concrete foundation, outset brick pilasters with molded capitals, white pressed-metal denticulated cornice/capitals/watercourse, pediment on brackets over entrance, round-arched second-story corner windows, other windows rectangular. Photos viewed from west (full + entry detail).

## Match decision

Chosen 80f06c29 v1 name-sim 1.00 'Caribou County Courthouse' area692.2m2 20.3x37m at NRHP point, exact-name identity. Rejected senior-center and distant candidates.
Anchor = footprint ring vertex-mean (-111.603294425, 42.6556628), never the NRHP point
(-111.60311510899999, 42.65568065400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.0x20.3 m block on footprint axes
   (u at 90°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 9.3 m / total 10.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.74, 0.6, 0.44, 1], roof [0.45, 0.42, 0.4, 1], accent [0.92, 0.9, 0.86, 1], texture brick.
Gaps: Side bay counts inferred from long elevation rhythm; basement windows simplified. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 87001582

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Rear elevation is blank and side bay counts/basement windows are inferred/simplified.
footprintProblem: none

Exact-name footprint, detached two-story nine-bay Neoclassical massing, outset corner bays with stepped roofline, pilasters, white cornice/watercourse, entrance pediment/steps, arched upper corner windows and buff brick all match text/photos.
