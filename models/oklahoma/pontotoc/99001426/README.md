---
nrhp_ref: '99001426'
name: Sugg Clinic
state: oklahoma
county: pontotoc
city: Ada
address: 100 E. 13th St.
gers_id: 191d2d3e-83c3-4360-91f1-edccbf5e8b7d
overture_version: 1
status: finished
held_reason: null
lon: -96.67835313
lat: 34.77256153
eave_height_m: 11.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001426.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001426.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001426
sculpt: sculpt.py
anchor:
  lon: -96.67835313
  lat: 34.77256153
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003c269c27682b58c08de1fb2ce0624140a766c526682b58c031c6d166e66241403429aa236c2b58c04303b16ce6624140994ddb1a6c2b58c0b760a92ee06241403c269c27682b58c08de1fb2ce0624140
  bbox:
  - -96.6784753
  - 34.7724663
  - -96.6782319
  - 34.772657
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 99001426 — Sugg Clinic

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

1947 three-story Art Moderne clinic, rectangular, flat roof/parapet with dark-green coping, light-green glazed terra-cotta walls, dark-green belt courses/sills/lintels/base, symmetrical stepped south facade with massive central bay, glass-block entry surround/sidelights/transom, tall glass-block + 12/12 windows, curved corners/corner windows, rooftop brick penthouse, signage lettering not modelled. Photos 1-2 viewed (south, NE).

## Match decision

Chosen 191d2d3e score64.4 dist0.6m area465.8m2 name-sim1.00 'Sugg Clinic', margin 46.0; 22.3x21.1m rectangle.
Chosen GERS `191d2d3e-83c3-4360-91f1-edccbf5e8b7d` v1, score 64.4, dist 0.6 m,
area 465.8 m², Overture height None, sources ['OpenStreetMap'].
Anchor = footprint ring vertex-mean (-96.67835313, 34.77256153), never the NRHP point
(-96.67847313299995, 34.77246119900008).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -11.2..11.1 m at 0°, v -10.5..10.6 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.

Heights eave 11.4 m / total 12.6 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 99001426 Sugg Clinic
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/4/4 = 3.70
Verdict: PASS
Largest discrepancy: curved corners/corner windows and stepped central bay/glass-block entry surround are simplified to a rectangular block with green banding.
footprintProblem: none
Critique: Three-story flat-parapet massing, dark-green coping/belt courses, regular windows and rooftop penthouse match Art Moderne photos; named footprint 64.4 at 0.6 m, light-green terra-cotta palette coded.
Regression/detail check: Window grid regular; penthouse documented, no spurious dormers/spire, signage lettering absent.
