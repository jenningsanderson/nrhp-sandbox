---
nrhp_ref: '91001897'
name: Miller, Cleo F., House
state: kansas
county: coffey
city: Lebo
address: Jct. of Broadway and Coffey Sts.
gers_id: 5309cf02-da42-4b7e-9ad5-81e6cdb3e20a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; assumptive axis mismatch
lon: -95.86259398
lat: 38.41542254
eave_height_m: 3.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001897.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001897.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001897
sculpt: sculpt.py
anchor:
  lon: -95.86259398
  lat: 38.41542254
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000044ac59c235f757c03d563a692b35434063b7cf2a33f757c043893b832b354340bcd1223633f757c071a5434c2e354340d36641cd35f757c06b7242322e35434044ac59c235f757c03d563a692b354340
  bbox:
  - -95.8626588
  - 38.4153873
  - -95.862498
  - 38.4154754
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; assumptive axis mismatch
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001897 — Miller, Cleo F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge scores 3/3/3/3/2 = 2.8 HELD, footprintProblem: wrong-building (see JUDGE.md).

## Evidence

c.1899 one-story frame Queen Anne cottage, SW corner Broadway/Coffey, N facade, hipped roof projecting cross gables asphalt (orig cedar), 31x49ft overall incl 5ft wrap porch N+E and 9ft-dia corner pergola, front rect 26x24ft + rear ell, German lap siding, shingled gable faces, paired brackets, classical entablature, lacy verge/bow-tie frieze, fretwork porch+turned columns, transomed single-hung windows N/E flanking entries under gables, 1/1 elsewhere, putty/white current colours, chimneys/finials removed. Historic photo viewed.

## Match decision

Chosen GERS `5309cf02-da42-4b7e-9ad5-81e6cdb3e20a` v4, score 26.3, dist 13.7 m,
area 130.5 m², sources Microsoft ML Buildings. score26.3 dist13.7m area130.5m2, nearest, margin15.0; 14.0x9.7m matches 49x31ft overall dimensions but long axis E-W vs nomination N-S: assumptive <=25m at named junction, identity_held orientation.
Anchor = footprint ring vertex-mean (-95.86259398, 38.41542254), never the NRHP point [-95.86247790999994, 38.415597398000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.0×9.7 m bbox on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/turret/steps/sign bands as documented;
   lettering not modelled.

5. Stage-5 fix (judge largest discrepancy): compact front block + rear ell proportions, smaller cross gables with shingled faces, sloped porch roofs, open fretwork pergola (column ring + rails + cone, solid drum removed); footprint orientation/identity remains HELD and unresolved by sculpting. Regression check vs stage 3: window regularity/bay rhythm preserved, no complexity added without evidence; verified no-arg run writes candidate.gltf and render checked.

Heights eave 3.4 m / total 6.8 m from nomination form and
photo proportion (see sculpt.py). Gaps/inference flagged in match decision;
unseen elevations follow the documented rhythm. Mapillary not used — nomination
text/photos (KSHS where NPS not digitized) were sufficient.

## Judge reviews

# Independent judge — 91001897

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: footprint long axis runs E-W (14.0x9.7m) while nomination 31x49ft house with north facade/rear ell runs N-S, so identity/orientation is unverified and porch/pergola sit on the wrong proportions
footprintProblem: wrong-building

Evidence: Section 7 + historic/1991 photos (cache-ks2-6) vs candidate render.
Massing/roof 3: one-story hipped cottage with projecting cross gables and corner pergola is recognisable, but the elongated E-W block and oversized triangular gables distort the compact 26x24ft front block + rear ell in photos; porch roof is a flat slab.
Openings/bays 3: N/E entries under gables with flanking transomed windows and regular 1/1 rhythm elsewhere; window regularity is good, no irregular overlap regression.
Features 3: wrap porch, columns/rails, brackets/entablature present, but pergola is a solid cylinder rather than an open fretwork/bow-tie porch corner; lacy verge/frieze and shingled gable faces only suggested. No chimneys/finials, correctly removed; no signage/dormers in evidence.
Materials/color 3: putty walls/dark asphalt roof plausible for current colours; German lap siding/shingle texture not legible in render.
Footprint fit 2: area/dimensions match 49x31ft only when rotated 90 degrees; assumptive <=25m match at junction, identity_held.
Regression/detail: silhouette pergola cone is correct in kind (not spire/statue), but solid drum is the detail error.

## Independent re-judge (stage-5)
Final scores: 3.5/3/3.5/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Footprint identity/orientation unresolved — E-W long axis vs documented N-S 31x49 ft house; assumptive match remains identity-held and porch deck/columns run the full north length past the front block along the rear ell.
footprintProblem: wrong-building
Critique: Compact front block + rear ell, smaller shingled cross gables, sloped porch roofs and open column-ring pergola with cone (solid drum gone) are real improvements; transomed N/E entries and regular 1/1 rhythm preserved, putty/dark-asphalt palette plausible, siding/shingle texture still not legible. Regression/detail: pergola cone correct in kind (not spire/statue), no chimneys/finials/signage/dormers invented, window regularity good. Candidate == rounds/stage-5.gltf verified.
