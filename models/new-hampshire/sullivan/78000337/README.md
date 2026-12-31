---
nrhp_ref: 78000337
name: Reed, Isaac, House
state: new-hampshire
county: sullivan
city: Newport
address: 30--34 Main St.
gers_id: b282df49-4c4c-458e-9c7c-6137be074bee
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (sullivan-1): merged civic-row footprint identity
  assumptive; only west block plus ell modelled from 397m2 outline, footprint fit
  2 (JUDGE)'
lon: -72.17227883
lat: 43.36405885
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000337
sculpt: sculpt.py
anchor:
  lon: -72.17227883
  lat: 43.36405885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000cd04c3b9060b52c0f8f7be5d9bae454018ef22a70a0b52c0351ce09398ae4540e3512ae1090b52c0a781d54796ae454079454b79080b52c0fac1af4797ae4540a33ac20e080b52c036e0980a96ae4540992e1fa4020b52c0c3746be399ae45407bcdbc66030b52c0809312279cae45405d52b5dd040b52c03458271d9bae45401bbf4b04050b52c0451f3d8f9bae45402cc8e072060b52c00a21318b9aae4540cd04c3b9060b52c0f8f7be5d9bae4540
  bbox:
  - -72.1725252
  - 43.3639539
  - -72.1720362
  - 43.3641404
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (sullivan-1): merged civic-row footprint
    identity assumptive; only west block plus ell modelled from 397m2 outline, footprint
    fit 2 (JUDGE)'
  sculptor_agent: 37c72178-5351-4a30-9a11-1f22ed9dd2bc
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000337 — Reed, Isaac, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed. Identity: assumptive identity_held (merged footprint; west block only).

## Evidence (Section 7 read; Photos PDF viewed)

c.1869 two-story clapboard Second Empire house, mansard roof with dormers with central segmental pediments, bracketed bay window abutting porch sheltering sidehall entry, molded window heads, 2/2 sash, panelled frieze and paired brackets at cornice; original mansarded section and rear ell only remaining (rear additions/porches removed 1976); photo caption 20x32ft section. Photo viewed: 3-bay front, entry porch left, bay right, two front dormers.

## Match decision

REJECTED top ab7f5d08 'The Old Courthouse' (24.7m) and cc397e97 Newport Opera House by name. Chosen b282df49 (14.2m,397m2) is a merged civic-row footprint; its distinct west block (7.8x8.6m in footprint frame, matching 20x32ft section + ell) at the published Reed coordinates/east side of Main St south of Opera House is modelled only, rest of merged footprint not modelled. identity_held assumptive (merged footprint).
Chosen GERS `b282df49-4c4c-458e-9c7c-6137be074bee` v2, score 25.8, dist 14.2 m, area 397.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.17227883, 43.36405885), never the NRHP point (-72.17216806399995, 43.36425296900006).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof/tower forms per nomination, frame u at 26°.
2. Openings/features: doors, windows, dormers/bays/tower openings per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/belfry details, steps as documented; lettering not modelled.

Heights eave 6.2 m / total 9.4 m. Eave 6.2m/mansard top 9.4m from two-story form + dormered mansard in photo; Overture merged h3.87 rejected.
Mapillary not used — NPS text/photos were sufficient. Unseen elevations follow the documented rhythm; gaps are flagged in the match decision.
5. Fix (stage-5, judge HELD 2.80): rear ell modelled behind main block (2 levels, gable roof, chimney); segmental-pediment dormer caps added; panelled frieze panels and paired brackets added at cornice; front 3-bay rhythm kept regular. Merged-footprint identity remains assumptive.
6. Fix (stage-6, re-judge HELD 3.00): duplicate second brackets() call removed (brackets were doubled); rear-ell eave raised 4.8→5.2 m so upper ell windows clear the eave; molded window heads added on front. Merged civic-row footprint identity remains assumptive/held.

## Judge reviews

# Judge review — 78000337 Reed, Isaac, House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Model the rear ell and segmental-pediment dormer caps; only the west block of a merged civic-row footprint is present.
footprintProblem: merged

Second Empire read is right: steep mansard hip with cap, two front dormers, bracketed bay right of entry, porch left with pediment suggestion.
Front 3-bay rhythm matches photo; side windows regular.
Rear ell (part of the surviving original section) is absent; dormer pediments, panelled frieze and paired brackets are only hinted.
Merged 397 m2 footprint identity is assumptive; modelled block is a fraction of the outline.

## Re-judge after stage 5
Re-judge scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged civic-row footprint identity remains assumptive and rear ell extends beyond the modelled west block; brackets are duplicated by two calls.
footprintProblem: merged
Rear ell now modelled with gable roof/chimney, segmental-pediment dormer caps, panelled frieze and paired brackets added; front 3-bay rhythm kept regular.
Second Empire mansard/bay/porch read matches photo, but ell second-level windows are cramped under eave.
Improvement from prior mean 2.80, still HELD on footprint fit.

## Re-judge after stage 6
Re-judge scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged civic-row footprint identity remains assumptive — only the west block plus ell is modelled from the 397 m2 outline.
footprintProblem: merged
Duplicate brackets() call removed, rear-ell eave raised so upper windows clear it, and molded front window heads added; candidate verified identical to rounds/stage-6.gltf.
Regression check vs stage 3: rear ell, segmental dormer caps, frieze/brackets are real gains over stage 3 with regular 3-bay front; no new irregular complexity.
No net score change from stage-5 mean 3.00 (minor fixes within same categories), still HELD on footprint fit.
