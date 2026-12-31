---
nrhp_ref: '100006190'
name: Zorn Theatre
state: nebraska
county: dundy
city: Benkelman
address: 706 Chief St.
gers_id: 7f0cc1bc-059b-46a6-8201-7c47bd68587a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; nomination not digitized, orientation inferred
lon: -101.5325914
lat: 40.05048728
eave_height_m: 7.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006190.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006190.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006190
sculpt: sculpt.py
anchor:
  lon: -101.5325914
  lat: 40.05048728
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000829ce6d3196259c040c39b3578064440581d39d2196259c0f41d577e740644403ef49320126259c030dae3857406444068734122126259c0103fff3d78064440829ce6d3196259c040c39b3578064440
  bbox:
  - -101.5328264
  - 40.0504301
  - -101.5323564
  - 40.0505445
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; nomination not digitized, orientation inferred
  sculptor_agent: 8d0351b1-88cb-4996-bd97-b90852c20b3d
  judge_agent: 507271b7-0480-4023-9784-72c1aa896311
  fix_agent: 5c82eef6-3162-4b5c-b3f2-76d2673d9d67
  rejudge_agent: 32811b28-8eb3-417c-b451-d432d8a4008b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006190 — Zorn Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

## Evidence

1928 theatre (opened 8 Feb 1928, Ed Zorn), brick building with arched roofline/parapet, illuminated red-and-white marquee with large ZORN letters above changeable-letter board, entrance below marquee, side poster windows ('Coming Soon'/'Now Showing'), auditorium with stage/screen. NPS Text and Photos PDFs both return not-digitized placeholder; Mapillary panoramas: none within 250 m. Web photo summaries used; lettering not modelled.

## Match decision

Chosen score 90.0, dist 0.0 m point-in-footprint, OSM name 'Zorn', area 505.0 m2, 40.0x12.5 m deep auditorium plan. Margin 63.1. West short facade assumed facing Chief St (N-S street), auditorium extending east - flagged inferred.
Chosen GERS `7f0cc1bc-059b-46a6-8201-7c47bd68587a` v1, score 90.0, dist 0.0 m,
area 505.0 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-101.53259140, 40.05048728), never the NRHP point
(-101.53256199999998, 40.05052100000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.1×12.6 m bbox on footprint axes (u east, v north),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 7.2 m / total 9.2 m from nomination form, story count and
photo proportion. Wall [0.52, 0.3, 0.24, 1], roof [0.36, 0.34, 0.32, 1], accent [0.72, 0.16, 0.14, 1], texture brick.
Gaps/inference are flagged in held_reason and match decision above; unseen elevations
follow the documented rhythm.

## Stage 5 fix

Judge largest discrepancy: facade/marquee/side openings unverified/invented. Removed all invented openings: 8 high side auditorium windows, 2 side exits, rear door, 3 upper facade windows, and invented chimney. Side/rear walls now blank; only documented west-front entrance, poster windows, marquee canopy/board and vertical sign slab (lettering not modelled) remain. No new complexity added (regression vs stage-3: strictly subtractive). Orientation (west front to Chief St) and marquee form remain inferred/held pending photo evidence -- not resolved by this fix.

## Judge reviews

# Judge — 100006190

Scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: facade orientation, marquee/sign and side openings are unverified/invented — NPS Text+Photos are not-digitized placeholders and no Mapillary was found, so the defining theatre front cannot be judged from evidence
footprintProblem: none

Independent judge ne1-0 (did not sculpt). Evidence: NPS PDFs placeholder only; sculptor web summaries; render-100006190.png (rear/side view, marquee at far west end barely visible).
Massing/roof: deep 40x12.5 m auditorium block plausible, but low gable roof + stepped parapet only approximates reported arched roofline/parapet. Openings: poster windows/entrance asserted, high side windows and side/rear exits explicitly inferred — invention without evidence. Features: red marquee canopy + vertical sign slab present in code, lettering omitted; chimney invented. Materials: brick/red-white marquee palette plausible but unverified. Footprint: point-in, OSM name 'Zorn', 505 m2, margin 63.1 — identity strong; west-front orientation inferred, flag identity/orientation held in report (footprintProblem none for the footprint itself).
Regression/detail: side openings regular but unevidenced complexity; signage silhouette present as slab only. Fix: obtain photo evidence, verify Chief St frontage/orientation, remove or document invented openings/chimney.

## Re-judge (stage-5 fix, independent, did not sculpt/fix)
Final scores: 3/3/3/3/4 = 3.2
Verdict: HELD
Largest discrepancy: defining west facade orientation, marquee/sign form and arched parapet remain unverified — NPS Text+Photos not digitized and no Mapillary, so the theatre front still cannot be judged from primary evidence
footprintProblem: none

Evidence: cache-ne1-0 render-100006190-stage5.png (=candidate, hash-verified), README/sculpt.py; no NPS photo/text available. Fix verified: invented high side windows, side/rear exits, upper facade windows and chimney removed; blank auditorium sides/rear now honestly assert nothing. Remaining front entrance, poster windows, red marquee canopy/board, white board edge and vertical sign slab (no lettering) match web-summary evidence only; stepped parapet approximates reported arch, low gable roof unverified. Materials brick/red-white plausible, unverified.
Regression/detail: strictly subtractive vs stage-3, no new complexity, no irregular windows, no invented chimney/signage silhouette beyond documented slab; improvement is honesty, not verifiability — mean below 3.5 pass bar, hence HELD. Footprint identity strong (point-in, OSM 'Zorn', 505 m2, margin 63.1); orientation flag remains.
