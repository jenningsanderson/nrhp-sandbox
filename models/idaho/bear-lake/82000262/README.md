---
nrhp_ref: '82000262'
name: Bear Lake Market
state: idaho
county: bear-lake
city: Paris
address: N. Main St.
gers_id: 5cac8a04-4080-4acb-85a9-4383c0880b8f
overture_version: 2
status: finished
held_reason: null
lon: -111.4014219
lat: 42.2271332
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000262
sculpt: sculpt.py
anchor:
  lon: -111.4014219
  lat: 42.2271332
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000002db5de6fb4d95bc00d36751e151d454015731074b4d95bc0f1b8a816111d4540daa84e07b2d95bc0213d450e111d4540c366800bb2d95bc0876a4ab20e1d4540d1967329aed95bc0b7eee6a90e1d4540e8d84125aed95bc00fd253e4101d454090c18a53add95bc00fd253e4101d4540a703594fadd95bc029e78bbd171d454010ea2285b2d95bc0fa62efc5171d4540f8a75489b2d95bc03dba1116151d45402db5de6fb4d95bc00d36751e151d4540
  bbox:
  - -111.401639
  - 42.22701
  - -111.401203
  - 42.227288
footprint_problem: none
publishable: true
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

# 82000262 — Bear Lake Market

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1890s/1916 two-story Bear Lake Market + tall one-story north sibling under same ownership, facades aligned on Main St: smooth red-brick veneer trimmed grooved red brick (lighter smooth brick on 2-story), ruddy yellow structural brick sidewalls; 2-story section 3 bays, centered inset entrance between plate-glass display windows, stair door extreme right, ribbed/leaded mezzanine light banks above storefront, six upper sash windows, outset darker brick courses framing windows/cornice, outset brick pilasters, concrete coping; 1-story section same motifs smaller, central entry with two doors to two shops, leaded mezzanine lights. Photo from southeast.

## Match decision

Point-in-footprint score 90.0 dist 0.0m but area 882.4m2 35.9x30.7m merged polygon incl. rear buildings: too-big. Both documented sections inset at documented frontage scale on east Main St frontage, demoted. Chosen GERS `5cac8a04-4080-4acb-85a9-4383c0880b8f` v2, score 90.0,
dist 0.0 m, area 882.4 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4014219, 42.2271332), never the NRHP point
(-111.40124879399997, 42.22716124500005).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 35.9×30.7 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 7.6 m / total 8.4 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.56, 0.28, 0.2, 1],
roof [0.36, 0.34, 0.32, 1], trim (second tone) [0.72, 0.42, 0.3, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture brick; wall material white baseColorFactor with tinted
texture. Gaps: Depth inset ~16m from east frontage; rear merged mass unmodelled; section split from photo. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000262

Scores: 3/4/3/4/1 = 3.00
Verdict: HELD
Largest discrepancy: The merged 882 m2 outline is filled to full depth, so a huge flat roof slab dominates behind the otherwise good storefront facade.
footprintProblem: too-big

Nomination/photo: two-story red-brick market plus tall one-story north sibling, aligned Main Street facades, plate-glass storefronts, leaded mezzanine lights, six upper sash, pilasters and concrete coping. Model: both facade sections, storefronts and upper windows read well, but the building is extruded through the merged rear-building polygon instead of inset at documented depth with a demoted remainder.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): both sections inset to 10.2 m documented depth on the Main St frontage; merged rear outline remainder demoted to 0.4 m muted plinth; parapet/cornice bands added. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Demoted merged rear-outline plinth still dominates plan/iso and side walls are white rather than brick.
footprintProblem: none

Re-judge: both Main Street sections, storefronts, mezzanine lights and upper sash read well and are inset to documented depth with remainder demoted, lifting too-big to none/FP3; plinth dominance and blank sides keep it held.

Fix round (stage-6, awaiting final re-judge; scores/verdict above unchanged): merged rear plinth quieted further (0.40 to 0.12 m, ground tone, tightened to the block, base band lowered/ground-toned); side/end walls given brick reading (deeper red wall, grooved-brick trim, coursing bands, outset end pilasters, south lower and north upper end sash). Saved as rounds/stage-6.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

## Final re-judge (stage-6)
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Demoted merged-outline plinth still dominates plan, and rear/end sash are invented.
footprintProblem: none

Stage-6 verified: plinth is 0.12 m ground tone and tightened (bbox 36.02x30.73 to 33.87x29.50 m); side/end/rear walls now read red brick with coursing, grooved trim and outset pilasters. Candidate byte-identical to stage-6; glTF texture average is red brick under white factor, so textured renders correctly show smooth red facade, darker trim, six upper sash, mezzanine light banks, plate-glass storefronts, centred entrance/stair door and tall one-story north sibling with central double doors, matching Section 7 and the southeast photo.

Features stay 3 because leaded/ribbed mezzanine glass, corbel/coping detail are thin bands and entrance inset is shallow. Both sections are inset at documented frontage/depth in the 882 m2 merged outline with demoted remainder (roughly 4x building area, not an 8x cap), hence footprintProblem none. No regression from stage 5.
