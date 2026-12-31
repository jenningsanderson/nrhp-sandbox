---
nrhp_ref: '82001627'
name: Brownstetter House
state: arizona
county: yuma
city: Yuma
address: 627 Orange Ave.
gers_id: fa4520ad-6664-4d2a-974b-a1f581715b9d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.6230634
lat: 32.71565222
eave_height_m: 3.2
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001627.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001627.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001627
sculpt: sculpt.py
anchor:
  lon: -114.6230634
  lat: 32.71565222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000029644227dfa75cc022a57e839b5b4040aac65c63e1a75cc022a57e839b5b4040aac65c63e1a75cc0ed69e278995b404029644227dfa75cc058aa0b78995b404029644227dfa75cc022a57e839b5b4040
  bbox:
  - -114.6231316
  - 32.715621
  - -114.6229952
  - 32.7156834
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001627 — Brownstetter House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied; awaiting re-judge. Judge scores in JUDGE.md are the stage-3 verdict; no new scores claimed.

## Evidence (inventory sheet read; Photos PDF viewed, 1 B/W photo, front facade from west)

1909 one-and-a-half-story frame cottage, about 35 ft wide x 45 ft deep, roof divided into three gable units each facing front, gables wood-shingled with sawtooth bottom layer, largest central gable with Palladian window, side gables rectangular ventilators, entry centred between window bay and enclosed porch, clapboard exterior. Colours are inferred from documented materials (photo is
black-and-white); unseen elevations follow the documented rhythm.

## Match decision

Chosen GERS `fa4520ad-6664-4d2a-974b-a1f581715b9d` v1, score 25.7, dist 14.3 m,
area 88.0 m², sources OpenStreetMap.
Nearest candidate 14.3 m, score 25.7, area 88.0 m2, east side of Orange Ave matching front-from-west photo; larger MS-ML candidates 20+ m east/west rejected as rear/neighbour lots despite area closer to documented 146 m2. Footprint 12.8x6.9 m is narrower than documented 10.7 m width: truncated/partial footprint, three front gables modelled across modelled width. Identity held. Margin vs next candidate score: 6.1.
Anchor = footprint ring vertex-mean (-114.62306340, 32.71565222), never the NRHP point
(-114.62328361699997, 32.715605477000054).

## Model / stages / palette / heights

1. Massing: modelled walls u -6.4..6.4 m (east), v -3.45..3.45 m (north) about the
   anchor, front west; three parallel front-facing gables (central larger), Palladian window, enclosed porch + window bay front.
2. Openings/features: doors/windows/vents on the modelled walls per evidence above.
3. Refinement: porch/columns, bands/cornices, dormers, chimneys, steps as documented;
   lettering/signage text not modelled.

5. Fix round (stage-5): widened from the truncated footprint toward the documented ~35 ft width so the three front gables read at full size; central Palladian window with sidelights, sawtooth shingle gable bottoms, side-gable ventilators, enclosed porch/window bay resized, unevidenced chimney removed. Width extension is inference; identity remains held. Large wall/roof planes panelized (<=2.4 m) and wall colour written as baseColorFactor so openings/features are not twisted/hidden in renders. Regression check vs stage-3: no added complexity without evidence; openings on modelled walls, not the footprint bbox.

Heights eave 3.2 m / total 5.8 m: 1.5 story, three front gables from sheet/photo proportion; no Overture height.
Palette WALL [0.86, 0.82, 0.74, 1], ROOF [0.45, 0.4, 0.36, 1], ACCENT [0.28, 0.3, 0.32, 1], texture clapboard,
from documented materials. Gaps/inference flagged in held_reason and match
decision. Mapillary not used — NPS sheet/photo were the evidence base.

## Judge reviews

# Judge — 82001627 (independent, az2-2 Yuma)

Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: Truncated 88.0 m2 footprint is far below the documented ~35x45 ft house, compressing the three front gables into small end peaks.
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Evidence: nomination Section 7 text and B/W photo from cache-az2-2 (82001627-Text.txt / img/82001627-1.png), README match/model notes, and independent render of candidate.gltf (cache-az2-2/render-judge/82001627.png). Colours judged only as documented-material inference because photos are black-and-white.

Critique: Central Palladian window, sawtooth shingle gable bottoms, window bay/enclosed porch entry composition are not readable; front elevation is effectively blank in render and a chimney is added without evidence. Clapboard palette is plausible from B/W evidence. Detail: Palladian/ventilator silhouette must be restored, not generic dormers.

## Re-judge (stage-5, independent)

Final scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: Assumptive truncated 88.0 m2 footprint does not establish the documented ~35x45 ft plan; widening toward 35 ft is inference beyond the footprint.
footprintProblem: too-small

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.
Evidence: nomination text and B/W photo from cache-az2-2 (82001627-Text.txt / img/82001627-1.png), prior JUDGE.md, README match/stage-5 notes, and independent renders of candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf via pipeline/render_gltf_png.py. Colours judged only as documented-material inference because photos are black-and-white. This judge did not sculpt or fix this model.
Critique: Three front gables now read at the front end and clapboard palette is plausible, but the central Palladian window, sawtooth shingle gable bottoms, side ventilators and enclosed-porch/window-bay entry composition are not legible in the render; side openings are sparse bowties.
Regression check: Unevidenced chimney removed (good); no generic dormers added, but panelization triangulation and blank front gable faces regress detail legibility vs stage-3.
