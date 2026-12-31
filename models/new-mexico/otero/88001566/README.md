---
nrhp_ref: '88001566'
name: Central Receiving Building
state: new-mexico
county: otero
city: Alamogordo
address: 1900 N. White Sands Blvd., NMSVH
gers_id: 57acbef6-a66e-49c9-9458-a57c76dd46b1
overture_version: 2
status: finished
held_reason: null
lon: -105.95856415
lat: 32.91437064
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001566.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001566.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001566
sculpt: sculpt.py
anchor:
  lon: -105.95856415
  lat: 32.91437064
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008b9b64f5587d5ac0a50d2cec0e754040bf1b1c365b7d5ac0fe1076e50e7540403161342b5b7d5ac02d2a3d2e05754040fce07cea587d5ac0d426f33405754040c740e8ea587d5ac039ec63aa057540408bcc1253587d5ac0f72ae8ac057540407fab2b55587d5ac0202e94a707754040857f6ced587d5ac0f6aee6a507754040cd5ce0f2587d5ac01d7810960c754040c7889f5a587d5ac047f7bd970c75404085c7235d587d5ac070fa69920e754040c13bf9f4587d5ac0467bbc900e7540408b9b64f5587d5ac0a50d2cec0e754040
  bbox:
  - -105.9586921
  - 32.9142206
  - -105.9585159
  - 32.9145179
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 76acdba3-0ad3-4983-9a52-59cf53922a9c
  judge_agent: 5c222d02-523e-44a0-a3c8-417fc0dd2d00
  fix_agent: null
  rejudge_agent: 6d752bf3-eb02-4ed1-b815-f60363a4fee3
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001566 — Central Receiving Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1938 one-story Decorative Brick (orig. swimming pool), French hipped roof, soffitted overhang, metal casements 4/9-lite, brick quoins, buff terra-cotta continuous lintel/base/drip, entry pitched roof on four brick columns, fanlite door. Photo west/north viewed.
Nomination availability: Text cached PDF read/viewed; Photos cached PDF read/viewed.

## Match decision

Chosen GERS `57acbef6-a66e-49c9-9458-a57c76dd46b1` v2, score 31.2, dist 8.8 m,
area 461.0 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name 'Instructional Resource Center'.
nearest 8.8m (score 31.2), now 'Instructional Resource Center'; 461m2/16.5x32.9m fits nomination 50x100ft boundary; assumptive campus identity.
Anchor = footprint ring vertex-mean (-105.95856415, 32.91437064), never the NRHP point
(-105.95846305699996, 32.91436666100003).
Footprint problem: renamed; identity assumptive nearest on campus.

## Model / stages / palette / heights

1. Massing: footprint-rooted 30×15 m main block on footprint axes
   (u at 90°, front at +v, centre offset 1.4,-3.8), roof hip, plus documented wings/towers where present.
2. Openings/features: 7 front bays, 3 side bays, 1 floor(s), rect openings, door at t=0.5.
3. Refinement: parapet/bands, porch/balcony/canopy, chimneys, signs/crosses as documented; lettering not modelled.

Heights eave 4.8 m / total 7.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were used where digitized, gaps flagged where not.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 fix round

Addressed the independent judge's largest discrepancy and systemic issues: entry moved to west end as arched pitched porch on four brick columns, footprint-centred, dark casements, terra-cotta base/lintel/drip bands, quoins, fuller hip roof. No invented party-wall/rear window rows; signs/panels/awnings as proper geometry; realistic dark opening colours. Regression-checked against stage 3. No new judge scores claimed; re-judge pending.

## Stage 6 fix round
porch given fascia/entablature + arched openings between brick columns (roof no longer slab), red brick/French tile via baseColorFactor+brick texture. Candidate = `rounds/stage-6.gltf`. No new judge scores claimed; re-judge pending.
