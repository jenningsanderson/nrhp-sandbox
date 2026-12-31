---
nrhp_ref: 89002055
name: Union Hotel
state: new-hampshire
county: carroll
city: Wakefield
address: Main St. at Chapel St.
gers_id: 76dc7ae1-cc7e-4ca2-9b8e-f80b77786d5b
overture_version: 4
status: held
lon: -71.0244181
lat: 43.4921226
eave_height_m: 8.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002055
sculpt: sculpt.py
anchor:
  lon: -71.0244181
  lat: 43.4921226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001d4762388dc151c0117f5e0201bf4540e022410290c151c01045dcf703bf45406d8901b793c151c06df0749dfcbe4540dad59a9c90c151c021d56652f9be45401ce269438fc151c0203fc0fffbbe4540ecb9f1938fc151c06d945055fcbe45401d4762388dc151c0117f5e0201bf4540
  bbox:
  - -71.0246408
  - 43.4919837
  - -71.0242444
  - 43.4923086
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (carroll-3): courtyard footprint identity unverified,
  size/plan convergence only with no name in footprint; wing opening counts generic
  (JUDGE)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (carroll-3): courtyard footprint identity
    unverified, size/plan convergence only with no name in footprint; wing opening
    counts generic (JUDGE)'
  sculptor_agent: 8e4cb58c-b398-451e-819e-f6673c7b709e
  judge_agent: a16e8c90-dc57-4241-82c7-734f8dfd55db
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89002055 — Union Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

1855 vernacular hotel, west corner Main/Chapel; 2.75-story gable main block NE facade parallel Main St, two 2.5-story rear wings + long rear wing around courtyard, continuous 1-story hip veranda on public facades, clapboard cornerboards, corrugated-metal gable roofs wide box cornices returns, 6/6 sash, dormers in photo. Photo 1 viewed (from Main/Chapel).

## Match decision

REJECTED top 125584bd 79.3m2 12.5x6.3m NE of point: far too small for 4-component courtyard hotel. Chosen 76dc7ae1 score29.7 dist10.3m 542.9m2 concave courtyard-scale footprint SW of point; assumptive identity_held (no name in footprint, size/plan convergence).
Chosen GERS `76dc7ae1-cc7e-4ca2-9b8e-f80b77786d5b` v4, score 29.7, dist 10.3 m,
area 542.9 m², sources Microsoft ML Buildings. Identity: assumptive identity_held.
Anchor = footprint ring vertex-mean (-71.0244181, 43.4921226), never the NRHP point
(-71.02429753399997, 43.492361284000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -36.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/veranda/steps, signs as
   documented; lettering not modelled.

Heights eave 8.6 m / total 11.2 m. Main eave 8.6m/ridge 11.2m 2.75-story; wings 7.4/9.7m 2.5-story, photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (stage-5, judge HELD 3.00): veranda completed on all public facades -- columns, decks and rails added to the west and east side verandas (were unsupported slabs) matching the front, with cornerboards on the main block and dormers on both wing roofs. Rear-wing sash reduced so wing rhythms differ from the 3-floor main front. Regression/detail: 6/6 sash rhythm kept regular per facade. Courtyard footprint identity remains size/plan convergence only (no name in footprint), flagged -- not fixable in geometry.

6. Stage-6 fix (re-judge HELD 3.20, largest discrepancy: courtyard footprint identity size/plan only, no name; generic wing openings): identity cannot be verified in geometry and remains assumptive/held. Form strengthened from nomination text: courtyard elevations fenestrated (inner wing faces, main-block SW face, rear-wing NE face with courtyard door), documented open passageways at rear ends of both wings (south lattice-enclosed), wide box cornice/frieze bands on all four components, wing cornerboards, exposed-basement band on rear wing; main entrance centred in regular 5-bay front (was offset overlapping bays). 6/6 rhythm kept regular per facade.

## Judge reviews

# Judge review — 89002055 Union Hotel
Judge agent: a16e8c90-dc57-4241-82c7-734f8dfd55db (separate judge)
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Add veranda columns on all public facades and verify courtyard footprint identity
footprintProblem: unsure-match
Courtyard hotel wings, continuous veranda slabs, dormers and chimneys capture 1855 hotel form in photo.
Veranda lacks columns on side facades; window rhythm generic across wings.
Chosen by size/plan convergence only, no name in footprint — identity held.

## Re-judge after stage 5
Re-judge scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Verify courtyard footprint identity — size/plan convergence only, no name
footprintProblem: unsure-match
Veranda completed on all public facades with columns, decks and rails, plus cornerboards and wing dormers; rear-wing sash differentiated from main front.
6/6 rhythm regular per facade, but identity and generic wing openings cap the score. Improvement +0.20 over prior 3.00, below pass bar.

## Re-judge after stage 6
Re-judge scores: 3/4/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Courtyard footprint identity unverified — size/plan convergence only, no name in footprint; wing opening counts still generic
footprintProblem: unsure-match
Courtyard elevations fenestrated, documented rear passageways (south lattice-enclosed), box cornices, wing cornerboards, basement band and centred regular 5-bay entrance; openings 3->4.
No regression vs stage 3: veranda columns/rails on all public facades retained, 6/6 rhythm regular per facade, added detail is nomination-based. Improvement +0.20 over stage-5 mean 3.20, below pass bar.
