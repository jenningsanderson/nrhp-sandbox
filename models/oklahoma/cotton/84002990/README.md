---
nrhp_ref: '84002990'
name: Cotton County Courthouse
state: oklahoma
county: cotton
city: Walters
address: 301 N. Broadway
gers_id: 8f18eecc-4d55-4f41-9e35-97526762dee2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; below judge pass bar (mean 3.0, verdict HELD); ships with quality
  noted, iteration continues; awaiting judge; identity_held assumptive match (score
  18.3, 21.7m east of point on Broadway)
lon: -98.30731733
lat: 34.36084633
eave_height_m: 11.0
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002990.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002990.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002990
sculpt: sculpt.py
anchor:
  lon: -98.30731733
  lat: 34.36084633
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d9092fc1a99358c0656d533c2e2e4140d9092fc1a99358c0991249f4322e4140e34f5436ac9358c0991249f4322e4140e34f5436ac9358c08352b4722f2e414019c5724bab9358c08352b4722f2e414019c5724bab9358c0656d533c2e2e4140d9092fc1a99358c0656d533c2e2e4140
  bbox:
  - -98.307386
  - 34.360786
  - -98.307236
  - 34.36093
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; below judge pass bar (mean 3.0, verdict HELD); ships with
    quality noted, iteration continues; awaiting judge; identity_held assumptive match
    (score 18.3, 21.7m east of point on Broadway)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002990 — Cotton County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): floating south pilaster removed (pilasters only where walls exist, all facades), rusticated ground floor in stone (no black band) with water table, regular paired 1/1 sash bays, bracketed doorway lintels, plaques, cornice+parapet, unevidenced chimney removed; addressing judge largest discrepancy (detached pilaster, black ground floor, illegible paired bays). Too-small/assumptive footprint unchanged.
Status held: awaiting independent judge; stage-5 fix candidate awaiting re-judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1926 three-story rectangular shaped-stone-block courthouse, rusticated ground floor separated by water table, plain pilasters alternating with paired 1/1 wood window bays, four doorways with small lintel on console brackets and beveled-glass transom over double wood doors, flat roof, cornice and low parapet on four facades, overlapping rectangular/diamond plaques between 2nd/3rd story windows. Photo 1 (front and north side, facing SE) viewed.

## Match decision

Chosen GERS `8f18eecc-4d55-4f41-9e35-97526762dee2` v4, score 18.3, dist 21.7 m,
area 198.4 m², sources Microsoft ML Buildings. ASSUMPTIVE identity_held: nearest 21.7m score 18.3 (<=25m, east of NRHP point at 301 N Broadway), no other candidate within 276m; 13.8x15.9m L footprint smaller than photo suggests, flagged too-small risk. Wrong-nearest check: no competing footprint exists in fetch.
Anchor = footprint ring vertex-mean (-98.30731733, 34.36084633), never the NRHP point
(-98.30762209899996, 34.36085205100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower/dome massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/marquee/signage/chimneys as
   documented; lettering not modelled.

Heights eave 11.0 m / total 11.8 m from nomination storeys and
photo proportion (see sculpt.py SPEC note). Palette wall [0.72, 0.66, 0.56],
roof [0.4, 0.39, 0.37], accent [0.22, 0.2, 0.18], texture ashlar.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 84002990 Cotton County Courthouse

Scores: 2/2/2/4/2 = 2.40
Verdict: HELD
Largest discrepancy: footprint/model is too small and garbled for the documented courthouse: a detached pilaster floats beside the block, the ground floor reads as a black band, and paired bays between pilasters are not legible
footprintProblem: too-small

Independent judge (separate from sculptor), cache-ok1-0. Compared candidate.gltf render
(render-judge-84002990.png in cache) against cached NPS nomination Section 7 text and
Photos sheet. Score order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Materials scored
from documented palette/texture in sculpt.py/README where the render washes wall
texture to tan.

Stone palette is apt, but the 13.8x15.9 m L footprint (assumptive match, score 18.3, 21.7 m) cannot carry the photo's three-story rectangular courthouse; rusticated ground floor/water table, four bracketed doorways, plaques, cornice and parapet are missing or distorted, and the roof notch is unevidenced. Regression/detail: window shapes are irregular/triangular in render and must return to regular paired 1/1 sash bays; no chimney/signage issue.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: assumptive 13.8x15.9 m footprint too small for documented three-story courthouse; rusticated ground floor/water table still weak
footprintProblem: too-small
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-0). Floating pilaster removed, paired bays between pilasters, doorways, cornice/parapet now legible. Regression vs stage-3: windows back to regular paired rectangles, no spurious chimney/signage.
