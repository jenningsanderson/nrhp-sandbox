---
nrhp_ref: '94001364'
name: Tamblyn, Agnes M., House
state: idaho
county: nez-perce
city: Lewiston
address: 1506 Seventeenth Ave.
gers_id: 92afcf4e-8c8f-4dfd-95b3-d5b44fcdbc3f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.01043001
lat: 46.40273168
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001364
sculpt: sculpt.py
anchor:
  lon: -117.01043001
  lat: 46.40273168
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003dcc03fdaa405dc069aa27f38f334740b39a09e1ac405dc0f8640ffe8f3347402a1323f0ac405dc0834655b88a3347400d45cbcbab405dc0dd499fb18a33474037c478cdab405dc096cbeb2d8a33474015fa0560a8405dc0cb54771b8a334740a49de458a8405dc035a3d57f8c3347405b5b785eaa405dc0c45dbd8a8c334740dedd6f59aa405dc0b148b8358e334740ba490c02ab405dc0054713398e3347403dcc03fdaa405dc069aa27f38f334740
  bbox:
  - -117.0105553
  - 46.4026522
  - -117.0102751
  - 46.4028318
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001364 — Tamblyn, Agnes M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

T-plan massing, top of T north-south, stem east-west, asymmetrical cross gable, cut-out first-story porch wrapping NE corner with second-story balcony above, outset box bay NW corner steep flared roof, deep recessed gable wall with prominent overhang over chamfered north wing, 2.5 stories high basement, coursed ashlar stone foundation, composition shingle walls/roof, stone chimney west rising above ridge, tripartite east window diamond transom, two front doors (south under porch, diagonal bay wall), rear one-story ell. Photo: tall north gable, porch/balcony, bay.

## Match decision

Chosen 92afcf4e v4 score90 point-in-footprint area282m2; rect 418m2 overstates T-plan, model T blocks inset within outline, not full rectangle. Rejected ee2e9289 neighbor.
Anchor = footprint ring vertex-mean (-117.010430010, 46.402731680), never the NRHP point
(-117.01042097199996, 46.40273117500004). Overture 2026-12-16.0, GERS 92afcf4e-8c8f-4dfd-95b3-d5b44fcdbc3f v4,
score 90.0, dist 0.0m, area 282.3m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 21.4x19.5 m frame u at 0° (see sculpt.py), roof/tower massing per nomination. Front north +v; T blocks inset, porch cut-out NE.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.2 m / total 10.6 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.72, 0.66, 0.55, 1], roof [0.4, 0.35, 0.3, 1], accent [0.9, 0.86, 0.78, 1], texture shingle-wall.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

Stage-5 fix (judge defects): plain dark sash/arch openings via local seated-box helpers (outward from historic block centre, no fan/X muntins); T-plan articulated: NW bay attached to the T-top corner with steep two-stage flared roof (was detached), cut-out NE porch deck + second-story balcony slab on s.cyl columns with side rails, east/west windows reseated on actual stem/T-top faces, north-gable overhang band. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. FOOTPRINTS/anchor unchanged. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.
footprintProblem: rect-overstates-T-plan — point-in, 282m2, T blocks inset in 418m2 rectangle

## Judge reviews

# Independent judge — 94001364

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Asymmetrical T/cross-gable, cut-out porch-balcony and steep flared NW bay are simplified into two parallel gabled blocks.
footprintProblem: rect-overstates-T-plan — point-in, 282m2, T blocks inset in 418m2 rectangle

Porch/balcony, bay, stone chimney and shingle palette present; complexity of photo front is under-modelled.

## Independent re-judge (stage-5)

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Cut-out porch/balcony is an oversized blank pale deck slab and the T-plan is inset in an overstated rectangular footprint.
footprintProblem: too-big
