---
nrhp_ref: 74002055
name: Ladd-Gilman House
state: new-hampshire
county: rockingham
city: Exeter
address: Governors Lane and Water St.
gers_id: e51061b0-5fce-47b5-b9d6-8cde7d89bbad
overture_version: 2
status: finished
lon: -70.949018564
lat: 42.981716773
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74002055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74002055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74002055
sculpt: sculpt.py
anchor:
  lon: -70.949018564
  lat: 42.981716773
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000008aab6f05b9bc51c07352f3b0ab7d454065fd6662babc51c0a75f7d97ad7d4540829dac62bbbc51c09023e70eac7d4540cf90e0fcbcbc51c086ddc199a97d4540e0b31ab7bdbc51c0c1dbcd9daa7d454021414c1dbfbc51c0866d3079a87d45404b61399dbfbc51c05cd4dd2ba97d4540b59ec662c0bc51c07aab09fda77d45402d5f97e1bfbc51c07bc5ae48a77d4540d39dcce4c0bc51c07ccbe6bba57d4540a4a99eccbfbc51c08e0efe34a47d4540ceb51e74bfbc51c0be4ae3bca47d4540ce458d53bebc51c022aef776a67d4540e75f819ebcbc51c0a99f3715a97d4540be9e54a0bbbc51c0bc1061b2a77d4540067f64dfbabc51c0f73c7fdaa87d45404124e8d4babc51c003756feaa87d454029b407b5babc51c0bbdc161ba97d45400c282f8dbabc51c02c7e5358a97d454030eaa408babc51c0df985423aa7d45401e7fb3deb9bc51c0a338ec63aa7d4540184cb2c4b9bc51c08b24308caa7d45408aab6f05b9bc51c07352f3b0ab7d4540
  bbox:
  - -70.9492733
  - 42.9815737
  - -70.9487928
  - 42.9818601
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 74002055 — Ladd-Gilman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1721 dormered 5-bay brick house enlarged 1752 with two additional bays and enclosed portico (7-bay front), brick clapboarded to match addition, longer 9/6 and 9/9 windows right side, 18x36ft rear piazza, caretaker ell SE. Photos: grey/tan clapboard, steep gable roof, 3+ dormers, two large chimneys, two front doors, 2-story front / 3-story rear slope.

## Match decision

confident: top e51061b0 named 'Ladd-Gilman House' score90.7 dist4.3 area360.3, margin over next 25.0; long footprint with ell matches enlarged plan.
Chosen GERS `e51061b0-5fce-47b5-b9d6-8cde7d89bbad` v2, score 90.7, dist 4.3 m, area 360.3 m².
Identity: confident.
Anchor = footprint ring vertex-mean (-70.949018564, 42.981716773), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs/tower per nomination (u at 30°).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Materials/refinement: bands/cornices, chimneys, dormers, portico/steps,
   balustrade/lantern as documented; lettering not modelled.
5. Fix round: main block shortened 32→22 m so the 7 bays space ~3.1 m, remaining length reassigned to the caretaker ell and rear piazza (11 m long, depth footprint-bound); second door moved onto its own bay, longer windows on the 1752 right side, rear dormers added, piazza opened with posts/rail/door/windows. Awaiting re-judge; held.

Heights eave 6.6 m / total 9.4 m from nomination form/storeys and
photo proportion; no Overture height used.
Unseen elevations follow the documented rhythm; inference flagged above.

## Judge reviews

# Judge review — 74002055 Ladd-Gilman House
Judge agent: 19617e68-2d07-4263-b3ad-713e4eb43603
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Main block stretched to 32 m so 7 bays space ~4.5 m apart; shorten main block to photo bay spacing and reassign remaining footprint length to ell/piazza
footprintProblem: too-big
Ingredients are right: dormered steep gable, two large chimneys, two front doors, rear piazza shed and SE caretaker ell, grey/tan clapboard.
But the 7-bay front is far too long/sparse versus the photo, and the second door crowds the right-hand bays; longer right-side windows are not differentiated.
Rear 18x36 ft piazza is present yet reads as a low blank shed; dormers sit only on the front slope.
Named match is confident; the defect is block allocation within a long footprint, i.e. too-big main massing.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Caretaker ell remains a large blank block and piazza depth is footprint-bound rather than the documented 18 ft
footprintProblem: too-big
Main block 32→22 m restores ~3.1 m spacing for the 7 bays, second door sits on its own bay, longer 1752-side windows and rear dormers are added, and the piazza is opened with posts/rail/door/windows.
No regression vs stage 3; silhouette and bay rhythm both improve, 3.20→3.60.
Footprint is still long/too-big for the main house, hence footprint fit 3, but allocation is now evidenced.
