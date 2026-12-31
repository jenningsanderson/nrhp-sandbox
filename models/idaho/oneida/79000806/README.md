---
nrhp_ref: '79000806'
name: Jones, Jedd, House
state: idaho
county: oneida
city: Malad City
address: 242 N. Main St.
gers_id: 23fb3c75-962a-4e02-9cd7-90f3caa70ed6
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity/footprint cap per judge; see README/JUDGE
lon: -112.24459365
lat: 42.19068295
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000806.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000806.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000806
sculpt: sculpt.py
anchor:
  lon: -112.24459365
  lat: 42.19068295
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f1965066a80f5cc02f5ba1fe69184540dfb595a8a80f5cc072569f0667184540a530ef71a60f5cc072cc689a66184540b711aa2fa60f5cc02fd16a9269184540f1965066a80f5cc02f5ba1fe69184540
  bbox:
  - -112.2446691
  - 42.1906312
  - -112.2445182
  - 42.1907347
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; identity/footprint cap per judge; see README/JUDGE
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000806 — Jones, Jedd, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; footprint size discrepancy flagged; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Jedd Jones house, 242 N. Main, substantial two-story brick (now painted white) on cast stone foundation, Queen Anne late/restrained: asymmetrical elements, corner tower with tent roof, flared double eaves, bracketing and flame finial, projecting corner pavilion and tent-roofed polygonal corner bay, curved corner porch with Roman Doric columns, dentiled entablature, bracketed pediment over entrance, pedimented low gables with decorative shingle siding and scroll-and-stick work, square classical box with hipped roof as basic form, leaded glass first story, projecting header bricks delineating tower bay angles, raised walled terrace north. Photo 1 (view from west) viewed: front gable left (south), tower right (north), porch center.

## Match decision

Chosen 23fb3c75 corrected score 37.0, dist 3.0 m, area 113.5 m2, 12.4x11.4 m; margin over 1d5d78cd north (score 23.3, dist 16.7 m, 190 m2). Size is small for 'very substantial' house and tower/porch may sit outside Overture outline - flagged; nearest/score rule followed, no evidence to reject nearest.
Chosen GERS `23fb3c75-962a-4e02-9cd7-90f3caa70ed6` v1, corrected score 37.0, dist 3.0 m,
area 113.5 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-112.24459365, 42.19068295), never the NRHP point
(-112.24467283499996, 42.19075770400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u=east, v=north),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.0 m / total 10.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps: Polygonal bay/curved porch approximated; scrollwork/leaded glass not modelled; tower placed NW per photo-from-west.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Awaiting independent judge. No judge scores claimed.

## Stage-5 fix (2026-12-30)

Stage-5 fix: tower and porch brought inside the outline -- main box inset east, octagonal corner tower with flared double eaves, tent roof and flame finial at the NW corner inside the footprint, curved porch with Roman Doric columns, dentiled entablature and entrance pediment in the west strip; invented regular window grid on all faces replaced with documented west front plus sparse irregular openings elsewhere. Northern 190.3 m2 candidate 1d5d78cd checked: 16.7 m from the NRHP point (chosen 23fb3c75 is 3.0 m), 15.3x14.0 m L-shaped outline with ML height 3.83 m -- low for a 'very substantial' two-storey house -- and no address/parcel evidence in the nomination (242 N. Main; boundary only 'house and lots ... owned in 1978 by T. D. Jones') ties it to the Jones house, so it is not adopted; identity remains assumptive/flagged on size grounds and the model is fitted inside the chosen outline rather than enlarged beyond evidence.

`rounds/stage-5.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.

## Stage-6 fix (2026-12-30)

Stage-6 fix: N-S mirror inside the same outline per view-from-west photo: tower NW->SW (right/south end), pavilion south->north, northern terrace kept north; porch rebuilt grounded (deck, 4 Roman Doric columns, dentiled entablature, hipped roof, gabled entrance pediment, scroll brackets) instead of a floating tray; tent-roofed polygonal bay added; tower/front/side fenestration restored. Identity remains assumptive/flagged -- parcel/address verification still owed.

`rounds/stage-6.gltf` = corrected `candidate.gltf`; awaiting independent re-judge. Held status and judge scores unchanged; no JUDGE.md/index edits.
