---
nrhp_ref: '93000384'
name: Enders Hotel
state: idaho
county: caribou
city: Soda Springs
address: 76 S. Main St.
gers_id: 2a8b37f4-9da1-46fd-963d-4af892d73776
overture_version: 1
status: finished
held_reason: null
lon: -111.60405
lat: 42.657350825
eave_height_m: 11.0
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000384
sculpt: sculpt.py
anchor:
  lon: -111.60405
  lat: 42.657350825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007f45c88aabe65bc09031772d215445409369d9ffa5e65bc0ef39b01c215445408d4de1f7a5e65bc0e08dbbf7265445407929d082abe65bc0ecc5ab07275445407f45c88aabe65bc09031772d21544540
  bbox:
  - -111.6042201
  - 42.6572605
  - -111.6038799
  - 42.6574411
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

# 93000384 — Enders Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: assumptive/merged match flagged; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1919 three-story Commercial Style hotel oriented east, light-grey brick east facade, metal cornice with block modillions/cartouches capping piers, paired 1/1 double-hung sash recessed between piers with shutters, parapet with central triangular name block, ground floor three bays (centre lobby entrance, side shops, marble trim, marquee), upper levels C-shaped opening south, other walls common orange brick with segmental-arch 1/1 sash. Photos viewed east and east/south.

## Match decision

Chosen 2a8b37f4 v1 name-sim 1.00 'Enders Hotel' area547.0m2 27.9x20m at NRHP point, exact-name identity. REJECTED nearest f3465163 (1291m2, 63.6m long merged block east across Main St) despite score32/dist8, and fire-station candidate 89f1eba7.
Anchor = footprint ring vertex-mean (-111.60405, 42.657350825), never the NRHP point
(-111.60398482, 42.65729708200007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.0x27.9 m block on footprint axes
   (u at 90°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 11.0 m / total 12.3 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.72, 0.68, 0.62, 1], roof [0.4, 0.37, 0.34, 1], accent [0.58, 0.36, 0.28, 1], texture brick.
Gaps: C-courtyard upper plan simplified; lettering not modelled. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 93000384

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Upper paired 1/1 sash are modelled as single wide windows and orange-brick side/rear walls are given the light-grey front colour.
footprintProblem: none

Exact-name footprint correctly preferred over the merged block across Main St; three-story massing, C-shaped upper plan, piers, cornice, triangular name block, three ground bays and marquee match east/south photos.
