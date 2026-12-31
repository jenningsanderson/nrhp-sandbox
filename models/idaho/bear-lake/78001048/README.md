---
nrhp_ref: '78001048'
name: Montpelier Odd Fellows Hall
state: idaho
county: bear-lake
city: Montpelier
address: 843 Washington St.
gers_id: 6a20c395-b813-46f0-880a-90d3d140b72b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.30824334
lat: 42.31731304
eave_height_m: 8.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001048.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001048.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001048
sculpt: sculpt.py
anchor:
  lon: -111.30824334
  lat: 42.31731304
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000a7ef90bdb9d35bc0e8fdda55a32845406bffb91ebbd35bc00040a951a32845401d064e11bbd35bc0410c1934992845408f96b9afb9d35bc029ca4a389928454065170caeb9d35bc010689f7d9b284540a7ef90bdb9d35bc0e8fdda55a3284540
  bbox:
  - -111.3082959
  - 42.3171754
  - -111.308208
  - 42.3174846
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001048 — Montpelier Odd Fellows Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story cut-stone Renaissance Revival Odd Fellows Hall 1898-99, second-story round-arched windows colored-glass fanlights, cornice broken by pediment containing eye-and-chain symbols, pilasters demarcate bays, right-of-center round-arched doorway to second floor. Photo front from west: two tall arched upper windows, stone pilasters, pediment, storefront below, arched side door.

## Match decision

Point-in outline 238m2/7.0x34.3m merges the Washington Street frontage strip; hall modelled as documented two-bay block at the NRHP point latitude extending east, remainder demoted to low plinth, so merged. Chosen 6a20c395-b813-46f0-880a-90d3d140b72b v1 score 90.0, dist 0.0 m,
area 238.3 m2. Anchor = footprint ring vertex-mean (-111.3082433, 42.3173130),
never the NRHP point (-111.30825785899998, 42.31728683700004).
footprintProblem: merged

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 8.8 m / total 9.6 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.58, 0.52, 0.44, 1], roof [0.4, 0.36, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 78001048

Scores: 3/2/2/3/1 = 2.20
Verdict: HELD
Largest discrepancy: Huge cream plinth wings from the merged 7x34 m strip dominate the plan while the two tall arched upper windows shrink to narrow rectangles.
footprintProblem: too-big

Nomination/photo: two-story cut-stone hall, two large round-arched upper windows with fanlights, pilaster bays, pediment breaking the cornice, storefront and arched side door below. Model: stone block with a token pediment and narrow upper windows, storefront largely absent, and the merged frontage outline is retained as slab wings far larger than the hall.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): hall inset within outline depth at frontage; merged strip remainder demoted to low muted plinth; two tall round-arched upper windows, storefront+transom, arched side door, pilasters, parapet cornice and pediment with eye disc at documented scale. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Demoted merged-strip plinth still dominates plan/iso and side walls are blank white rather than cut stone.
footprintProblem: none

Re-judge: tall arched upper windows, storefront, arched side door, pilasters, cornice and pediment are visible on the facade; hall inset at frontage with remainder demoted lifts too-big to none/FP3, but plinth dominance and blank sides keep it held.

Fix round (stage-6, awaiting final re-judge; scores/verdict above unchanged): merged-strip plinth quieted further (0.35 to 0.12 m, ground tone, tightened toward the hall); side/end walls given cut-stone reading (ashlar coursing, corner quoins, water table, end pilasters, rear lower sash) and pediment apex lowered toward documented height. Saved as rounds/stage-6.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

## Final re-judge (stage-6)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Low plinth slab still dominates plan/iso and the arched doorway is on the north rather than the documented right-of-centre/south side.
footprintProblem: none

Stage-6 verified: plinth is lower/tighter (bbox length 34.18 to 30.76 m, claimed 0.12 m ground tone), side/end walls now read as ashlar with coursing, quoins, water table and pilasters, and pediment apex is 9.95 m. Candidate byte-identical to stage-6; texture is brown ashlar under a white/absent factor, verified in glTF, not the white walls of untextured renders.

Facade has two tall round-arched upper windows, storefront, cornice and pediment with eye dot, but fanlight divisions/symbols are token, cream pilasters are oversized, side walls carry invented two-bay window grids on likely party walls, and apex exceeds the 9.6 m documented total. Hall is correctly inset in the merged Washington Street outline with demoted remainder (plinth well under 8x hall area), so footprintProblem is none, but the brown slab still dominates plan/iso. No massing regression; height/plinth improved.
