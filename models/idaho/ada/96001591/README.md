---
nrhp_ref: '96001591'
name: Idaho State Forester's Building
state: idaho
county: ada
city: Boise
address: 801 S. Capitol Blvd.
gers_id: 65e1d3db-3c6f-40b7-a550-fef5ca40a1c6
overture_version: 2
status: held
held_reason: held pending review
lon: -116.2083118375
lat: 43.60957765
eave_height_m: 3.7
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001591.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001591.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001591
sculpt: sculpt.py
anchor:
  lon: -116.2083118375
  lat: 43.60957765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000357f4c6b530d5dc04332891f08ce4540aa059bdf550d5dc08f392a920ace454009a9dbd9570d5dc0c78ca66906ce45404557337c550d5dc099fad40c04ce4540282a1bd6540d5dc0744ccc6905ce454016911788540d5dc0f7729f1c05ce4540586c38d1530d5dc03e33d29c06ce454082300109540d5dc09d972fd406ce4540357f4c6b530d5dc04332891f08ce4540
  bbox:
  - -116.208487
  - 43.6094986
  - -116.2082165
  - 43.6096976
publishable: false
footprint_problem: none
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001591 — Idaho State Forester's Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical, hash-verified).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-and-a-half-story peeled round-log building, side-gabled, smaller perpendicular entry gable east (truncated T), vertical board gable ends, shingled entry bay, all windows 8-over-8 sash, east three bays with paired windows flanking entry, north/south gable ends with pair+single below and two windows+vent above, west rear door with shed roof and two window pairs, wood-shake roof, exposed rafter ends, brick chimney rear. Photos: east front, gable-end/rear oblique.
Quoted: "one-and-a-half story, rectangular building" / "side-gabled structure with a smaller, perpendicularly projecting gable on the east elevation" / "vertical board is used in the gable ends, and the projecting entry bay is sided with wood shingles" / "All windows on the building are 8-over-8 double-hung sash" / "Five stairs reach the top of the porch".

## Match decision

Point-in named The Cabin outline; T outline (main block + east entry bay) converges exactly with documented plan. Small 89 m2 outline NW rejected as neighbouring structure.
Chosen GERS 65e1d3db-3c6f-40b7-a550-fef5ca40a1c6 v2 score 90.0 dist 0.0 m, area 255 m2.
Anchor = footprint ring vertex-mean (-116.2083118375, 43.60957765), never the NRHP point [-116.20838732499999, 43.60964351300004].
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -35 deg from east);
   documented size inset with demoted 0.35 m plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], pale frames, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/steps, dormers as documented;
   lettering not modelled. Two-tone split kept where documented materials change.

Heights eave 3.7 m / total 7.6 m. Eave 3.7 m / total 7.6 m (chimney) from one-and-a-half-story form and photo proportion; approx 4,000 sq ft documented.
Wall [0.45, 0.34, 0.24, 1], roof [0.42, 0.38, 0.34, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard;
wall baseColorFactor left white/absent so the texture carries the colour.
Gaps: No documented plan dimensions beyond approx 4,000 sq ft; outline T-plan taken as truth. Log coursing suggested by corner log-ends only. Extant as named The Cabin footprint in Overture 2026-12-16.0. Mapillary not used.

## Judge reviews

# Judge — 96001591 Idaho State Forester's Building (stage-3)
Scores: M3.5/O3.5/F3.5/Mat3.5/FP4.5 = 3.70
Verdict: PASS
Largest discrepancy: Entry gable is low and small against the main roof (photo entry gable rises much higher), gable-end triangles render roof-grey instead of vertical board, and the east front carries one extra window in a side bay.
footprintProblem: none
Evidence
- Candidate byte-identical to rounds/stage-3.gltf (sha256 0d82478b03f8, 3,511 tris); z-buffered texture-aware front/back/left/right/plan/iso renders viewed.
- NPS Section 7 + Photos: 1.5-story peeled round-log, side-gabled with smaller perpendicular east entry gable (truncated T), vertical-board gable ends, shingled entry bay, 8-over-8 sash, east three bays with paired windows flanking entry, north/south gable ends pair+single below and two windows+vent above, west rear door with shed roof and two window pairs, wood-shake roof, brick chimney rear — T plan, log coursing with corner log-ends, entry vent, rear door/pairs and chimney all render correctly.
- Match: point-in named The Cabin outline, T outline converges with documented plan; footprint fits with no plinth overshoot. Steps render fewer than the documented five stairs (minor).
- Rendered colour: brown log texture convincing; entry bay and gable triangles grey-brown (shingle/board distinction weak), roof plain shake-grey. Eave 3.7/total 7.6 m plausible for 1.5 stories; no cap applies.
