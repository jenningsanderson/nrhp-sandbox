---
nrhp_ref: '00000756'
name: Dorman, Henry W. and Ida Frost, House
state: idaho
county: canyon
city: Caldwell
address: 114 Logan St.
gers_id: b0123b81-192e-454e-b1de-d8eaf3afd5de
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.69726033333335
lat: 43.654837500000006
eave_height_m: 8.4
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000756.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000756.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000756
sculpt: sculpt.py
anchor:
  lon: -116.69726033333335
  lat: 43.654837500000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001f317a6ea12c5dc022fab5f5d3d3454060066344a22c5dc022fab5f5d3d345408f8aff3ba22c5dc04ad40b3ecdd34540446ff1f09e2c5dc01a506f46cdd345402c2d23f59e2c5dc049a0c1a6ced345407ae40f069e2c5dc049a0c1a6ced3454062a2410a9e2c5dc0ca1649bbd1d345402c2d23f59e2c5dc0fa9ae5b2d1d3454014eb54f99e2c5dc0b1868bdcd3d34540253ca1d79f2c5dc0b1868bdcd3d345400dfad2db9f2c5dc01c0934d8d4d345401f317a6ea12c5dc01c0934d8d4d345401f317a6ea12c5dc022fab5f5d3d34540
  bbox:
  - -116.697404
  - 43.654701
  - -116.697145
  - 43.654933
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000756 — Dorman, Henry W. and Ida Frost, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials candidate = candidate). No stage-4: judge gate scores stage 3.
Status held: awaiting independent judge. No judge scores claimed.
Identity confidence: high (point-in-footprint, documented dims).

## Evidence (Section 7 read; Photos PDF viewed)

Two-story Neo-Classical Revival house, main section 46ft wide by 51ft5in long, L-shaped east wing extending 13ft6in, south additions adding 16ft4in, raised concrete daylight basement, bevel siding, boxed cornice, flat asphalt roof behind solid wooden parapet, paired/triple 16-over-1 double-hung windows, symmetrical north facade with two-tiered portico on two fluted Doric columns, second-story balustrade and French doors, Doric corner pilasters, brick chimney on west. Photo shows white flat-roofed block with full-height portico.

## Match decision

Point-in-footprint; 25.6x20.7m outline encompasses main block plus wing/additions at documented total extents, so main block modelled at documented size with wing/additions demoted.
Candidate b0123b81-192e-454e-b1de-d8eaf3afd5de v2, score 90.0, dist 0.0m, area 434.6m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-116.69726033333335, 43.654837500000006), never the NRHP point [-116.69715046199997, 43.65475072100003].

## Model / stages / palette / heights

1. Massing: documented-form block 15.7x14.0m in footprint frame (u at 90.4°), offset (1.5,0) from anchor; roof form per nomination.
2. Openings/features: doors/plain sash per Section 7/photos; no invented regular grids on unseen faces beyond documented counts.
3. Materials: wall [0.86, 0.84, 0.78, 1], roof [0.32, 0.32, 0.34, 1], dark glazing accent [0.10, 0.14, 0.18, 1], texture clapboard; eave 8.4m / total 9.3m from nomination stories/dimensions and photo proportion.

Gaps: 16-over-1 muntin pattern shown by single meeting rail only; south addition fenestration irregular in text and kept minimal. Mapillary not used — NPS text/photos were sufficient.

## Fix round (stage 5)

Judge (stage 3): Scores: 3.5/3/3/3.5/3.5 = 3.3; Verdict: HELD; Largest discrepancy: Two-tier portico too narrow/small and paired/triple 16-over-1 windows reduced to sparse singles.; footprintProblem: none

Fix: Two-tier portico widened (columns at +/-3.5m, balcony/entablature 8.9m wide) with balustrade rails on three sides and corner pilasters; facade windows rebuilt as triple lower / paired upper plain tall sash, side windows paired; wing/additions shrunk/demoted. Rendered 4 azimuths and compared with stage 3 (regression/detail pass: plain flat/segmental sash only, no X/star/pointed-arch panes; dark glazing accent [0.10,0.14,0.18]; wall colour via baseColorFactor, write_model stage=5). `rounds/stage-5.gltf` saved; `sculpt.py` builds it as `candidate.gltf` with no arguments, FOOTPRINTS embedded.

Remaining: 16-over-1 muntins shown by meeting rail only. Ship everything; held status retained pending independent re-judge, no new scores claimed.

## Fix round (stage 6)

Judge (stage 5) largest discrepancy addressed: Portico columns stoutened (r 0.36->0.48) with bases/capitals centred on the facade/door, deeper entablature seated on capitals, thicker balcony slab with brackets; blank wing/addition boxes given seated plain sash on their exterior faces, inset flat roofs and wall parapets instead of dark roof slabs; daylight-basement sash added.
Openings verified exterior-proud: plain sash/door helpers are boxes centred on the
wall plane protruding ~0.085m each side (not face-segment offsets), so east/west
end-wall openings are visible, not sunk; plain sash only, glazing accent
[0.10,0.14,0.18], rendered baseColorFactors checked in candidate.gltf.
Rendered 4 azimuths and regression-compared with stage 5. `rounds/stage-6.gltf`
saved; `sculpt.py` builds it as `candidate.gltf` with no arguments (candidate ==
stage-6 verified), FOOTPRINTS embedded, anchor = footprint ring vertex-mean.
Held status retained pending independent re-judge; no new scores claimed.

## Judge reviews

Scores: 3.5/3/3/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Two-tier portico too narrow/small and paired/triple 16-over-1 windows reduced to sparse singles.
footprintProblem: none

Final scores: 3.5/3.5/3/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Two-tier portico columns/entablature too slender and offset; wing/addition blocks are blank dark-roofed boxes.
footprintProblem: none

Final scores: 3.5/3.5/3/3/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Two-tier portico still narrow/underscaled vs photo and dark flat-roof slab dominates; beige speckled walls vs white weatherboard, paired/triple 16-over-1 only partly read. Stage-6 stouter columns/wing sash improve on stage 5, no regression.
footprintProblem: none
