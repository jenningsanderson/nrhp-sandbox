---
nrhp_ref: '82000268'
name: Budge, Julia, House
state: idaho
county: bear-lake
city: Paris
address: 57 W. 1st, North
gers_id: 0e7b479a-592e-40e3-8013-1f1a4d2c3858
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.4024108
lat: 42.2287155
eave_height_m: 3.2
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000268.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000268.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000268
sculpt: sculpt.py
anchor:
  lon: -111.4024108
  lat: 42.2287155
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000008aef204c2d95bc05e68aed3481d454008aef204c2d95bc03c2eaa45441d45408046e9d2bfd95bc03c2eaa45441d4540802c4487c0d95bc05e68aed3481d454008aef204c2d95bc05e68aed3481d4540
  bbox:
  - -111.402467
  - 42.228646
  - -111.402333
  - 42.228785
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

# 82000268 — Budge, Julia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1890s one-story tee-shaped shiplap frame cottage, front-facing gabled main block, gabled ell emerging at left, hip-and-ridge porch filling intersection, hipped rear section, one-room-wide main sections, entrances from front porch into both wings, porch hipped toward intersection on single turned post left front corner (others lost), scalloped bargeboards small pendant finials front/side gables, shed window heads curvilinear brackets, sash windows doubled on right front wing, corner framing. Photo from northeast.

## Match decision

Chosen score 39.6 dist 0.4m area 142.5m2 trapezoid 11.0x15.4m = cottage incl. rear section. Chosen GERS `0e7b479a-592e-40e3-8013-1f1a4d2c3858` v1, score 39.6,
dist 0.4 m, area 142.5 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4024108, 42.2287155), never the NRHP point
(-111.40246999199996, 42.22864298200005).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 11.0×15.4 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.2 m / total 5.8 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.86, 0.82, 0.74, 1],
roof [0.42, 0.38, 0.34, 1], trim (second tone) [0.95, 0.92, 0.86, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Front north; T split/porch from photo. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000268

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: The hip-and-ridge porch filling the tee intersection is reduced to a token post and notch between sprawling wings.
footprintProblem: none

Nomination/photo: one-story tee-shaped shiplap cottage, front gabled main block, left gabled ell, porch filling the intersection on a turned post, doubled sash on the right front wing, scalloped bargeboards. Model: tee wings, shiplap colour and some doubled windows are present, but wings sprawl, porch/bargeboards are weak and front openings do not match the photo.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): hip-and-ridge porch rebuilt filling the tee intersection at documented scale (deck, single turned post, rails, both entrances); wings compacted; doubled front sash and bargeboard/finial. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Intersection porch is still undersized beside the large open porch in the photo and bargeboards are weak.
footprintProblem: none

Re-judge: hip-and-ridge porch with deck/post/rails now fills the tee intersection, wings are compacted and doubled sash visible, but porch scale/detail remain short of the photo.

Fix round (stage-6, awaiting final re-judge; scores/verdict above unchanged): intersection porch enlarged to photo scale (deck/roof extended, turned post on pedestal with capital, beams/fascia, rails both sides, wider steps); scalloped bargeboards with drops and pendant finials up front and ell gable slopes, shed window heads with brackets on the front wing. Saved as rounds/stage-6.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

## Final re-judge (stage-6)
Final scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Intersection porch is largely hidden from the front and the ell scalloped bargeboard floats as a detached A-frame in iso.
footprintProblem: none

Stage-6 verified: porch deck/roof, turned post on pedestal, beams, rails and steps are enlarged; scalloped bargeboards with drops/pendant finials run up front and ell gables and shed heads with brackets sit over the doubled front sash. Candidate byte-identical to stage-6; textured renders show beige shiplap, tee-shaped main/ell blocks, hipped rear section and doubled windows matching the northwest photo in broad arrangement.

Massing/openings stay 3 because roof junctions collide, rear/side sash are invented, only one porch entrance reads clearly, height is 6.1 m vs 5.8 m total, and the ell bargeboard is offset from its roof slope. Model fits the trapezoid envelope (bbox 10.97x14.35 m), so footprintProblem none. Porch/bargeboard detail improved over stage 5 without a bbox regression.
