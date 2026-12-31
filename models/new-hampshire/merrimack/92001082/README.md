---
nrhp_ref: 92001082
name: Harvey, Matthew, House
state: new-hampshire
county: merrimack
city: Sutton
address: W side of Harvey Rd., 0.25 mi. N of jct. with Keyser St.
gers_id: 55e6fab8-2a09-43d3-ae1d-1c2971a42cde
overture_version: 4
status: held
lon: -71.9556091
lat: 43.37321635
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001082
sculpt: sculpt.py
anchor:
  lon: -71.9556091
  lat: 43.37321635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000002fc091d2afd51c0b3b794f3c5af454038cd4c7a29fd51c0908bc5cac3af454045251a4927fd51c06cddbc27c5af45400f54d7eb27fd51c08e098c50c7af454002fc091d2afd51c0b3b794f3c5af4540
  bbox:
  - -71.9556954
  - 43.3731626
  - -71.9555228
  - 43.3732701
publishable: false
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (merrimack-5 assumptive): identity/depth unresolved,
  restored 32ft depth exceeds 7.9m-deep footprint at 21.6m distance, footprint fit
  2 (JUDGE stage-5 re-judge)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (merrimack-5 assumptive): identity/depth
    unresolved, restored 32ft depth exceeds 7.9m-deep footprint at 21.6m distance,
    footprint fit 2 (JUDGE stage-5 re-judge)'
  sculptor_agent: 2036db1e-91d2-4ca3-8af1-cdb243a89aed
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001082 — Harvey, Matthew, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Matthew Harvey House c.1800 Georgian/Federal 2.5-story wood-frame, main block 36.5x32ft, faces south, clapboard graded exposure, wood-shingle gable, large central brick chimney through ridge, granite underpinning. South 5-bay symmetric, 9/6 first 6/6 second, blinds, monumental Tuscan central doorway pilasters/entablature two-leaf door sidelights granite slab step, projecting double eaves cornice. East secondary facade door+asymmetric windows attic centre; west balanced 2+2+attic; north 3 bays/floor centre back door intersected by 17ft-square 1.5-story wing to 18x49ft shed north (separate footprint, not modelled). Photo1 south+east viewed.

## Match decision

Assumptive identity_held: score18.4 nearest dist21.6m area92.8m2 11.8x7.9m vs documented 11.1x9.8m main block (ML depth shrink), W side Harvey Rd; aligned 92.0m2 footprint 36m north matches wing/shed complex, supporting pair identity; main block only modelled. Chosen GERS `55e6fab8-2a09-43d3-ae1d-1c2971a42cde` v4, score 18.4,
dist 21.6 m, area 92.8 m². Anchor = footprint ring
vertex-mean (-71.9556091, 43.37321635), never the NRHP point [-71.95559459499998, 43.37297226100003].

## Model / stages / palette / heights

Frame: u 11.8m ENE along south facade at 23deg, v 7.94m NNW depth, south front v=-3.97.

1. Massing: footprint-rooted main block/roof/tower forms per nomination.
2. Openings/features: doors/windows/bays per Section 7 and photo.
3. Refinement: cornices/bands/chimneys/steps/porch/tower detail as documented;
   lettering not modelled.

Eave 6.4m/ridge 8.65m/chimney total 9.0m: 2.5 stories, photo proportion vs documented 11.1m facade. Gaps/inference flagged in match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

5. Stage-5 fix (judge HELD 3.00, footprint fit 2): main block restored to documented 36.5x32ft (11.13x9.75m) — depth exceeds the 7.9m ML-shrunk footprint, identity remains held/unverified; roof pitch shallows accordingly; 17ft-square 1.5-story north wing added (shed beyond is a separate footprint, still omitted); central chimney brick-tone and slimmer, blinds lightened from near-black and narrowed, doorway sidelights added, granite underpinning recolored.

## Judge reviews

# Judge review — 92001082 Harvey, Matthew, House
Judge agent: 139fbed8-256d-4b27-929e-574032580e0c
Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Resolve identity/depth: footprint depth 7.9 m vs documented 32 ft (9.8 m) main block at 21.6 m distance; restore depth/pitch and brick chimney color if match stands.
footprintProblem: unsure-match
Section 7/photos: c.1800 Georgian/Federal 2.5-story main block 36.5x32 ft facing south, 5-bay symmetric front, blinds, monumental Tuscan doorway, large central brick chimney, east secondary door, north wing/shed complex.
Model codes 5-bay front, blinds, entablature/pilasters, attic windows and central chimney position; bay rhythm is regular.
But roof is steep over the shrunken depth, chimney/shutters render near-black oversized, doorway detail crude, and wing/shed are omitted.
Identity assumptive at 21.6 m with depth shrink admitted in README — footprint fit fails until identity/depth are verified.

## Re-judge after stage 5
Re-judge scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity/depth unresolved: restored 32 ft depth and added north wing deliberately exceed the 7.9 m-deep footprint at 21.6 m distance; verify match before footprint fit can pass.
footprintProblem: unsure-match
Improvement vs prior 3.00: documented 36.5x32 ft block and shallower pitch restored, 17 ft north wing added, blinds narrowed/lightened, sidelights added; 5-bay regularity retained, no regression.
Chimney is roof-mat brown-grey not brick, doorway detail crude, shed beyond wing still omitted.
Geometry matches nomination better, but footprint fit stays 2 until identity is demonstrated.
