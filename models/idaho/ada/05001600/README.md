---
nrhp_ref: '05001600'
name: Hill, Clara, House
state: idaho
county: ada
city: Meridian
address: 1123 N. Main St.
gers_id: 4e2c9ed1-7d5b-4507-92b0-fa5603028318
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.391951
lat: 43.6142995
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001600.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001600.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001600
sculpt: sculpt.py
anchor:
  lon: -116.391951
  lat: 43.6142995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000089efc4ac17195dc0a7b228eca2ce454089efc4ac17195dc055c03dcf9fce4540ae6186c613195dc055c03dcf9fce4540ae6186c613195dc0a7b228eca2ce454089efc4ac17195dc0a7b228eca2ce4540
  bbox:
  - -116.39207
  - 43.614252
  - -116.391832
  - 43.614347
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001600 — Hill, Clara, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

"one-and-one-half-story frame Craftsman bungalow gabled roof gabled dormer front, enclosed full porch, 1920, concrete foundation rectangular footprint twenty-seven by fifty-four feet, clapboard first level wood shingles second, side-gabled asphalt roof slope break front/back over porches, centered front dormer, exposed rafters/rake boards, full porch enclosed under principal roof, two brick chimneys, north bay ribbon three sash, decorative sash-over-one." Photo front/east with dormer/chimney.

## Match decision

Nearest candidate 2.3m named 'Dorian Studio' matching documented photography-studio use, but 19.2x10.5m area201.4m2 vs documented 16.46x8.23m/135.5m2; documented block inset, remainder plinth. Similar north candidate 6.1m rejected (unnamed, across lot line).
Anchor = footprint ring vertex-mean (-116.391951, 43.6142995), never the NRHP point
(-116.39198889899995, 43.61436803200007).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers as
   documented; lettering not modelled. Two-tone split kept where documented.

Heights eave 3.6 m / total 7.4 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.85, 0.8, 0.7, 1], roof [0.38, 0.36, 0.34, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour; trim fixed cream.
Gaps: Decorative sash plain; shingle upper storey/gables in roof material two-tone.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Footprint 19.2x10.5m/201m2 against documented 27x54ft/135.5m2, leaving a plinth frame around the inset house
footprintProblem: too-big
Model itself reads well (front dormer, enclosed full porch, slope breaks, two brick chimneys, clapboard/shingle two-tone), but the footprint is about half again too large, which caps the verdict at HELD.
Fix round (stage 5): plinth demoted to a low (0.15m) quiet ground-tone slab and a foundation band added at the documented 27x54ft house so the inset block reads first. Too-big footprint cap likely remains. Scores/verdict unchanged; awaiting separate re-judge.

Final scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Footprint 19.2x10.7m against documented 27x54ft, leaving a plinth frame around the inset house
footprintProblem: too-big
East/front elevation and iso show the centred gabled dormer, enclosed full porch under the principal roof with slope breaks, two brick chimneys, north ribbon windows and clapboard/shingle two-tone, matching text/photo; the demoted quiet plinth and foundation band let the documented-size house read first, no regression. The too-big footprint cap remains, so HELD.
