---
nrhp_ref: '100011239'
name: Isaacs & Sons Cold Storage Building
state: delaware
county: sussex
city: Georgetown
address: 107 Depot Street
gers_id: d58e213f-1191-4125-82b8-66a0f6616fd6
overture_version: 2
status: finished
lon: -75.38672522
lat: 38.693399240000005
eave_height_m: 10.8
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011239.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011239.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011239
anchor:
  lon: -75.38672522
  lat: 38.693399240000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000003e0e9dfbfd852c052616c21c858434048043e9ac5d852c0fda94c8cc058434021f6f873c0d852c008a57911b7584340dcd1a4b9bad852c0f21b70a7be58434003e0e9dfbfd852c052616c21c8584340
  bbox:
  - -75.3870607
  - 38.6930868
  - -75.3863968
  - 38.6936075
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: e6d4e09b-d691-4fb9-a3cb-a22199eabd10
  judge_agent: 09cff834-b4b0-4ccc-840c-606ffefd7b62
  fix_agent: 47835870-f2d7-4c42-b8aa-25bc8aa8bc1c
  rejudge_agent: 7d11c454-e2d1-4c06-97d4-eb1950839a22
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011239 — Isaacs & Sons Cold Storage Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, held for judging.

## Evidence

NPS PDFs not digitized (placeholder PNG); DE SHPO nomination substitute Section 7 (quoted in sculpt.py docstring) + Photos 1-5 (south/west/east/north exteriors) viewed. No Mapillary needed.

Substitute nomination: https://history.delaware.gov/wp-content/uploads/sites/179/2024/09/Isaacs-Sons_NR-Nomination_SRB-Draft.pdf (DE SHPO; NPS PDFs not digitized)

Evidence: NPS Text/Photos PDFs not digitized (placeholder PNG returned 2026-12-30); substitute DE SHPO nomination PDF (history.delaware.gov, Isaacs-Sons_NR-Nomination_SRB-Draft.pdf) Section 7 + Photos 1-5 viewed. Roughly three-story, eight bay wide and nine bay deep vernacular commercial warehouse; south elevation fronts Depot Street, three stories except stair/elevator well rising to four, running-bond brick, eight primary bays divided by monumental pilasters to stepped coping at parapeted walls, three doors on raised primary floor, brick-infilled former windows, metal multi-light windows, lean-to extensions east and west (west brick/copper shed roof with western entry, east wood-panelled/metal roof), east nine-bay enclosed loading dock with roll-up/sliding doors, north-east 1948 three-story appendix, north-west two-story six-bay section, west north two-story five-bay and west south one-story four-bay lean-to with tripartite windows. Flat/parapet roofs inferred from parapet/coping text and photos (no pitched roof visible).
MATCH: chosen top candidate, point-in-footprint, NRHP polygon overlap 0.99 of footprint; footprint rectangle 39.7x42.2 m in uv frame (u along Depot St south facade at 40.2 deg, v NW). Simplified rectangle swallows lean-tos/dock, so stepped masses are placed inside it; anchor unverified.

## Match decision

Chosen GERS d58e213f-1191-4125-82b8-66a0f6616fd6 (version 2), score 119.7, dist 0.0 m,
area 1664.4 m2, Overture height 9.642866134643555, name None,
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 0.99 of footprint'], sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity confidence: confident — point-in-footprint, polygon overlap 0.99, score 119.7, size/bays fit 8x9-bay warehouse.
Rejected candidates: [('9c032d2b', 9.2, 30.8, 57.1, None), ('77533190', 0.0, 284.5, 349.3, 'County Bank'), ('31560a4a', 0.0, 275.1, 828.9, 'Court of Chancery'), ('f776a59f', 0.0, 281.3, 127.9, None)]
Anchor = footprint ring vertex-mean (-75.38672522, 38.693399240000005), never the NRHP point [-75.38684751645422, 38.69333438768363].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / description and photos.
3. Materials/refinement: palette/texture (brick), trim bands, pilasters/sign/steps as documented; lettering not modelled.

Form: Stepped brick warehouse inside 39.7x42.2 m footprint: 3-story parapeted south block with 8 pilaster bays, 4-story elevator tower, 3-story NE appendix, 2-story NW section, 1-story west lean-to, enclosed east loading dock with roll-up doors, raised entry floor with stairs, brick-infilled upper windows.
Heights: eave 10.8 m, total 13.8 m. Parapet 10.8 m (3 warehouse stories over raised first floor, Photo 1 proportion; Overture height 9.64 m), elevator/stair tower 13.8 m (4th story).
Footprint problems: Footprint is a simplified rectangle swallowing lean-tos/dock; internal step locations are inferred from Section 7 bay counts, not surveyed. Anchor unverified.
Uncertainties are labelled in the sculpt.py docstring; unseen elevations follow the documented bay rhythm.

Stage 5 fix: south fenestration corrected to infill record (all 3rd-story bays and 2nd-story west four bays brick-infilled in wall material with trim sills, east 1st/2nd bays blank, only SW casement open); NE/NW split moved west to u=6.0 (north 2-bay east + 6-bay west) with north/west openings per Sec.7 counts and north pilasters; east upper reduced to one 3rd-story window + infill and three tower windows, appendix blank; dock rebuilt as nine bays (3 south casements, 6 roll-ups) in pale wood paneling; scupper leaders, stepped coping, entry railings, sidelight/transom added; roof slabs thinned. 1948 brick colour difference not shown (palette limit). Render checked vs Photos 1-4.

