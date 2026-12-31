---
nrhp_ref: '04001337'
name: Cherokee Friends Church
state: oklahoma
county: alfalfa
city: Cherokee
address: 120 S. Pennsylvania
gers_id: 1d88e79c-cf55-4b88-bd1c-251072923d3e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix awaiting re-judge; identity_held fragment footprint,
  full church modelled
lon: -98.35425677
lat: 36.7570081
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001337
sculpt: sculpt.py
anchor:
  lon: -98.35425677
  lat: 36.7570081
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008bf3812eab9658c0cc0061f1e560424073b1b332ab9658c0378309ede660424048e4164ead9658c0ef8e8cd5e6604240246a5842ad9658c0502d6c17e46042406c921ff1ab9658c032e6ae25e4604240a84eacf8ab9658c067c526e8e56042408bf3812eab9658c0cc0061f1e5604240
  bbox:
  - -98.3543277
  - 36.7569608
  - -98.3541981
  - 36.7570473
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; stage-5 fix awaiting re-judge; identity_held fragment footprint,
    full church modelled
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001337 — Cherokee Friends Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judge candidate), `stage-5.gltf` (= candidate).
Status held: stage-5 fix awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1919/20 two-story red-brick Craftsman church, irregular L footprint square center with two gabled wings at 90 degrees, square pyramidal-roof entry tower inset in crotch with canted arched entry, pyramidal center/rear roofs, exposed rafter tails/knee braces, 50+ stained-glass windows regular ranks, corbelled crosses, brick buttresses limestone caps, upper tower/core lighter siding. Photos 1-4 viewed.

## Match decision

Chosen GERS `1d88e79c-cf55-4b88-bd1c-251072923d3e` v4, score 32.3, dist 7.7 m,
area 80.7 m², sources Microsoft ML Buildings. identity_held assumptive nearest 7.7m score32.3; footprint is 81m2 fragment of church (ML split/truncated), full L modelled anchored on fragment extending SE toward NRHP point; other candidates are neighbouring houses.
Anchor = footprint ring vertex-mean (-98.35425677, 36.75700810), never the NRHP point
(-98.35415782499996, 36.75695579000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0°), roof/tower massing per nomination (see sculpt.py stage-1 comments).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage-2).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled (stage-3).

Heights eave 7.4 m / total 10.2 m from nomination form and
photo proportion. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient (or text-only where noted).

## Stage 5 fix

Judge (stage-4 gate on stage-3): Scores: 3/3/3/3/2 = 2.80; Verdict: HELD.
Largest discrepancy: 81m2 fragment footprint with full L modelled by inference; inset entry tower/canted arched entry and 50+ stained-glass ranks do not read clearly.
Fix: Canted-entry vestibule with pyramidal cap and large arched entry, tower arched windows stacked, stained-glass ranks enlarged to five/four per wing per floor in dark glass, buttresses heightened with limestone caps, corbelled crosses at gable ends. 81m2 fragment footprint / inferred full L unchanged.
Regression check vs stage-3: only documented features enlarged/added above;
window regularity and silhouette details (turret/cupola/signage/chimneys/dormers
as applicable) checked, no complexity without evidence. Identity/footprint
flags in held_reason/match decision unchanged unless noted in the fix.

## Judge reviews

# Judge — 04001337 Cherokee Friends Church
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-4 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: 81m2 fragment footprint with full L modelled by inference; inset entry tower/canted arched entry and 50+ stained-glass ranks do not read clearly.
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two gabled wings, pyramidal roofs, buttresses and arched windows present; roof junctions messy. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: tower pyramidal cap present; crosses/buttress caps thin, windows regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3/2 = 3.10
Verdict: HELD
Largest discrepancy: fragment too-small footprint/inferred full L unchanged; entry tower/stained-glass ranks now read.
footprintProblem: too-small
