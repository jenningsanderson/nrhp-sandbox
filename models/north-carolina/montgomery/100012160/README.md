---
nrhp_ref: '100012160'
name: Lane's Chapel Methodist Church and Cemetery
state: north-carolina
county: montgomery
city: New London (Eldorado Township)
address: 144 Lane's Chapel Road
gers_id: 3fb0097b-dd11-4320-b91c-114758a33420
overture_version: 4
status: finished
held_reason: null
lon: -80.1084831
lat: 35.4797825
eave_height_m: 4.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012160
sculpt: sculpt.py
anchor:
  lon: -80.1084831
  lat: 35.4797825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bb7372d0ef0654c0e175a2c96abd41406786e86bf10654c046aba45f6cbd4140dde1c0f5f20654c08f3b003d68bd414031cf4a5af10654c02b06fea666bd4140bb7372d0ef0654c0e175a2c96abd4140
  bbox:
  - -80.1085791
  - 35.4796952
  - -80.1083871
  - 35.4798698
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: acf7dc7d-ab04-419a-8bf0-6a58a346a142 ncC
  judge_agent: 9a8ff4e0-6d29-4971-95e7-76c0ebfe3479 J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012160 — Lane's Chapel Methodist Church and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS cache-shared files are 1965-byte PNG placeholders (not PDFs); substitute NC HPO nomination MG0569 Section 7 read in full via web, photos captioned but not viewed. Late-19th-c. single-story frame country church 31ft wide x 50ft deep, front-gable 5-V metal roof, shallow boxed eaves, ca.1965 running-bond brick veneer, two double-leaf front entrances near centre of NE facade each with 2 brick steps/granite sill, four 12/12 sash each side, two rear, louvered vents in both gable peaks, brick stove flue near rear on SE side, 14ft interior ceiling. Cemetery/picnic shelter/privies not modelled (matched church only).

## Match decision

Chosen GERS `3fb0097b-dd11-4320-b91c-114758a33420` v4, score 90.0, dist 0.0 m,
area 170.3 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint dist 0.0m area 170.3m2 sole candidate; footprint 10.4x16.3m vs documented 9.45x15.24m, slightly large (ML footprint), identity strong.
Anchor = footprint ring vertex-mean (-80.1084831, 35.4797825), never the NRHP point
(-80.10845999999998, 35.47979900000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.3×10.4 m block on footprint axes (u at 58.6°), roof massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, chimneys/porch/portico/steps as documented or flagged inference; ornament simplified.

Eave 4.8m ridge 7.4m from 14ft (4.27m) ceiling + front-gable pitch over 9.45m width; no Overture height. Gaps/inference flagged in held_reason and above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review - 100012160 Lane's Chapel Methodist Church and Cemetery

Scores: 4/4/4/4/3 = 3.8
Verdict: PASS
Largest discrepancy: footprint/model 10.4x16.3m is larger than documented 31x50ft (9.45x15.24m) church
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category <3, footprint>=3.

## Critique
Massing: single-storey front-gable (NE) form, eave/ridge from 14ft ceiling, correct. Openings: twin double-leaf front doors, four sash per side, two rear, gable vents both ends - all as documented, regular rhythm. Features: brick stove flue near rear SE side, front steps, boxed-eave band present; cemetery/shelter correctly omitted. Materials: ca.1965 brick veneer and light metal 5-V roof correctly coloured. Footprint/identity: sole candidate, point-in-footprint, score 90 - identity strong; only defect is ML footprint ~10% oversize in each dimension vs documented plan, hence fit 3/too-big but not identity doubt.

## Regression / detail check
Stage-3 candidate judged as-is (rounds stage-1/2/3 present; no prior judge round, so no inter-round regression to score). Window/opening regularity checked in sculpt.py and render: bays are evenly spaced with no irregular overlapping shapes except where noted above. Silhouette details checked against text: chimneys, dormers, porch/portico, steeple/spire/cross, signage (none documented/modelled) and ornament as noted above; no statue-vs-spire confusion. Rendered candidate.gltf with pipeline/render_gltf_png.py and viewed it; diagonal wall triangulation/bowtie window shading in that renderer was not counted against the model where sculpt.py shows regular openings.

## Evidence quality
Full HPO Section 7 text (MG0569) via README/docstring; NPS placeholders, photos captioned not viewed - text-only judging, but dimensions/counts explicit. NPS nomination PDFs were not-digitized placeholders per README; substitute HPO/summary text in README + sculpt.py docstring was the evidence base. No Mapillary used.

## Independence
Independent judge J2: did not sculpt this building, did not edit sculpt.py or README.md. Local only, no GitHub.
