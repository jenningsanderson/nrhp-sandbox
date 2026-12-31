---
nrhp_ref: '73000679'
name: Pocatello Carnegie Library
state: idaho
county: bannock
city: Pocatello
address: 105 S. Garfield Ave.
gers_id: fedc3551-13de-406e-bc34-6f56b1536925
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.452717817
lat: 42.860319933
eave_height_m: 8.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000679.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000679.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000679
sculpt: sculpt.py
anchor:
  lon: -112.452717817
  lat: 42.860319933
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f1d7648dfa1c5cc0f79b3f5c286e4540976f229ffc1c5cc03a2174d0256e4540922eec1ffa1c5cc0660eee73216e4540bab8324dfd1c5cc03882548a1d6e45405ef6eb4ef71c5cc0d8fad813136e45405a345310f21c5cc0c3013e89196e4540f1d7648dfa1c5cc0f79b3f5c286e4540
  bbox:
  - -112.4529603
  - 42.8599572
  - -112.4522744
  - 42.8606067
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

# 73000679 — Pocatello Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1907 Carnegie, small Palladian villa, cruciform plan, raised basement (2ft below sidewalk), pedimented gable endings, beige pressed brick, light sandstone trim, hipped roof slightly above gabled cross arms, paired brick pilasters flank arched entry and large rectangular windows, stone triglyphs in narrow frieze, 'Public Library' letters entry facade (lettering not modelled), 14ft reading/stack ceilings, two-story effect. Photo: arched entry, pediments, pilasters. Modern Marshall addition/atrium south connects historic block.

## Match decision

ASSUMPTIVE merged footprint: chosen fedc3551 v2 score32.8 dist20.5m area1831m2 named 'Marshall Public Library' — historic Carnegie is incorporated in that complex (105/113 S Garfield), name/address convergence. Rejected 4462d75f (727m2 west across Garfield, nearer but unnamed/different parcel) and 8239583d (246m2 NE neighbor). Historic cruciform block inset at NW/NE end of merged outline; modern addition demoted/not modelled at full scale.
Anchor = footprint ring vertex-mean (-112.452717817, 42.860319933), never the NRHP point
(-112.45316120299998, 42.860576568000056). Overture 2026-12-16.0, GERS fedc3551-13de-406e-bc34-6f56b1536925 v2,
score 32.8, dist 20.5m, area 1830.9m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 65.6x34.0 m frame u at 130.2° (see sculpt.py), roof/tower massing per nomination. Inset historic block center u=+19,v=-5 in footprint frame; front NE -v.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 8.6 m / total 11.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.78, 0.68, 0.52, 1], roof [0.4, 0.36, 0.32, 1], accent [0.88, 0.82, 0.7, 1], texture brick.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

Stage-5 fix (judge defects): plain dark sash/arch openings via local seated-box helpers (outward from historic block centre, no fan/X muntins); historic cruciform block articulated inside the merged outline: trim plinth under the historic block, low demoted modern-addition mass with flat roof cap and dark atrium link separated from it, pediment/triglyph trim and pilasters seated on the front. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. FOOTPRINTS/anchor unchanged. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.
footprintProblem: merged-modern-addition — 1831m2 Marshall Library outline, historic cruciform inset, anchor is merged-outline vertex mean

## Judge reviews

# Independent judge — 73000679

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Historic Carnegie block is inset in a merged modern complex footprint; placement/anchor do not root the historic building alone.
footprintProblem: merged-modern-addition — 1831m2 Marshall Library outline, historic cruciform inset, anchor is merged-outline vertex mean

Arched entry, pedimented cross arms, beige brick and large windows present, but footprint fit fails pass bar.

## Independent re-judge (stage-5)

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Historic cruciform block is dwarfed by the huge flat-roofed modern addition slab in the merged footprint.
footprintProblem: too-big
