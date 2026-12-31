---
nrhp_ref: '91001870'
name: Largilliere, Edgar Walter, Sr., House
state: idaho
county: caribou
city: Soda Springs
address: 30 West Second South St.
gers_id: 95011a54-b403-4f3b-87bd-99a0c3d63a5c
overture_version: 1
status: finished
held_reason: null
lon: -111.60450744999999
lat: 42.6549767
eave_height_m: 3.5
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001870.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001870.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001870
sculpt: sculpt.py
anchor:
  lon: -111.60450744999999
  lat: 42.6549767
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008d25ac8db1e65bc068f62fffd75345400aa3b492b1e65bc058699c97d453454058d06a37b0e65bc070ab6a93d4534540d0317b34b0e65bc09852f245d653454029ae2afbaee65bc0b094c041d65345406b6fa6f8aee65bc0977accf6d75345408d25ac8db1e65bc068f62fffd7534540
  bbox:
  - -111.6045882
  - 42.6549248
  - -111.6044294
  - 42.6550292
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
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

# 91001870 — Largilliere, Edgar Walter, Sr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

c.1899 house extensively remodelled 1938, Shingle style, 1.5 stories facing south, original rectangle front-facing gable, 1938 east wing at rear/north making cross gables, entrance and brick chimney in inside corner of L, long low porch wrapping facade to entrance, 6/6 double-hung sash, shingles on walls/porch columns/roof, diamond shingle pattern in front gable, lava-rock foundation/cellar, later bank drive-up east and 1990-91 NW addition. Photos viewed north, south, southeast.

## Match decision

Chosen 95011a54 v1 name-sim 'Edgar Walter Largilliere Sr. House' area113.1m2 13x11.5m at NRHP point, exact-name identity. Rejected unnamed neighbours 89db90cc/b2c3c6cf.
Anchor = footprint ring vertex-mean (-111.60450744999999, 42.6549767), never the NRHP point
(-111.60445102699998, 42.65504321700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0x11.5 m block on footprint axes
   (u at 0°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.5 m / total 7.0 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.42, 0.36, 0.3, 1], roof [0.36, 0.32, 0.28, 1], accent [0.85, 0.82, 0.74, 1], texture shingle.
Gaps: Wing/porch extents from photos; NW addition simplified into rear mass. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 91001870

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: A disc window is modelled in the front gable where the nomination describes a diamond shingle pattern; porch wrap to the inside-corner entrance is incomplete.
footprintProblem: none

Exact-name footprint, 1.5-story Shingle-style cross gables, east rear wing, inside-corner chimney/entrance, long low front porch and shingle palette match photos; NW addition is simplified into rear mass.
