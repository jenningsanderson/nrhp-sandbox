---
nrhp_ref: '82000242'
name: Simpson, W. A., House
state: idaho
county: ada
city: Boise
address: 1004 N. 10 St.
gers_id: bea8bb31-5068-43f4-8b75-9d5af7fdd0a0
overture_version: 3
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.199638
lat: 43.62415
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000242
sculpt: sculpt.py
anchor:
  lon: -116.199638
  lat: 43.62415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c3d4963ac80c5dc0e6b0fb8ee1cf454036b05582c50c5dc0e6b0fb8ee1cf454036b05582c50c5dc07e1b62bce6cf4540c3d4963ac80c5dc07e1b62bce6cf4540c3d4963ac80c5dc0e6b0fb8ee1cf4540
  bbox:
  - -116.199721
  - 43.624071
  - -116.199555
  - 43.624229
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000242 — Simpson, W. A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical; no stage-4).
Status held: stage-5 fix built, awaiting independent re-judge. Stage-3 judge scores in JUDGE.md; no stage-5 score claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"two-story stone veneer and stucco surfaced bungaloid" "rectangular main block ... low-pitched side-facing gables and a ridgebeam set laterally to Tenth Street" flat entrance porch with balcony, two-story hip ell and bay south, rear hip section, center-front dormer triple lights. Photo view from southwest.

## Match decision

Chosen bea8bb31 v3 dist2.8 area234m2 13.4x17.5m; outline includes ell/rear sections, main block inset with plinth. 80f3a2c9 north neighbour rejected.
Anchor = footprint ring vertex-mean (-116.199638, 43.62415), never the NRHP point
(-116.19952038099996, 43.624168508000025).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0° from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone/brick walls
   meet shingle/stucco gables (roof material for shingle, never cream trim as wall).

Heights eave 6.6 m / total 9.6 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.6, 0.52, 0.42, 1], roof [0.45, 0.42, 0.38, 1],
accent [0.10, 0.14, 0.18, 1], texture ashlar; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Stucco upper shown by band split; rear glass addition omitted.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 2.40 HELD, cap too-big): stucco upper story and gables changed from dark roof material to wall material with half-timber bands; rear/east two-story hip section widened from a 1.3 m sliver to a 2.7 m fenestrated volume by rebalancing the main block; south ell fenestrated, balcony rail added. Candidate = stage-5; awaiting independent re-judge, no new score claimed.

## Judge reviews

# Judge — 82000242 Simpson, W. A., House (stage-3)
Scores: 2/3/3/2/2 = 2.40
Verdict: HELD
Largest discrepancy: Rear two-story hip section is a 1.3 m-wide sliver tower and stucco/half-timber upper story renders dark.
footprintProblem: too-big
Evidence: NPS/photo: two-story stone/stucco bungaloid, rectangular main block low side gables lateral ridge, flat entrance porch with balcony, two-story hip ell and bay south, large rear hip section, centre-front dormer triple lights. Render: stone lower, porch/balcony, dormer triplet and ell present, but rear section tokenised and upper material wrong. Footprint 234 m2 includes ell/rear; cap too-big. Candidate==stage-3.

## Re-judge (stage-5)
Final scores: 3/3/3/2/2 = 2.60
Verdict: HELD
Largest discrepancy: Stucco/half-timber upper story renders as stone with black bands and the south hip ell/bay reads as a cone-capped tower
footprintProblem: too-big
Candidate verified byte-identical to rounds/stage-5.gltf and rendered z-buffered with wall texture (mean [0.59,0.51,0.41]) in +Z/-Z/+X/-X elevations and two isos; NPS text/photos checked against README/JUDGE evidence. Rectangular main block with low side-facing gables, centre-front dormer with triple lights, flat entrance porch with balcony and two-story side ell match the nomination in outline. Balcony railing and bay are weak, openings are sparse on the sides, and the too-big outline caps footprint fit at 2.
