---
nrhp_ref: 90001847
name: Farwell School
state: new-hampshire
county: sullivan
city: Charlestown
address: NH 12A S of Hope Hill Cemetery
gers_id: 2df263ba-4bf3-4df9-a980-6fb72721dcf4
overture_version: 4
status: held
lon: -72.388165
lat: 43.3096012
eave_height_m: 6.5
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001847.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001847.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001847
sculpt: sculpt.py
anchor:
  lon: -72.388165
  lat: 43.3096012
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000000de4d9e5db1852c05b3bf6589fa745403a56ce83e01852c0f761180b9ea745400574ba87df1852c0c552c9a596a74540b51a12f7d81852c04126be7f98a74540def24707da1852c0aea9e27ca0a7454068f62fffd71852c06ca0af0fa1a7454009c0e4ebd71852c02b27eb81a0a74540b67f0aecd61852c02b830fcaa0a74540eb36a8fdd61852c007c1994ea1a745401c655820d51852c00c7ed1d4a1a74540753a90f5d41852c060de8893a0a74540f94f9209d31852c0e318c91ea1a74540a0bf756ad31852c0ca6e66f4a3a7454088c2c2a4d31852c029779fe3a3a745409f60b5e8d31852c03a387de2a5a74540162fbbccd51852c00bfc975aa5a745400ae0c1aad51852c00bba185ea4a7454062539dc4d61852c0d0a1670ea4a745408ca438a2d61852c0be22090ca3a74540a1ffd42edc1852c0d76a0f7ba1a745400de4d9e5db1852c05b3bf6589fa74540
  bbox:
  - -72.3887033
  - 43.3092849
  - -72.3878807
  - 43.3097499
publishable: false
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held (sullivan-4): merged school footprint; historic
  east block modelled inside it, later block correctly not absorbed, footprint fit
  2 (JUDGE)'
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
    noted, iteration continues; identity_held (sullivan-4): merged school footprint;
    historic east block modelled inside it, later block correctly not absorbed, footprint
    fit 2 (JUDGE)'
  sculptor_agent: 91b43ba4-17e2-4eb4-9131-0676409844f7
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001847 — Farwell School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; stage 4 was the judge gate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1890 Romanesque Revival two-room random-rubble stone school, symmetric rectangle shallow projecting pavilion, NE corner turret conical cap curved windows, rear/west 1926 stone bathroom addition T-plan, hipped asphalt roof deep eaves exposed rafters dark green, octagonal belfry over south classroom, large corbelled brick chimney behind turret, east facade: south third 3 tall windows granite surrounds, center pavilion 18in projection wide masonry arch recessed entry 4 granite steps, 2 panelled openings + inscribed stone, shingle gable paired round-headed windows, north elliptical stained glass, turret; north side turret+2 tall windows, south 4 tall, rear 2+2. Photos: interior + exterior front/turret viewed.

## Match decision

Chosen 2df263ba score36.5 dist3.5m but area1224.7m2 is a merged ML footprint (historic school east segment + large later school block west/southwest); modelled historic east block only within footprint, identity_held merged-footprint flag. No other candidate within 185m.
Anchor = footprint ring vertex-mean (-72.3881650, 43.3096012), never the NRHP point [-72.38800975599997, 43.30955704000007].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roofs per nomination dimensions, u at 0.0°.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: chimneys, bands, steps, dormers/porch/tower detail as documented; lettering not modelled.
5. Fix round (stage-5, awaiting re-judge): historic extent tightened within merged footprint (1926 rear addition pulled east/shrunk u2–8→u3–8; large later school block west/southwest not modelled or absorbed, footprint fit remains merged/held); warmer random-rubble stone, turret curved windows on three tangent planes, inscribed stone, round-headed pavilion gable windows, exposed-rafter brackets and granite string course.

Heights eave 6.5 m / total 14.0 m (one-story stone school eave/hip + belfry total from photo proportion). Unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.
6. Fix (stage-6, re-judge HELD 3.40): material correction — accent changed dark green -> brick so corbelled chimney (cap course added) reads brick, base band now granite trim, all glazing explicitly dark roof-mat (was inheriting green accent); dark-green rafter tone not separately modelled with 4-material palette. Merged school footprint remains: historic east block modelled inside it, later block not absorbed, footprint fit held honestly.

## Judge reviews

# Judge review — 90001847 Farwell School
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Verify historic block extent within the merged school footprint; later block must not be absorbed into the model footprint fit.
footprintProblem: merged

Romanesque stone school read is strong: NE turret with conical cap, projecting pavilion with wide masonry arch entry, tall arched windows, octagonal belfry and corbelled chimney.
East facade composition (three tall windows, pavilion, elliptical/disc window, turret) follows Section 7.
Stone wall colour is flat grey-brown; curved turret windows and inscribed stone/shingle gable detail simplified.
Footprint is merged with the large later school block; historic east segment only modelled, identity held.

## Re-judge after stage 5
Re-judge scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Merged school footprint remains; historic block is modelled inside it, and chimney/base render dark green rather than brick/stone.
footprintProblem: merged
Independent re-judge: tightened 1926 rear addition, warmer stone, turret tangent windows, inscribed stone, paired round-headed gable windows, rafter brackets and string course improve on stage 3 with regular tall-window rhythm.
Turret/pavilion/belfry composition is strong, but footprint fit stays below the pass bar because the outline merges the later school block.
Mean improves 3.00 -> 3.40; held on footprint fit.

## Re-judge after stage 6
Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Merged school footprint remains; historic east block is modelled inside it and the later block is correctly not absorbed, so footprint fit stays 2.
footprintProblem: merged
Independent re-judge: candidate==stage-6 verified; accent changed dark green->brick so corbelled chimney with cap course reads brick, base band granite trim, glazing explicitly dark — clear material fix vs stage 5/stage 3 green chimney/base.
Turret/pavilion/belfry, tall arched-window rhythm and inscribed stone retained, no silhouette or regularity regression. Mean improves 3.40->3.60 but HELD on footprint fit <3 despite pass-level mean.
