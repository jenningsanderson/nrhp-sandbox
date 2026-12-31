---
nrhp_ref: 80000295
name: Howe--Quimby House
state: new-hampshire
county: merrimack
city: Hopkinton
address: NW of Hopkinton on Sugar Hill Rd.
gers_id: a01b484b-1f0c-47b7-9cb6-964fd77b93f2
overture_version: 4
status: held
lon: -71.699701
lat: 43.158451
eave_height_m: 5.6
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000295
sculpt: sculpt.py
anchor:
  lon: -71.699701
  lat: 43.158451
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000064b2b8ffc8ec51c09be8f35146944540dc4aafcdc6ec51c09be8f35146944540dc4aafcdc6ec51c0221cb3ec4994454064b2b8ffc8ec51c0221cb3ec4994454064b2b8ffc8ec51c09be8f35146944540
  bbox:
  - -71.699768
  - 43.158396
  - -71.699634
  - 43.158506
publishable: false
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (merrimack-2 assumptive): identity/address unproven,
  assumptive 63.7m polygon-only 131m2 rectangle, footprint fit 2 despite mean 3.60
  (JUDGE stage-5 re-judge)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held (merrimack-2 assumptive): identity/address
    unproven, assumptive 63.7m polygon-only 131m2 rectangle, footprint fit 2 despite
    mean 3.60 (JUDGE stage-5 re-judge)'
  sculptor_agent: c2fc7c91-0eed-4a44-ac20-2f3e8b979c73
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000295 — Howe--Quimby House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

c.1780 central-chimney 2.5-storey frame Georgian dwelling, 1.5-storey ell, facade south five bays, gable end to road, 9/6 sash, Greek Revival remodelled entries with projecting cornices/pilasters/half sidelights, fieldstone foundation, projecting eaves with corner returns, clapboards, dormers on ell, screened rear porch, asphalt gable roof. Photo 1 (south+east elevations) viewed.

## Match decision

assumptive identity_held: polygon-overlap candidates only (NRHP polygon, dist to polygon point meaningless). REJECTED 456c79c2 448m2 L-shaped complex 109m (barn-scale merged outline, too large for house+ell); chosen a01b484b 131m2 10.9x12.2m rectangle 63.7m as house+ell merged outline, main 5-bay block at south front, ell behind within footprint. Identity not address-proven. Chosen GERS `a01b484b-1f0c-47b7-9cb6-964fd77b93f2` v4, score 30.0,
dist 63.7 m, area 131 m². Anchor = footprint ring
vertex-mean (-71.699701, 43.158451), never the NRHP point [-71.70032920259803, 43.15891209889926].
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted main/secondary blocks and roof forms per nomination.
2. Openings/features: bay rhythm, doors, windows, dormers/towers/bays per Section 7/photos.
3. Refinement: cornices/bands, porches, chimneys, steps, documented ornament.
5. Fix: screened rear porch (posts/screen panels/shed roof, inside footprint), ell entry with fanlight + half sidelights + cornice, front half sidelights, colliding east door removed for regular rhythm. Identity remains assumptive/held (63.7m, polygon-only) — geometry cannot prove address. Judge 3.40 HELD; awaiting re-judge.

Eave 5.6m/total 8.5m: 2.5 storeys + steep gable from Photo 1; Overture height 3.24m is ML underestimate, not used. Unseen elevations follow the documented rhythm; inferences are
flagged in the match decision / height note above.

## Judge reviews

# Judge review — 80000295 Howe--Quimby House
Judge agent: faf2562c-5b61-4729-bcad-e346b41dab20 (separate judge)
Scores: M/O/F/Mat/FP = 4/4/3/4/2 = 3.40
Final scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Verify identity/address before shipping as this house (assumptive, 63.7 m, polygon-only); add screened rear porch and ell entry with fanlight.
footprintProblem: unsure-match
Central-chimney 2.5-storey 5-bay Georgian frame block, 1.5-storey ell with dormers, Greek Revival entry cornice/pilasters, fieldstone base band and projecting eaves match text/photo well.
East side door collides with side-window rhythm; screened rear porch, ell entry/sunburst fanlight and half sidelights missing.
White clapboard/asphalt roof correct; massive central chimney is the right silhouette detail.
Held on footprint/identity alone: chosen 131 m2 rectangle is not address-proven and rejected barn-scale alternative leaves real wrong-building risk.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Identity/address remains unproven (assumptive, 63.7 m, polygon-only); verify this footprint is the Howe--Quimby House before shipping as it.
footprintProblem: unsure-match
Improvement from 3.40: screened rear porch, ell entry with fanlight/half sidelights/cornice, front sidelights added and colliding east door removed, restoring regular rhythm.
Massing, 5-bay facade, central chimney, ell dormers and white clapboard/asphalt palette match text/photo; held on footprint/identity alone despite mean above pass bar.
