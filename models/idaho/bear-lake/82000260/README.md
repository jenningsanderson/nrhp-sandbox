---
nrhp_ref: '82000260'
name: Ashley, George, Sr., House
state: idaho
county: bear-lake
city: Paris
address: W. 2nd, North
gers_id: 882960bd-c50d-4cef-9418-778b041f2e3d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.403084
lat: 42.2315055
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000260.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000260.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000260
sculpt: sculpt.py
anchor:
  lon: -111.403084
  lat: 42.2315055
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e09f5225cad95bc0faf202eca31d45408ba9f413ced95bc083c2a04ca31d45405b25581cced95bc013b70a62a01d4540b01bb62dcad95bc0a243e048a01d4540e09f5225cad95bc0faf202eca31d4540
  bbox:
  - -111.403205
  - 42.231454
  - -111.402963
  - 42.231565
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000260 — Ashley, George, Sr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Late-19th-c. tall 1.5-story shiplap frame Queen Anne: complex ell plan, wings of equal length south and east, 2-story entrance tower at intersection with hipped roof/short lateral ridge, jerkin-headed gable ends, jerkin-headed wall dormer east of tower, square 1-story bay centered front wing, half-hexagonal bays east and west, elaborate spindle millwork under front/clipped gables, scroll brackets under tower eaves, sharply pointed upper windows (paired, 2/2), lower 2/2 sash in coffered bays, shallow 2-story rear-west ell. Photos from southeast and south (gable millwork detail).

## Match decision

Point-in-footprint score 90.0 dist 0.0m area 218.5m2 19.9x12.3m envelope; wings/tower inset inside it. Chosen GERS `882960bd-c50d-4cef-9418-778b041f2e3d` v2, score 90.0,
dist 0.0 m, area 218.5 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4030840, 42.2315055), never the NRHP point
(-111.40303360599995, 42.23152298400004).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 19.9×12.3 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 5.6 m / total 9.2 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.7, 0.64, 0.54, 1],
roof [0.3, 0.28, 0.26, 1], trim (second tone) [0.92, 0.88, 0.8, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Front north to W 2nd North; wing split and rear ell proportions from photo/text inside envelope. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000260

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: The equal south/east wings and entrance tower sprawl diagonally in plan instead of reading as the compact tall ell in the photo.
footprintProblem: none

Nomination/photos: tall 1.5-story Queen Anne, complex ell with equal wings, two-story hipped entrance tower, jerkin-headed gables/dormer, square and half-hexagonal bays, pointed paired upper windows, spindle millwork. Model: wings, tower, bays and arched upper windows are attempted inside the point-in footprint, but massing is low/sprawling, roofs muddled and millwork absent.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): equal wings compacted and raised (eave 5.3 m, ridges 8.35 m) around taller entrance tower; jerkin dormer, pointed windows, spindle bands/brackets enlarged. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Blank end walls and absent spindle gable millwork; roof junctions still muddled.
footprintProblem: none

Re-judge: wings are compacted/raised around the entrance tower with jerkin dormer, pointed windows and bays visible in the point-in footprint, but ends/millwork remain weak.

Fix round (stage-6, awaiting final re-judge; scores/verdict above unchanged): blank ends filled (pointed jerkin-gable lights east and south, lower sash flanking bays, west/south upper rhythm); spindle millwork added as dense spindle friezes under front/end/tower eaves with verge spindles stepping up both jerkin gables and coffered bay aprons. Saved as rounds/stage-6.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

## Final re-judge (stage-6)
Final scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Pointed Queen Anne windows render as round arches and large blank wing/tower walls remain despite filled ends.
footprintProblem: none

Stage-6 verified: east/south jerkin-gable lights and flanking sash fill formerly blank ends; dense spindle friezes under front/end/tower eaves, verge spindles up jerkin gables and coffered bay aprons are visible in textured z-buffer renders. Candidate byte-identical to stage-6; weathered tan shiplap texture and cream trim read correctly.

Equal wings, entrance tower, square front bay, half-hexagonal side bays and jerkin dormer are present inside the 19.9x12.3 m envelope (bbox 17.5x11.18 m, height 9.2 m), but roof junctions remain muddled, front is modelled north against southeast/south photo evidence, spindlework is a dentil band rather than elaborate floral/geometric millwork, and several walls are still blank. No regression from stage 5; mean remains below pass.
