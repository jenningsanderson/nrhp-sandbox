---
nrhp_ref: '99001415'
name: O'Farrell, John A., Cabin
state: idaho
county: ada
city: Boise
address: W. Fort St.
gers_id: 39ecb064-eb34-4a3e-bc39-750591cad29e
overture_version: 1
status: held
held_reason: held pending review
lon: -116.19437765
lat: 43.6188043
eave_height_m: 3.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001415.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001415.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001415
sculpt: sculpt.py
anchor:
  lon: -116.19437765
  lat: 43.6188043
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007fe5f7ec6f0c5dc05018946934cf45407365506d700c5dc0c7b8872936cf454079c3c771710c5dc07907d38b35cf45405bc4c1ef700c5dc00367dfcb33cf45407fe5f7ec6f0c5dc05018946934cf4540
  bbox:
  - -116.1944241
  - 43.6187682
  - -116.1943314
  - 43.6188404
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

# 99001415 — O'Farrell, John A., Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical, hash-verified).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Single-pen horizontal cottonwood-log cabin, side-gabled hand-split shake roof, south front with board-and-batten door at west end and six-over-six window east of it, east gable end blank with brick chimney, west gable four-over-four window, board-and-batten gable infill, small enclosed rear doorway, concrete pad; 1958 protective log/timber roof on posts over the whole cabin and chain-link fence. Photos: front, gable ends, rear, interior fireplace.
Quoted: "single-pen log building originally built in June of 1863. In 1911 it was moved to its present location" / "south (front) elevation features the main entry ... at the western end" / "east gabled end wall has no openings ... brick chimney at the east end" / "In 1958 a 'temporary' protective roof ... was constructed over the entire cabin".

## Match decision

Named John A. O'Farrell Cabin outline at the present (1911 relocation) Fort St site; outline read as protective-roof extent with the cabin inset inside it. Large unnamed outline NE rejected as neighbouring building.
Chosen GERS 39ecb064-eb34-4a3e-bc39-750591cad29e v1 score 28.3 dist 28.7 m, area 35 m2.
Anchor = footprint ring vertex-mean (-116.19437765, 43.6188043), never the NRHP point [-116.194258333, 43.61908925600005].
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -68 deg from east);
   documented size inset with demoted 0.35 m plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], pale frames, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/steps, dormers as documented;
   lettering not modelled. Two-tone split kept where documented materials change.

Heights eave 3.4 m / total 5.0 m. Protective-roof eave 3.4 m / total 5.0 m from photo proportion; cabin ridge 3.95 m beneath it.
Wall [0.42, 0.33, 0.24, 1], roof [0.55, 0.56, 0.55, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard;
wall baseColorFactor left white/absent so the texture carries the colour.
Gaps: Moved in 1911 to the present Fort St site, which is the NRHP location modelled here (not a later move). Outline read as the protective-roof extent with the cabin inset; chain-link fence not modelled. Extant as named John A. O'Farrell Cabin footprint. Mapillary not used.

## Judge reviews

# Judge — 99001415 O'Farrell, John A., Cabin (stage-3)
Scores: M4/O3.5/F3.5/Mat3.5/FP4 = 3.70
Verdict: PASS
Largest discrepancy: East brick chimney renders as a brown log-textured column (wrong material/colour), the board-and-batten door reads as grey louvred slats, and a trim plaque sits on the protective-roof gable instead of above the cabin door.
footprintProblem: none
Evidence
- Candidate byte-identical to rounds/stage-3.gltf (sha256 b0c626cd5f3f, 2,168 tris); z-buffered texture-aware front/back/left/right/plan/iso renders viewed.
- NPS Section 7 + Photos: single-pen horizontal cottonwood-log cabin, side-gabled hand-split shake roof, south front board-and-batten door at west end with six-over-six window east of it, east gable blank with brick chimney, west gable four-over-four window, board-and-batten gable infill, small enclosed rear doorway, concrete pad, 1958 protective log/timber roof on posts over the whole cabin. Render has log walls with corner log-ends, cabin inset under a large grey protective gable roof on posts, blank east end with chimney, west window and pad — defining protective-roof-over-cabin read is correct; chain-link fence (surroundings) not modelled.
- Match: named John A. O'Farrell Cabin outline at the 1911 relocation Fort St site, read as protective-roof extent with cabin inset; footprint fits, no plinth overshoot, no cap.
- Rendered colour: dark brown logs and galvanised-grey protective roof plausible; cabin shake roof grey band under protective eave, windows plain dark sash without muntin detail. Protective eave 3.4/total 5.0 m, cabin ridge beneath, plausible.
