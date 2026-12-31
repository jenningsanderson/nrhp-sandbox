---
nrhp_ref: '82000180'
name: Boise High School Campus
state: idaho
county: ada
city: Boise
address: Washington St. between 9th and 11th Sts.
gers_id: c9423f09-cbd5-4aa4-b805-d3e21db082de
overture_version: 3
status: held
held_reason: awaiting independent judge
lon: -116.20235733636365
lat: 43.621353733333336
eave_height_m: 11.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000180
sculpt: sculpt.py
anchor:
  lon: -116.20235733636365
  lat: 43.621353733333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000022000000a91cee7ef00c5dc0291ab50c82cf454054feb5bcf20c5dc001adaf647dcf4540089bf001f00c5dc00f4d34a37acf454027309dd6ed0c5dc0e38dcc237fcf454010087426ed0c5dc0a2e6f5717ecf4540faebba5ce90c5dc0b538be5186cf4540e7ab3f1dea0c5dc00218851387cf4540d6fb32bde90c5dc061342bdb87cf4540d4939e8eec0c5dc0720976b28acf4540b5caa722f00c5dc087c0914083cf454037610cf6f00c5dc033d6a31584cf45402cb98ac5ef0c5dc026dafa8e86cf454026c808a8f00c5dc04a68267387cf4540ab7015d5ec0c5dc0e66fe7678fcf4540bb42c472f00c5dc0679eb70c93cf45409bd5f14ef40c5dc0d7a0d4038bcf4540ca2544aff50c5dc0c42fab668ccf4540e1d7a3cbf60c5dc04ed76e168acf4540cf801f7af70c5dc066ff97c68acf45400675dbcff30c5dc020f2f16492cf4540f32b8ce3f60c5dc0b4a5587f95cf4540bdfe243ef70c5dc0e4439ac294cf4540f25602cef70c5dc00d7b905495cf45402c91555bfb0c5dc058e949f48dcf45400ea6bcb1fb0c5dc082829c418dcf454074e492f4fa0c5dc0f4e159828ccf4540fc1d8a02fd0c5dc0fc82273e88cf4540a4c7ef6dfa0c5dc033d06ba285cf4540fe18294af80c5dc09098ea138acf4540949cb8c1f50c5dc07f1fc48487cf45407bf25597f80c5dc0530f2ca281cf45408808a469f50c5dc02569ed6c7ecf4540254c07a1f20c5dc022c7d63384cf4540a91cee7ef00c5dc0291ab50c82cf4540
  bbox:
  - -116.2029425
  - 43.6209301
  - -116.2017433
  - 43.6217498
publishable: true
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: null
  footprint_fit: null
  held_reason: awaiting independent judge
  review_status: not yet judged
---

# 82000180 — Boise High School Campus

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"complex of buildings on Washington between Ninth and Eleventh; buff-brick high school neo-classical revival, tripartite right-angled W shape, denticulated cornices and flat roofs, central section three stories on tall basement, two-story wings, monumental two-story portico with denticulated pediment on fluted Ionic columns and tall parapeted steps; Industrial Arts building and 1936 gymnasium are separate campus buildings B and C (photos: A from west, B from southwest, C from east)"

## Match decision

Chosen c9423f09 is the W-plan main high school (87x72 m envelope, dist 26 m); point-in a7761a2a rejected as a merged rectangular outline (102 m long edge) that does not show the documented W plan and conflates the other campus buildings. Buildings B and C are not in the chosen footprint, hence one-of-several; only Building A is modelled.
Chosen GERS c9423f09-cbd5-4aa4-b805-d3e21db082de v3 score 14.0 dist 26.0 m
area 3803.0 m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean (-116.20235733636365, 43.621353733333336), never the NRHP point
(-116.20192044199996, 43.62076371000006).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination; documented size
   inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat
   sash, dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled.

Heights eave 11.0 m / total 15.0 m from documented dimensions
where given and photo proportion. Wall [0.76, 0.66, 0.5, 1], roof [0.42, 0.38, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture brick; wall baseColorFactor
left white/absent so the texture carries the colour.
Gaps: Buildings B (Industrial Arts) and C (gymnasium) not modelled - separate footprints merged in rejected outline; rear scenehouse height from photo proportion.
Mapillary not used — NPS text/photos were sufficient.
