---
nrhp_ref: '86002158'
name: American Women's League Chapter House
state: idaho
county: nez-perce
city: Peck
address: 217 N. Main St.
gers_id: 3014a863-861a-49a5-9d57-02d658e24b2a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.422123675
lat: 46.475050817
eave_height_m: 3.3
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002158.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002158.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002158
sculpt: sculpt.py
anchor:
  lon: -116.422123675
  lat: 46.475050817
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000007b264575041b5dc04aa6f919cd3c4740c8ac8328041b5dc009a3fe1fcc3c47409f6120be021b5dc08b3963f3cc3c4740164d6727031b5dc0c08ea449ce3c47400b8b40ab021b5dc0c0eac891ce3c474087927f1c031b5dc066b33401d03c4740282b86ab031b5dc0d79c28aecf3c4740e0c03f00041b5dc01ed324c2d03c47408672a25d051b5dc0d7f84cf6cf3c4740e61eb704051b5dc043c9e4d4ce3c4740561c188a051b5dc03130e186ce3c4740c8c0f000051b5dc0e50e9bc8cc3c47407b264575041b5dc04aa6f919cd3c4740
  bbox:
  - -116.4222131
  - 46.4749794
  - -116.4220379
  - 46.4751208
publishable: false
footprint_problem: unsure-match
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

# 86002158 — American Women's League Chapter House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1909 one-story frame/stucco Prairie chapter house facing southwest on Main St, cruciform plan of two cross-gabled blocks, outset entry + flanking wings = seven-bay front, central door, three 6/6 sash either side, clapboard below sills / stucco above, corrugated metal gable roof, deep overhanging eaves, squat chimney NW wall with diagonal brick, AWL bas-relief in front gable. Photo confirms low horizontal front, dark lower band, central gable.

## Match decision

ASSUMPTIVE nearest<=25m: chosen 3014a863 v4 score20.9 dist19.1m area131m2 cruciform outline; centroid matches published coordinates for the chapter house. Rejected 85a25f4d (72m2 plain rectangle 19.2m) as too small/undifferentiated for seven-bay cruciform plan, and 398c0d94 (31.5m) as farther neighbor.
Anchor = footprint ring vertex-mean (-116.422123675, 46.475050817), never the NRHP point
(-116.42183714499998, 46.47516699100004). Overture 2026-12-16.0, GERS 3014a863-861a-49a5-9d57-02d658e24b2a v4,
score 20.9, dist 19.1m, area 131.1m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 12.4x14.1 m frame u at 22.8° (see sculpt.py), roof/tower massing per nomination. Front = -u face; wings along v, entry block outset -u, cross gables shallow.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 3.3 m / total 5.1 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.82, 0.78, 0.68, 1], roof [0.3, 0.32, 0.3, 1], accent [0.25, 0.22, 0.18, 1], texture stucco.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

Stage-5 fix (judge defects): plain dark sash/arch openings via local seated-box helpers (outward from historic block centre, no fan/X muntins); lowered wing cross-gable ridge/overhang so the central entry gable and seven-bay front read; larger seated plain sash, trim pilasters between all seven bays and eave bands on both front planes. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. FOOTPRINTS/anchor unchanged. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.
footprintProblem: unsure-match — assumptive nearest, dist 19.1m, cruciform 131m2 chosen over nearer plain rectangle

## Judge reviews

# Independent judge — 86002158

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Seven-bay front does not read cleanly: cross-gable roof mass overwhelms low wings and central entry gable.
footprintProblem: unsure-match — assumptive nearest, dist 19.1m, cruciform 131m2 chosen over nearer plain rectangle

Dark lower band, stucco walls, chimney and outset entry present; identity/placement capped by 19.1m assumptive match.

## Independent re-judge (stage-5)

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Roof mass still overwhelms the low wings and the seven-bay front reads with too few sash; side elevations are largely blank.
footprintProblem: unsure-match
