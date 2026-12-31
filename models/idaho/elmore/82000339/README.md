---
nrhp_ref: '82000339'
name: Gorby Opera Theater
state: idaho
county: elmore
city: Glenns Ferry
address: Idaho St.
gers_id: 81e815ad-8fbf-4ad5-aebf-005718480bc6
overture_version: 2
status: finished
held_reason: null
lon: -115.2986069
lat: 42.9541462
eave_height_m: 9.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000339.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000339.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000339
sculpt: sculpt.py
anchor:
  lon: -115.2986069
  lat: 42.9541462
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003235ae241ed35cc0896e0734227a4540ce16b5a01cd35cc09f39909a1b7a4540763980d918d35cc0448c32761d7a4540a52a12b81ad35cc0707ced99257a45407ae7ab3f1dd35cc0821b295b247a4540b01413e51cd35cc04260e5d0227a45403235ae241ed35cc0896e0734227a4540
  bbox:
  - -115.2987148
  - 42.9539674
  - -115.2983917
  - 42.9542725
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000339 — Gorby Opera Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
footprint_problem: merged — historic portion modelled at documented scale inset, additions demoted.

## Evidence (Section 7 read; nomination photos viewed)

1914 Gorby Opera Theater, 42x100 ft brick with concrete trim, unbroken rectangle, scenehouse rear, parapeted front with central round-arched entry, storefront at left opposed by pair of small windows right, battered-base pilasters with geometric dropped caps, coffered arch band with keystone, paired round-arched windows each side of upper facade, stepped parapet crests. Photos viewed: from southeast and arch detail with marquee.

## Match decision

REJECTED nearest/top 14c125b0 (61 m2, 7.9x7.8 m - absurd vs documented 42x100 ft/390 m2). Chosen 81e815ad 11.9 m south, 538 m2 merged envelope; historic 12.8 m width modelled inset at documented scale (footprint_problem: merged), depth 29 m matches 100 ft. L-shaped 7cb67711 NW rejected as neighbouring fabric.
Anchor = footprint ring vertex-mean (-115.2986069, 42.9541462), never the NRHP point
(-115.29835459799995, 42.954277741000055). Chosen candidate score 28.1, dist 11.9 m,
area 538.2 m2, evidence ['dist 11.9m'].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.8x29.0 m block on footprint axes (u at -162°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 9.0 m / total 9.6 m from nomination form, documented dimensions
and photo proportion. Wall [0.52, 0.3, 0.22, 1], roof [0.36, 0.32, 0.3, 1], accent [0.8, 0.74, 0.64, 1], texture brick.
Gaps: Inset lateral position within merged envelope approximate; marquee lettering not modelled. Mapillary not used — NPS text/photos were sufficient.

## Fix note

Stage-5 fix (2026-12-30): front = -v parapeted face (photo from southeast), storefront left/small pair right; parapet rebuilt as front wall with flat coping, concrete straps with dropped tabs, stepped centre/corner crests and bay tabs (not a raised slab); central arch enlarged with coffered voussoir band, keystone, vestibule double doors; paired arched upper windows with common sills/drop ornaments, plain dark sash; marquee seated on posts + hangers tied to facade, blade sign seated on marquee; historic 42x100 ft block inset in merged envelope with low demoted side addition.
Rounds now include `rounds/stage-5.gltf` (= candidate).

## Judge reviews

# Independent judge — 82000339

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Facade reads as a raised parapet slab: central round arch, coffered arch band and stepped crests are compressed/illegible in render, marquee is a floating slab, and historic width is inset in a merged envelope.
footprintProblem: merged

42x100 ft brick massing, storefront left, small window pair right, paired round-arched upper windows, pilasters and concrete trim match text/photos in placement.
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Stepped parapet crests render exaggerated as posts and the historic 42 ft width is inset at approximate offset in the merged envelope; central arch, paired arched windows and seated marquee now read correctly.
footprintProblem: merged
