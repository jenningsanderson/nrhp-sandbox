---
nrhp_ref: 90001351
name: Loudon Town Hall
state: new-hampshire
county: merrimack
city: Loudon
address: Jct. of Clough Hill and Youngs Hill Rds.
gers_id: 053c40e0-6be1-44cb-b95d-c701f8129fd0
overture_version: 2
status: finished
lon: -71.43063885000001
lat: 43.33270345
eave_height_m: 7.3
total_height_m: 19.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001351
sculpt: sculpt.py
anchor:
  lon: -71.43063885000001
  lat: 43.33270345
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000632f6f6990db51c017bb7d5699aa4540d38558fd91db51c09059ac9795aa4540286211c38edb51c01a4927b792aa4540b80b282f8ddb51c0a1aaf87596aa4540632f6f6990db51c017bb7d5699aa4540
  bbox:
  - -71.4307855
  - 43.3326024
  - -71.4304922
  - 43.3328045
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 2036db1e-91d2-4ca3-8af1-cdb243a89aed
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001351 — Loudon Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Loudon Town Hall 1779/1847 Greek Revival, 2.5-story gable main block corrugated metal roof, SE gable main facade 3 bays by tall pilasters, centre double six-panel doors granite steps, side bays 12/12 first + stained-glass second, centre second windowless lettering (not modelled), pedimented box cornice windowless gable. SW/NE lateral 5-bay first 12/12 (NE one side door/ramp/fire escape, simplified), 4 stained second. NW rear 2+2+9/6 attic. Two-stage square belfry astride ridge at SE: clapboard base, flush belfry rectangular openings bell, low pyramidal roof railing, tall pyramidal spire globe/weathervane. Brick chimney NE slope below tower. Photo1 SW+SE viewed.

## Match decision

Assumptive identity_held: score33.4 (just under 34) but nearest dist6.6m, 14.9x18.7m 275.5m2 at Clough/Youngs Hill junction, SE gable orientation converges; next 428m2 at 36m rejected oversize/far. Chosen GERS `053c40e0-6be1-44cb-b95d-c701f8129fd0` v2, score 33.4,
dist 6.6 m, area 275.5 m². Anchor = footprint ring
vertex-mean (-71.43063885000001, 43.33270345), never the NRHP point [-71.43046579699995, 43.33263421500004].

## Model / stages / palette / heights

Frame: u 14.98m NE along SE facade at 58.3deg, v 18.68m NW depth, SE front v=-9.34.

1. Massing: footprint-rooted main block/roof/tower forms per nomination.
2. Openings/features: doors/windows/bays per Section 7 and photo.
3. Refinement: cornices/bands/chimneys/steps/porch/tower detail as documented;
   lettering not modelled.

Eave 7.3m/ridge 10.3m/belfry-spire total 17.2m from photo proportion vs 15m facade. Gaps/inference flagged in match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

5. Stage-5 fix (judge HELD 3.20): spire rebuilt tall and slender (4.3m rise to new total 19.6m, was stubby pyramid to 17.2m); belfry openings shrunk (0.85m wide); belfry railing added on all four sides; chimney recolored brick (accent palette now brick-brown). Identity remains assumptive.

## Judge reviews

# Judge review — 90001351 Loudon Town Hall
Judge agent: 139fbed8-256d-4b27-929e-574032580e0c
Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Make the spire tall and slender as photographed (current stubby pyramid), shrink belfry openings, add belfry railing, and recolor chimney brick.
footprintProblem: unsure-match
Section 7/photos: 2.5-story Greek Revival, SE gable facade 3 bays with tall pilasters, center double doors, windowless pediment gable, lateral 5-bay first/4 second, two-stage belfry astride ridge with low pyramidal roof+railing and tall pyramidal spire with globe/weathervane, metal roof.
Model gets bay counts, pilasters, windowless gable/center, belfry stages and grey metal roof; openings are regular.
Spire proportion is the main silhouette error — far shorter/stubbier than photos — and belfry openings are oversized, railing absent, chimney blue-grey not brick.
Identity assumptive (score 33.4, 6.6 m) but size/orientation converge; footprint fit borderline pass.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Identity remains assumptive (score 33.4, 6.6 m) and base band turned brick-brown with accent palette; verify match and restore granite-grey foundation.
footprintProblem: unsure-match
Improvement vs prior 3.20: spire now tall/slender as photographed, belfry openings shrunk, four-sided belfry railing added, chimney brick-tone.
Bay rhythm, windowless pediment/centre and pilasters retained; no regression vs stage 3 except foundation-band colour.
Passes bar (mean>=3.5, none<3, footprint=3) with identity caveat recorded.