## Judge reviews

# Judge review — 100011239 Isaacs & Sons Cold Storage Building (independent judge, did not sculpt)

Evidence viewed: DE SHPO substitute nomination Section 7 (NPS PDFs not digitized) + Photos 1-3 (south/east/west exteriors, entry detail); README + sculpt.py; fresh render of candidate.gltf with pipeline/render_gltf_png.py. Note: the renderer's tan walls are an artifact — it ignores the wall texture; the embedded brick texture averages (135,68,49), a plausible running-bond brick red, and materials were scored on that.

Final scores: 3.0/2.5/3.5/3.5/3.5 = 3.2
Verdict: HELD
Largest discrepancy: South/east fenestration contradicts the infill record — Section 7 says all south third-story bays and the first four southwest bays are brick-infilled and the east first/second stories originally had no windows, but the model opens eight second-story and four third-story south windows; also move the NE/NW north split westward (north elevation is 2-bay east + 6-bay west, not two equal halves).
footprintProblem: none

Identity: Confident — right building. Point-in-footprint, NRHP polygon overlap 0.99 of footprint, 8x9-bay warehouse scale matches the 39.7x42.2 m rectangle; rejected candidates are far/small. The simplified rectangle swallows lean-tos/dock, but the model fills it with stepped masses, so identity is not in doubt.

- Massing/roof 3.0: Stepped parapeted blocks (3-story south, 4-story elevator tower, 3-story NE, 2-story NW, west lean-to, east dock) capture the warehouse silhouette and tower position at the southeast. But the NE/NW split at mid-width contradicts the documented 2-bay-east/6-bay-west north elevation, internal step locations are inferred, and flat dark roof slabs read heavier than the low parapet/coping in Photos 1-2.
- Openings/bays 2.5: Bay rhythm and pilaster spacing are regular, three raised south doors with stairs are right, but the open-window pattern is wrong where it is most visible: south third story should be entirely infilled (model opens four, infills four in light trim), south second story should be infilled in the west bays and windowless in the east bays (model opens all eight), east upper windows ignore the documented single third-story window and three fourth-story/tower windows, and the dock gets six roll-up doors where Section 7 gives nine bays with three casement-window bays. North/west openings are sparse approximations of the documented 16-light windows and roll-up doors.
- Features 3.5: Monumental south pilasters to coping, concrete coping band, entry stairs, infill panels, and dock paneling rhythm are present and correctly placed in kind. Missing: stepped coping profile, scuppers/leaders, red entry railings (Photo 3), sidelight/transom door detail, north pilasters.
- Materials/color 3.5: Brick texture color is right; parged foundation/raised floor and dark roof are plausible. Infill panels in pale trim read as blank signs rather than distinct brick infill, the wood-panelled east dock is modelled as brick with dark strips, and the 1948 appendix brick difference is not shown.
- Footprint fit 3.5: Model extent matches the Overture rectangle and orientation along Depot Street; anchor is footprint vertex-mean, unverified. Fit is limited by the simplified rectangle swallowing the lean-tos/dock and by inferred internal divisions, not by identity.

## Re-Judge (stage 5, independent re-judge, did not sculpt or fix)
Re-Judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Brick-infill panels use the same wall material as the facade so the documented infill pattern barely reads in renders, entry railings are near-black rather than the red railings in Photo 3, and the central/east south doors sit offset across pilaster lines.
footprintProblem: none

Stage-5 fixed the initial largest discrepancy: yes — south fenestration now follows the Sec.7 infill record (all third-story bays and second-story west four bays brick-infilled, east first/second bays blank, only the southwest first-story casement open), east elevation has one third-story window plus infill, no second-story/appendix windows and three fourth-story/tower windows, the east dock is nine bays with three south casement bays and six roll-up/sliding doors, and the NE/NW split moved west so the north elevation is 2-bay east + 6-bay west. Massing/roof 3.5: stepped parapeted blocks (3-story south, 4-story elevator tower at southeast, 3-story NE appendix, 2-story NW, west lean-to, east dock) capture the warehouse silhouette vs Photos 1-2; internal step locations inferred and flat dark roof slabs read heavier than the low parapet/coping. Openings/bays 3.5: bay rhythm/pilaster spacing regular, three raised south doors with stairs, north/west openings now follow documented counts (16-light windows, roll-ups, plywood-covered openings); door/pilaster offset noted above. Features 3.5: monumental pilasters to coping caps, concrete coping band, scupper leaders, entry stairs/railings, sidelight/transom, dock paneling rhythm; stepped coping profile simplified and railings wrong colour. Materials/color 3.5: brick texture, parged foundation/raised floor, pale wood dock paneling and dark roofs plausible (renderer ignores wall texture; scored on embedded texture/sculpt.py); infill not visibly distinct and 1948 appendix brick difference not shown. Footprint fit 3.5: extent matches the Overture rectangle/orientation, identity confident (point-in, polygon overlap 0.99); simplified rectangle swallows lean-tos/dock and anchor unverified. No regression: added detail is Sec.7/photo-based, window regularity maintained, no invented silhouette detail. Note: no stage-5 note was appended to README (stage-5 changes are documented in sculpt.py comments only).
