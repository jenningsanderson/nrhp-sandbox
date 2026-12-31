---
nrhp_ref: '75001175'
name: Luna, Tranquilino, House
state: new-mexico
county: valencia
city: Los Lunas
address: SW of Los Lunas at jct. of U.S. 85 and NM 6
gers_id: ee3e87f8-9bd7-482b-a15b-0bc12e622a6e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.736922
lat: 34.80745102
eave_height_m: 7.6
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001175
sculpt: sculpt.py
anchor:
  lon: -106.736922
  lat: 34.80745102
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000007a8ec87729af5ac00de4d9e55b6741404f7fac962aaf5ac09b560a815c6741404991c6b22aaf5ac0845cf3f45b674140c6504eb42baf5ac0069733805c67414066a4390d2caf5ac04f35c4c25a674140191efb592caf5ac060a0b5ec5a674140f5166aa82caf5ac049641f6459674140612c1dbd2baf5ac07f6374e5586741402b476d872baf5ac0b45c91f359674140742db53929af5ac05cbba3b558674140869b429d28af5ac038e5c061586741402d848bcb27af5ac0bbdd81f057674140a4445c4a27af5ac07ac0e1aa576741402e2b03bd26af5ac001e0336d5a674140e6bd20d827af5ac0d113e0055b6741400fb0fb3328af5ac01f3b5e375b67414045227e0f28af5ac0dd5f3dee5b674140271d401a29af5ac04858af7d5c674140807cae5b29af5ac060fcd9345b674140d3bf249529af5ac0e3ace3535b6741407a8ec87729af5ac00de4d9e55b674140
  bbox:
  - -106.7371007
  - 34.8073629
  - -106.7367394
  - 34.8075105
publishable: false
footprint_problem: offset
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001175 — Luna, Tranquilino, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

Early-1880s fourteen-room Victorian adobe-terrone house, rectangular main block + square rear kitchen, two-story portico on four pillars (frieze with paired Italianate brackets on all sides), north bay window, east bay window with 3 double-hung, remaining double-hung with trim, truncated metal hip roof, four brick chimneys main + one kitchen (lowered). Photos viewed (NE corner portico).
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `ee3e87f8-9bd7-482b-a15b-0bc12e622a6e` v3, score 13.2, dist 71.0 m,
area 307.3 m², name 'Luna Mansion', evidence ["name-sim 0.53 'Luna Mansion'"].
REASSIGNED to named 'Luna Mansion' footprint dist71m score13.2; nearest Blake's Lotaburger (29.2m) and smoke shop rejected by name/use. Address jct US85/NM6; NRHP point offset NE. Provisional on point offset, identity by name+form.
Anchor = footprint ring vertex-mean (-106.736922, 34.80745102), never the NRHP point
(-106.73603071399998, 34.807406230000026).
Footprint problem: merged additions in outline; provisional point offset.

## Model / stages / palette / heights

1. Massing: footprint-rooted 32.28×14.81 m plan on footprint axes
   (u at -7.5°, front at +v), hip roof, eave 7.6 m / total 9.8 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: two-story portico + pillars, frieze, east bay, four chimneys.

Heights: Eave 7.6/total 9.8m two-story + truncated hip from photos; Overture height 4.66m understates. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Thin posts on long block replaced by two-story portico (4 pillars, two decks, entablature, bracket frieze, upper railing); truncated hip roof panelized; prism bay windows front/east with two-story glazing; rear kitchen mass; five chimneys.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Both bay windows enlarged (deeper, 1.55m box double-hung on all three faces, cornices); front windows corrected to documented double-hung rectangles; portico pillars/brackets strengthened; rear kitchen demoted; white painted-wood trim factor explicit. Provisional 71m-offset identity unchanged/flagged.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
