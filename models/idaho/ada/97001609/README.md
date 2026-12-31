---
nrhp_ref: '97001609'
name: Boulevard Mo-tel
state: idaho
county: ada
city: Boise
address: 1121 S. Capitol Blvd.
gers_id: f3e207f3-bcec-49b8-82a9-9ef59c80c686
overture_version: 2
status: held
held_reason: held pending review
lon: -116.21114875
lat: 43.60672565
eave_height_m: 3.1
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001609.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001609.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001609
sculpt: sculpt.py
anchor:
  lon: -116.21114875
  lat: 43.60672565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000003bcd5da6810d5dc070deee9bb1cd4540bf9d44847f0d5dc01de6cb0bb0cd4540ddfea6c17e0d5dc028d0cc38b2cd4540703c4448820d5dc04a86d2cdb4cd4540b4bcbc4a880d5dc0e859ff9da3cd4540c81fb182840d5dc00d3c52d8a0cd454028428fbd830d5dc02a63320ba3cd4540aa0606b5840d5dc053c83ac1a3cd4540574dc6e7840d5dc029ed6877a3cd454080812040860d5dc0292fe873a4cd45403bcd5da6810d5dc070deee9bb1cd4540
  bbox:
  - -116.2114436
  - 43.6064711
  - -116.2108616
  - 43.6070802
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

# 97001609 — Boulevard Mo-tel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical, hash-verified).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story 21-unit motor court forming a wide front-facing integrated U, simplified Tudor, fired-brick front, rough stucco side/rear, side-gabled asphalt roof with cross gables (chevron weatherboard gable ends) and gabled dormers above each unit entrance, narrow central passage between Units 10 and 11, single brick chimney rear, each unit door with two concrete steps + single 8-over-8 window. Photos: street front with cross gables, rear stucco bar, office detail.
Quoted: "twenty-one unit motor court forms a wide, front-facing, integrated 'U'" / "front elevation is laid up in fired brick" / "side and rear elevation is covered in rough finished stucco" / "gabled-roof dormers located above the entrance to each unit" / "narrow open passage which connects the front of the property with the rear building" between Units 10 and 11.

## Match decision

Named Boulevard Motel outline; clean U (rear bar + two street wings) converges with documented plan. Distant unnamed outlines rejected.
Chosen GERS f3e207f3-bcec-49b8-82a9-9ef59c80c686 v2 score 53.2 dist 11.0 m, area 695 m2.
Anchor = footprint ring vertex-mean (-116.21114875, 43.60672565), never the NRHP point [-116.21102704599997, 43.60678042200004].
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 63 deg from east);
   documented size inset with demoted 0.35 m plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], pale frames, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/steps, dormers as documented;
   lettering not modelled. Two-tone split kept where documented materials change.

Heights eave 3.1 m / total 6.2 m. Eave 3.1 m / total 6.2 m (chimney), ridge 5.4 m, from one-story form and photo proportion.
Wall [0.54, 0.32, 0.25, 1], roof [0.62, 0.6, 0.56, 1], accent [0.10, 0.14, 0.18, 1], texture brick;
wall baseColorFactor left white/absent so the texture carries the colour.
Gaps: Unit count per bar inferred from outline lengths (13 rear + 3 + 3 wing units modelled, passage at centre); neon sign and landscaping outside the footprint not modelled. Converted to housing 1994, extant as named Boulevard Motel footprint. Mapillary not used.

## Judge reviews

# Judge — 97001609 Boulevard Mo-tel (stage-3)
Scores: M3/O3.5/F2.5/Mat3.5/FP4.5 = 3.40
Verdict: HELD
Largest discrepancy: Defining cross gables are missing: the front renders as a plain side-gabled bar with token dormers instead of the repeated chevron-weatherboard cross-gable peaks in the photos, and the central open passage between Units 10 and 11 is blocked by a dark door-like panel under a continuous roof.
footprintProblem: none
Evidence
- Candidate byte-identical to rounds/stage-3.gltf (sha256 ba8d93dc838f, 7,976 tris); z-buffered texture-aware front/back/left/right/plan/iso renders viewed.
- NPS Section 7 + Photos: one-story 21-unit wide front-facing integrated U, simplified Tudor, fired-brick front, rough stucco side/rear, side-gabled asphalt roof with cross gables and gabled dormers above each unit entrance, narrow central passage, single rear brick chimney, each unit door with steps + single 8-over-8 window. Render has U plan, brick courtyard front, stucco rear with small windows, unit doors/windows and chimney, but only 19 units modelled (13 rear + 3 + 3 wings) and no cross-gable rhythm.
- Match: named Boulevard Motel outline, clean U converges with documented plan; footprint fit good, no cap — HELD on quality (F<3, mean<3.5), not footprint.
- Rendered colour: brick front and grey stucco rear correct split; roof pale grey, wing gable ends roof-grey not chevron weatherboard. Eave 3.1/ridge 5.4 m plausible; dormers token features score F down.

## Re-judge (stage-5)
Final scores: M4/O4/F3/Mat3/FP4 = 3.60
Verdict: PASS
Largest discrepancy: Cross-gable ends are plain cream with no chevron weatherboard pattern, dormers above unit entrances are token-sized, and rear windows read as small slits; roof intersections at the wing junctions are messy in iso.
footprintProblem: none
Evidence
- Independent re-judge, fixer self-scores ignored. Candidate byte-identical to rounds/stage-5.gltf (sha256 f9776cbb4658, 10,992 tris); own z-buffered texture-aware front/back/left/right/plan/iso renders viewed. No plinth.
- NPS text/photos: wide front-facing integrated U, 21 units, fired-brick front, stucco side/rear, side-gabled roof with repeated projecting cross gables, and the narrow central passage between Units 10 and 11 — cross gables and the open passage (gap in plan, split bar/roof) are now present, unit door/window rhythm reads on the front and wings, single rear chimney present.
- Match: named Boulevard Motel U outline converges with documented plan; FP4. Mean >=3.5, no category <3, FP>=3, no footprint cap.
