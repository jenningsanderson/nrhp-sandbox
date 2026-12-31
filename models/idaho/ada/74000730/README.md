---
nrhp_ref: '74000730'
name: Union Pacific Mainline Depot
state: idaho
county: ada
city: Boise
address: 1701 Eastover Ter.
gers_id: f09b45f7-de0f-4976-875e-ad4eedf01870
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.21463085
lat: 43.60204963333334
eave_height_m: 7.5
total_height_m: 27.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000730.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000730.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000730
sculpt: sculpt.py
anchor:
  lon: -116.21463085
  lat: 43.60204963333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000faa8d08ab90d5dc0d535a49b0ecd4540c0b33d7ac30d5dc0129150e916cd4540fa809b20c50d5dc0f0e082c712cd45406c7bbb25b90d5dc0f61e78c608cd454091fe4ddeb60d5dc0a583f57f0ecd4540fbd97ee8b80d5dc063ea533310cd4540faa8d08ab90d5dc0d535a49b0ecd4540
  bbox:
  - -116.2151567
  - 43.6018303
  - -116.2142864
  - 43.6022617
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

# 74000730 — Union Pacific Mainline Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Campanile crown rebuilt at documented scale: octagonal drum (panelized prism) with arched louver openings on four faces, battlement blocks, four corner obelisk pinnacles, and a steep octagonal tile spire to the 27.5 m total; clock discs given trim hubs; waiting-room arches now dark glazed openings on both sides with upper arched windows both sides (not brown doors one side only); office dormers enlarged, office windows both sides; projecting stucco eave cornices; plinth lowered to 0.18 m light platform tone. Outline still includes platform/wing remainder — too-big cap stands.
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Spanish colonial, "white stucco walls" and "orange tile roofs"; waiting room, lower office wing and campanile asymmetrical; campanile octagonal crown, obelisks, arched louvered windows, battlements; office hip roof with four dormers. Photo: tower, gabled waiting room.

## Match decision

Candidate 0 named Boise Union Depot, area 1,167 m2, dist 25.0 m, long NW-SE outline with NE wing at SE end. Rejected small unnamed houses 88-154 m away. Outline includes platform/wing remainder, demoted as plinth.
Anchor = footprint ring vertex-mean (-116.21463085, 43.60204963333334), never the NRHP point
(-116.21401219399996, 43.602109806000044). County verified Ada in matches record.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -29.8 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 7.5 m / total 27.5 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.9, 0.86, 0.78, 1], roof [0.72, 0.38, 0.2, 1],
accent [0.10, 0.14, 0.18, 1], texture stucco; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Exact internal division of long outline inferred from text/photo; tower height from photo proportion; lettering/clock detail simplified to disc.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 74000730 Union Pacific Mainline Depot (stage-3)
Scores: 3/2/3/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Outline includes platform/wing remainder (1,167 m2) — too-big cap; campanile crown is a token pyramid
footprintProblem: too-big

Asymmetrical waiting room, lower office wing and campanile in white stucco (texture mean 0.91,0.85,0.78) with orange tile roofs (0.72,0.38,0.20) match nomination/photo; plan shows long NW-SE outline with NE wing. Campanile lacks octagonal crown detail, obelisks, battlements and louvered arches (two dark slits, faint clock disc); waiting-room arched openings render as brown doors on one side and are missing on the other; office dormers are tiny. Plinth is a thin demoted line, correctly inset, but the merged outline itself overstates the building, so too-big caps the verdict. Height 27.5 m, 10,566 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: outline still includes the platform/wing remainder (too-big cap) and the campanile crown remains a low pyramid with token obelisks
footprintProblem: too-big

White stucco and orange tile, asymmetrical waiting room/office wing, arched openings on both sides, clock discs and enlarged dormers read; the 0.18 m plinth is demoted. The octagonal drum/louvres do not read at scale against the NPS photo. Candidate byte-identical to stage-5; 15,220 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
