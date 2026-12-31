---
nrhp_ref: '77000929'
name: Hayt--Wientge House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 620 Paseo de la Cuma
gers_id: a9884863-c317-4b5f-822b-97a76e68e486
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.93996893
lat: 35.69435321
eave_height_m: 4.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000929.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000929.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000929
sculpt: sculpt.py
anchor:
  lon: -105.93996893
  lat: 35.69435321
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000d3abb7bc287c5ac03c93ecc7dcd84140392fa935287c5ac0f49e6fb0dcd84140d4ae53f6277c5ac0c4a40925ddd84140397760a5277c5ac09961a3acdfd841400a0d69f9267c5ac06db6a805e5d841408cfff114287c5ac08b879c63e5d84140e014562a287c5ac05b1da5b7e4d841408cfc55db287c5ac00e805df2e4d84140f76a91fe287c5ac0df8b2fdae3d84140b61fdf94287c5ac0741df4b6e3d8414092466007297c5ac028a6c123e0d84140cd470845297c5ac0e25b5837ded84140218e1ab8287c5ac053735e08ded84140dfe3a7cc287c5ac05fc5f363ddd84140d3abb7bc287c5ac03c93ecc7dcd84140
  bbox:
  - -105.9400189
  - 35.6942349
  - -105.9398788
  - 35.6945004
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000929 — Hayt--Wientge House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1882 Hayt-Wientge House, two-story hand-molded brick Victorian, one of two Santa Fe houses retaining mansard roof; arched double-hung first-floor windows and arched front doors, second-floor windows in gabled dormers, originally near-square main block + one-story NW kitchen + small SW porch, 1899 one-story flat-roof brick NE addition, 1920s west porch extension and adobe workshop incorporated, bay window plastered 1950s, reddish-brown asphalt mansard shingles. Photos: mansard with dormers, arched bay, columned porch, stone terrace.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `a9884863-c317-4b5f-822b-97a76e68e486` v2, score 46.2, dist 12.3 m,
area 222.1 m², sources OpenStreetMap, Overture name 'Hayt-Wientge Mansion'.
named 'Hayt-Wientge Mansion' score 46.2 dist 12.3m 222m2; long outline (29.2x10.1m) includes additions/workshop, main mansard block modelled at south end with flat additions north.
Anchor = footprint ring vertex-mean (-105.93996893, 35.69435321), never the NRHP point
(-105.93981374299995, 35.69424460700003).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at 78.4°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 4.2 m / total 8.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

Simple hip replaced by two-slope mansard (steep lower 4.2-6.7, shallow upper to 8.2) with dormers on the lower slope; hand-molded brick wall colour; arched three-face bay; columned porch with brackets; arched first-floor windows.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

Brick walls via baseColorFactor with brick texture, mansard planes panelized, additions lowered/shortened with regular openings, arched openings and dormers at scale. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 77000929 Hayt--Wientge House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`77000929-render.png`, 4 azimuths; combined sheet `77000929-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2.5/2/2.5/2.5/2.5 = 2.40
Verdict: HELD
Largest discrepancy: mansard roof is modelled as a simple steep hip/pyramid, losing the broken mansard profile and arched bay
footprintProblem: merged-additions

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Dormers and porch hint at identity, but hand-molded brick is plain tan, arched doors/windows are distorted, and long additions dominate the near-square main block.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: merged-additions) -->
footprintProblem: merged

## Re-judge (stage 5)
Two-slope mansard with dormers, arched bay and columned porch now read (az0/270), fixing roof profile; but walls render plain tan (brick texture only on minor wall material, main walls trim), arched openings distorted, long additions blank.
Re-judge scores: 3/2.5/3/2/2.5 = 2.60
Verdict: HELD
Largest discrepancy: hand-molded brick walls render plain tan and additions dominate main block
footprintProblem: merged

## Re-judge (stage 6)
Brick walls now render red-brown; mansard dormers, arched bay and columned porch read in all azimuths; long low merged additions still exceed main block in length and arched openings are X-distorted. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/2.5/3.5/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: merged additions/workshop still dominate the mansard main block
footprintProblem: merged
