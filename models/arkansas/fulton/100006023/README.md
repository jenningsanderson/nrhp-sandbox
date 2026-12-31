---
nrhp_ref: '100006023'
name: Castleberry Building
state: arkansas
county: fulton
city: Salem
address: 102 South Main St.
gers_id: b59022ba-05ca-4dbb-93d0-3af2342cfddf
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.82243963
lat: 36.3709121
eave_height_m: 8.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006023.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006023.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006023
sculpt: sculpt.py
anchor:
  lon: -91.82243963
  lat: 36.3709121
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f7ccd17a0f456c07959130b7c2f4240bd5e5095a5f456c0dec25f387c2f4240f3fee494a5f456c0469a7807782f42406d753925a0f456c004abeae5772f42401f7ccd17a0f456c07959130b7c2f4240
  bbox:
  - -91.8226064
  - 36.3708465
  - -91.8222713
  - 36.3709784
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006023 — Castleberry Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Nomination Text+Photos PDFs not digitized. Secondary sources: 1904 vernacular Romanesque limestone commercial building, dominant on Salem courthouse square, two-story (retail 1st, offices/storage 2nd), large arched windows front and north sides, corner lot, metal awning removed after 90+ years, iron balcony added in recent renovation. Bay counts inferred regular arched rhythm, flagged. No Mapillary within 400m.

## Match decision

Chosen GERS `b59022ba-05ca-4dbb-93d0-3af2342cfddf` v1, score 90.0, dist 0.0 m,
area 420.3 m², sources OpenStreetMap. score 90.0 point-in-footprint area 420.3m2, margin 57 over adjacent Main St block south; 30.0x14.4m corner block, narrow west front on S Main, long north side. Identity high, detail evidence thin.
Anchor = footprint ring vertex-mean (-91.82243963, 36.37091210), never the NRHP point
(-91.82247014599994, 36.370911739000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.0×14.4 m on footprint axes (u at -1°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos/secondary sources as flagged.
3. Refinement: bands, chimneys, porch/balcony/steps, signage bands as documented; lettering not modelled.
5. Judge fix (HELD 3.2, not digitized): removed invented south/east arched rhythm, parapet band and band course; only documented large arches on front (west) and north (5 larger north bays, count inferred), plain flat roof cap, documented iron balcony retained. Awaiting separate re-judge.

Eave 8.0m/total 8.6m two tall commercial storeys + parapet, inferred; no Overture height. Palette from materials/evidence; colours not stated are inference, flagged above.
Unseen elevations follow documented rhythm. Mapillary checked where noted in evidence; not used unless stated.

## Judge reviews

# Judge — 100006023 Castleberry Building

Scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Nomination not digitized: the regular arched bay rhythm on all elevations, storefront treatment and parapet are inferred, with no Romanesque cornice/arch detailing or documented bay count to verify against.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cache nomination evidence in cache-lincoln-fulton.

Evidence: secondary only — 1904 two-storey limestone Romanesque commercial block, large arched front/north windows, corner lot, recent iron balcony, awning removed. Render: 30x14.4 m flat-parapet limestone block, arched openings both floors, balcony deck/rail on west front, band course. South/east arches and ground-floor retail openings are invented regularity; balcony reads as plain deck. Footprint point-in, identity high. Regression/detail: arches consistent, no chimney/dormer/signage invented, but over-regular windows exceed evidence.

Re-verified 2026-12-31 by separate judge pass: candidate.gltf identical to rounds/stage-3.gltf, render sheet and cache Section 7/photos (or not-digitized placeholder where stated) re-checked; scores/verdict above stand. No sculpt.py edited.

## Re-judge (stage-5 fix)

Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: Nomination not digitized: west/north large arches are documented in kind but bay counts/storefront/parapet are inferred, south/east elevations are now blank, and no Romanesque cornice/arch detailing is modelled.
footprintProblem: none

Regression check vs stage-3: candidate.gltf = rounds/stage-5.gltf, re-rendered (blank south/east faces visible; west/north arches + iron balcony in sculpt); invented south/east arched rhythm, parapet band and band course removed, plain flat cap substituted. No chimney/dormer/signage invented and window regularity reduced to documented elevations, but blank elevations/dark inferred roof cap keep it held.
