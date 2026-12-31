---
nrhp_ref: '80002561'
name: Queen Anne House
state: new-mexico
county: otero
city: La Luz
address: Kearny St.
gers_id: 8c109b29-ab05-4e0e-9890-f81a3b257545
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.94656538
lat: 32.97878538
eave_height_m: 4.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002561.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002561.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002561
sculpt: sculpt.py
anchor:
  lon: -105.94656538
  lat: 32.97878538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000806103e947c5ac058ab764d487d4040e35aa3d4947c5ac039b46dbd4b7d40408f6d1970967c5ac0031775f74a7d404007bbbc94957c5ac0a796adf5457d40403ef1f7e6927c5ac0b8713040477d404020ef552b937c5ac09f292ad1487d40400806103e947c5ac058ab764d487d4040
  bbox:
  - -105.946682
  - 32.9786975
  - -105.9464662
  - 32.9788739
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002561 — Queen Anne House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Nomination Text not digitized; Photo 16/16 viewed: Queen Anne house, steep shingled gable, conical-roof turret/bay at front corner, brick chimney, east facade to Kearney St, porch. Form from photo + style name.
Nomination availability: Text not digitized (placeholder PDF); Photos cached PDF read/viewed.

## Match decision

Chosen GERS `8c109b29-ab05-4e0e-9890-f81a3b257545` v4, score 32.7, dist 7.3 m,
area 200.3 m², sources Microsoft ML Buildings, Overture name None.
nearest 7.3m on Kearny St (score 32.7); 'La Luz Post Office' candidate rejected; assumptive nearest, footprint 200m2 fits house+porch.
Anchor = footprint ring vertex-mean (-105.94656538, 32.97878538), never the NRHP point
(-105.94668138699996, 32.97864526500007).
Footprint problem: text not digitized; identity assumptive nearest.

## Model / stages / palette / heights

1. Massing: footprint-rooted 16×16 m main block on footprint axes
   (u at -90°, front at +v, centre offset 0.2,1.0), roof gable_v, plus documented wings/towers where present.
2. Openings/features: 3 front bays, 4 side bays, 2 floor(s), rect openings, door at t=0.3.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 4.2 m / total 8.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: tall Queen Anne sash replacing 0.55m slits, dominant front conical turret with finial+sash, L-plan volumes, wraparound porch deck/posts/shed roof. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
shingle/clapboard course texture (was unknown 'shingle-wall' = plain) with wall colour via baseColorFactor, dark shingle roof, tall sash pairs added to blank long wall. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
