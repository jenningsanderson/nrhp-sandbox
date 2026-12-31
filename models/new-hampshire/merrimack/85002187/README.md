---
nrhp_ref: 85002187
name: Whipple, Dr. Solomon M., House
state: new-hampshire
county: merrimack
city: New London
address: Main St.
gers_id: 8cce93e7-f6b1-4a61-a70a-ea4e62816452
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (merrimack-4 assumptive): identity unverified,
  reassigned candidate 29.4m away, barn/addition proportions conjectural, footprint
  fit 2 (JUDGE stage-5 re-judge)'
lon: -71.9845652
lat: 43.413371
eave_height_m: 6.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002187
sculpt: sculpt.py
anchor:
  lon: -71.9845652
  lat: 43.413371
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000034d93f4f03ff51c0042f4498ecb44540bce4243905ff51c0f45f3134e8b44540998a43ec02ff51c061ee4916e6b44540117f5e0201ff51c0057d337beab4454034d93f4f03ff51c0042f4498ecb44540
  bbox:
  - -71.9846938
  - 43.4132717
  - -71.9844366
  - 43.4134703
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (merrimack-4 assumptive): identity unverified,
    reassigned candidate 29.4m away, barn/addition proportions conjectural, footprint
    fit 2 (JUDGE stage-5 re-judge)'
  sculptor_agent: 8fd98dcf-421c-47dd-b654-50cd00ffeeaa
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002187 — Whipple, Dr. Solomon M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1850 two-story white Greek Revival house, original block 16x36ft, 3 bays, one room deep, flush-board front, 8/12 asphalt roof ridge parallel Main St, pediment gables with triangular louvered vents, Doric pilasters/entablature, tripartite window over door, 6/6 sash with shutters, 4-panel door+sidelights, 1940s Doric portico with balustrade; two continuous-architecture additions to renovated barn behind. Photos viewed gable/front.

## Match decision

REJECTED top bc9936fe 'New London Information Office' 58.4m2 6.8x8.6m at 24.4m (wrong name/size, across Main) and 0fa71ee1 1390.6m2 modern assisted-living merged mass at 27.3m. Chosen 8cce93e7 score10.6 dist29.4m area234.5m2 17.6x13.4m south side of Main, street-parallel orientation, house+additions+barn continuous form; 25-50m with convergence, identity_held.
Anchor = footprint ring vertex-mean (-71.9845652, 43.413371), never the NRHP point (-71.98418800699994, 43.41360110900007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.6x13.4 m frame (u at 57.5 deg), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, finials as documented; lettering not modelled.

Heights eave 6.2 m / total 8.0 m from nomination form and photo proportion.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge HELD 3.00, footprint fit 2): front block shrunk to documented 36x16ft (11.0x4.88m) one-room-deep core at front of footprint; two continuous additions stepped down behind it (eaves 5.0/4.2m); barn lowered (eave 4.8/ridge 6.9m); arched gable vents replaced with triangular louvered pediment vents; chimney recentered on core ridge, brick-tone. Identity remains unverified/reassigned (identity_held) — geometry now matches documented core, match itself not resolved.

## Judge reviews

# Judge review — 85002187 Whipple, Dr. Solomon M., House
Judge agent: 139fbed8-256d-4b27-929e-574032580e0c
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Verify identity and shrink the front block to the documented 16x36 ft one-room-deep core; current 8.5 m-deep front block plus barn mass reads as a different, larger complex.
footprintProblem: unsure-match
Section 7: 1850 two-story Greek Revival, original block 16x36 ft, 3 bays, one room deep, ridge parallel to Main St, triangular pediment vents, tripartite window over door, Doric portico, continuous additions to barn.
Model codes tripartite window, portico+balustrade, pilasters, shutters and white palette, but gable vents are arched not triangular and barn roof is oversized/steep in render.
Front-block depth (8.5 m) contradicts 16 ft core; additions/barn proportions are conjectural.
Identity: reassigned candidate 29.4 m away after rejecting nearer masses — convergence is asserted, not demonstrated; footprint fit cannot pass.

## Re-judge after stage 5
Re-judge scores: 3/3/4/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity still unverified (reassigned, 29.4 m) and the full-depth barn mass still dominates the documented core; verify match and barn/addition proportions.
footprintProblem: unsure-match
Improvement vs prior 3.00: front block now documented 36x16 ft one-room-deep core, additions stepped down, triangular pediment vents replace arched; no window-regularity regression.
Barn (6.6x13.4 m, ridge 6.9 m) and addition proportions remain conjectural, chimney is roof-mat not brick.
Footprint fit stays 2 until identity is demonstrated, so HELD despite better geometry.
