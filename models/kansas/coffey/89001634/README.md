---
nrhp_ref: '89001634'
name: US Post Office--Burlington
state: kansas
county: coffey
city: Burlington
address: 107 S. Fourth St.
gers_id: fbcab630-43fd-4637-a7dd-a97494092461
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; merged footprint annex
lon: -95.73602688
lat: 38.19438119
eave_height_m: 4.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001634.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001634.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001634
sculpt: sculpt.py
anchor:
  lon: -95.73602688
  lat: 38.19438119
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008bbf92501fef57c049f4328ae5184340ded4f6651fef57c0b42be395da1843403cf9f4d816ef57c03780c86cda1843401e8425c316ef57c00200b672e5184340e11ae95619ef57c0ba394b7fe5184340a0596d5919ef57c0d3af6312e41843407cc509021aef57c026aebe15e418434016a1d80a1aef57c0342669a3df18434058795d1a1aef57c0342669a3df18434076d7231e1aef57c0fae5dda2dd184340df5394a61cef57c0b21f73afdd1843409e7b0f971cef57c0fcfac67ce51843408bbf92501fef57c049f4328ae5184340
  bbox:
  - -95.7362914
  - 38.1941658
  - -95.7357643
  - 38.194505
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; merged footprint annex
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89001634 — US Post Office--Burlington

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge scores 3/3.5/3/3.5/2 = 3.0 HELD, footprintProblem: merged (see JUDGE.md).

## Evidence

c.1940-41 one-story ridge-hipped buff brick+limestone Classical Revival post office, E facade, 60x60ft, loading dock N, four limestone pilasters+entablature, recessed centre, double door+large transom, two large flanking windows, smaller double-hung in end brick walls, wide steps, copper roof. Photo1 viewed.

## Match decision

Chosen GERS `fbcab630-43fd-4637-a7dd-a97494092461` v4, score 90.0, dist 0.0 m,
area 1321.2 m², sources Microsoft ML Buildings. score90 point-in-footprint margin88.1, area1321m2 far larger than 60x60ft(334m2) historic core: footprint merged with later/west annex mass; historic core modelled at E end, low annex fills remainder. identity_held merged-footprint.
Anchor = footprint ring vertex-mean (-95.73602688, 38.19438119), never the NRHP point [-95.73619380799994, 38.19426880300006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 46.1×37.5 m bbox on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, porch/turret/steps/sign bands as documented;
   lettering not modelled.

5. Stage-5 fix (judge largest discrepancy): western annex removed entirely -- only documented 60x60 ft historic core modelled, merged-footprint remainder left empty, recessed centre limestone wall, distinct transom, undocumented step columns removed; footprint remains merged/identity of core held. Regression check vs stage 3: window regularity/bay rhythm preserved, no complexity added without evidence; verified no-arg run writes candidate.gltf and render checked.

Heights eave 4.6 m / total 6.4 m from nomination form and
photo proportion (see sculpt.py). Gaps/inference flagged in match decision;
unseen elevations follow the documented rhythm. Mapillary not used — nomination
text/photos (KSHS where NPS not digitized) were sufficient.

## Judge reviews

# Independent judge — 89001634 US Post Office--Burlington

Scores: 3/3.5/3/3.5/2 = 3.0
Verdict: HELD
Largest discrepancy: Merged footprint (1,321 m2 versus the 60x60 ft / 334 m2 historic core) is filled with a huge low western annex under the same copper-green roof, which dominates the silhouette and is not part of the documented building.
footprintProblem: merged

Evidence: Section 7 (c.1940-41, one-story ridge-hipped buff brick and limestone, east facade, 60x60 ft, loading dock north, four limestone pilasters supporting limestone entablature, recessed centre limestone wall, double door with large transom, two large flanking windows, smaller double-hung window in each end brick wall, wide steps, copper roof) and nomination photos, compared with candidate render and sculpt.py.
Critique: Massing/roof 3 — historic core is correctly sized (about 18.3x18.4 m) with hipped roof at the east end, but the annex mass and its oversized green hip/flat roof overwhelm it. Openings/bays 3.5 — facade door, two large windows and end windows match; side windows are inferred and the annex is blank. Features 3 — pilasters, entablature, steps and north dock present; centre wall is flat rather than recessed, transom is not distinct, and two tiny columns at the steps are undocumented. Materials/color 3.5 — buff brick, limestone trim and patinated copper roof correct for the core, wrongly extended over the annex. Footprint fit 2 — point-in but merged with later/west annex mass, identity of the core held only.
Regression/detail check: Openings regular, no overlapping complexity; silhouette checked — no dormers, chimneys or signage documented or modelled, copper hip roof correct on the core only.

## Independent re-judge (stage-5)
Final scores: 4/3.5/3.5/3.5/2 = 3.4
Verdict: HELD
Largest discrepancy: Footprint remains merged (1,321 m2 vs 334 m2 historic core); stage-5 correctly models only the documented 60x60 ft core and leaves the western annex empty, so the model no longer fills its footprint.
footprintProblem: merged
Critique: Annex removal, recessed centre limestone wall, distinct transom and removal of undocumented step columns fix stage-3 faults; ridge-hipped copper roof, pilasters/entablature, wide steps and buff-brick/limestone palette read correctly. Side openings remain partly inferred. Regression/detail: openings regular, no invented dormers/chimneys/signage, copper hip now on core only. Candidate == rounds/stage-5.gltf verified.
