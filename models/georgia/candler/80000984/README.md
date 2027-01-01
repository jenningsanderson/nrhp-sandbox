---
nrhp_ref: '80000984'
name: Candler County Courthouse
state: georgia
county: candler
city: Metter
address: Courthouse Sq.
gers_id: 50a6b84a-b6a0-4754-bce0-f8035b018992
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -82.06245212
lat: 32.3967689
eave_height_m: 8.6
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000984.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000984.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000984
sculpt: sculpt.py
anchor:
  lon: -82.06245212
  lat: 32.3967689
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000491a9249fc8354c0aae27ca0cb32404076e50ef6018454c0d3197332cc32404005ce0825028454c03baf0c05c73240400ea32078fc8354c012781673c6324040491a9249fc8354c0aae27ca0cb324040
  bbox:
  - -82.0626309
  - 32.3966812
  - -82.0622734
  - 32.3968566
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000984 — Candler County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge gate, no geometry).
Status held: stage-3 judged 3/2/2/3/4 = 2.80 HELD (JUDGE.md, footprintProblem: none); stage-5 fix awaiting re-judge.

## Evidence

Text-only (Photos PDF not digitized): two-story rectangular cream-brick Neoclassical courthouse on town square, projecting Doric tetrastyle portico, oculus in pediment, four entrances open with bracketed broken pediments + center cartouche over each, small domed rectangular clock tower from center of hipped roof, cross plan/rotunda inside.

## Match decision

Chosen score 90 point-in-footprint, dist 0, area 570.6m2, margin 73. Rectangle 32.6x17.6m; portico projection not in footprint, modelled projecting from front.
Chosen GERS `50a6b84a-b6a0-4754-bce0-f8035b018992` v2, score 90.0, dist 0.0 m,
area 570.6 m², Overture height 6.831969261169434, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity confidence: confident point-in-footprint.
Anchor = footprint ring vertex-mean (-82.06245212, 32.39676890), never the NRHP point [-82.06245906399994, 32.396821302000035].

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -3.4°), roof/tower/portico massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices/parapets, chimneys, porch/portico/steps, dormers/discs as documented; lettering not modelled.
5. Fix (judge largest, text-only): plain tower box replaced by rectangular clock tower with round domed stage (cyl r2.25 + trim ring + cone dome to 15.6 m), clock discs on four sides, pediment oculus enlarged, bracketed broken-pediment strips with cartouche discs over all four entrances.

Heights eave/total per front matter from nomination form and photo proportion (see sculpt.py SPEC note). Gaps/inference: Photos PDF not digitized, text-only; dome approximated as cone, cartouche detail simplified.
Mapillary not used — NPS text/photos
were sufficient, or (courthouses) photos not digitized and labelled text-only.

## Judge reviews

# Judge review - 80000984 (Georgia j-ga12, independent judge, local only)

Scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: small domed rectangular clock tower is a plain box and portico pediment/oculus/cartouches are absent, windows sparse
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7 + photos in cache-ga12 (text-only where noted), candidate.gltf render, README match decision. Sculpt.py not edited by judge.

Text-only (Photos PDF not digitized), judged against Section 7 only. Two-story rectangular cream-brick mass, hipped roof, projecting Doric tetrastyle portico columns and central tower position are present, but bracketed broken pediments with cartouche over four entrances, oculus and domed tower form do not read. Cream-brick palette plausible. Point-in-footprint match (90.0, 570.6 m2); portico projection beyond footprint is documented.
Regression/detail check: Windows regular but sparse; tower is a box, not domed clock tower, no signage invented. Add clean pediment/oculus and tower dome.

## Re-judge — rj-ga12 (separate agent, stage-5 candidate = stage-5.gltf, hash-verified)

Final scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Domed clock tower now exists but is small/conical, bracketed broken pediments with cartouches over the four entrances do not read, and windows remain sparse/clipped under the dominant hip.
footprintProblem: none

Evidence: Re-read Section 7 in cache-ga12 (two-story rectangular cream-brick courthouse, projecting Doric tetrastyle portico with oculus in pediment, four entrances each with bracketed broken pediment/centre cartouche, small domed rectangular clock tower centred on hipped roof); Photos PDF not digitized, text-only. Fresh render /tmp/rj-ga12/80000984-cand.png viewed vs stage-3; candidate.gltf md5 matches rounds/stage-5.gltf.
Critique: Massing/roof 3 — rectangular mass, hipped roof, portico columns and central tower position correct; hip planes dominate. Openings/bays 2 — only sparse two-story windows read, several clipped, four entrances do not read as a set. Features 3 — rectangular tower with round domed stage, clock discs, enlarged oculus and entrance pediment/cartouche strips modelled; cartouche/bracket detail illegible, dome is a cone approximation. Materials/color 3 — cream-brick palette plausible, roof inferred text-only. Footprint fit 4 — point-in-footprint match (90.0, 570.6 m2); portico projection beyond footprint is documented.
Regression/detail check: Windows regular where visible, tower no longer a plain box, no signage invented. Next fix: populate regular bays/entrances on all sides and enlarge/legibilise tower dome, oculus and cartouche pediments.
