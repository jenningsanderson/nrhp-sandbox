---
nrhp_ref: '72000923'
name: Boggan-Hammond House and Alexander Little Wing
state: north-carolina
county: anson
city: Wadesboro
address: 210 Wade St.
gers_id: ca2979ce-b908-4f8e-989f-acbc15e935c5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held assumptive <=25m score 32.7<34 merged two-house
  footprint
lon: -80.08070312222223
lat: 34.965248188888886
eave_height_m: 6.3
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000923.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000923.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000923
sculpt: sculpt.py
anchor:
  lon: -80.08070312222223
  lat: 34.965248188888886
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000a4833f0d290554c07b01ac448f7b4140851ca55c2b0554c0343b41518f7b41404f7c105d2b0554c0b76114048f7b4140900cdefc2b0554c00a606f078f7b414078ca0f012c0554c0ee388fd48c7b4140b4ce53782b0554c02ffa0ad28c7b41407f2ebf782b0554c0051f39888c7b4140cce20f502b0554c0051f39888c7b4140f661bd512b0554c0f49fda858b7b414062d630e8290554c04da3247f8b7b414002b7eee6290554c0c4d3861e8c7b41409703988d290554c02f14b01d8c7b4140cda32c8d290554c01d33f55f8c7b4140cd02ed0e290554c0f4b3475e8c7b414003a3810e290554c05f5095a58c7b4140b0ecdd7a280554c0a01111a38c7b41405cee8277280554c040e9faf48e7b414021ea3e00290554c06968a8f68e7b4140a4833f0d290554c07b01ac448f7b4140
  bbox:
  - -80.0808108
  - 34.9651946
  - -80.0805949
  - 34.9653112
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues; identity_held assumptive <=25m score 32.7<34 merged two-house
    footprint
  sculptor_agent: acf7dc7d-ab04-419a-8bf0-6a58a346a142 ncC
  judge_agent: 9a8ff4e0-6d29-4971-95e7-76c0ebfe3479 J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000923 — Boggan-Hammond House and Alexander Little Wing

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS cache-shared Text/Photos identical 22151-byte placeholders; substitute NC HPO nomination AN0001 Section 7 + Wadesboro Downtown district text read via web, no photos viewed. Two separated frame houses: Boggan-Hammond ca.1787 one-story Federal, 3 bays wide x 2 deep, steep wood-shingle gable, two exterior end brick chimneys (Flemish, fieldstone bases, shouldered), high brick foundation, beaded weatherboard/corner boards, boxed eaves molded cornice, centre 6-panel door, 9/9 sash, one-bay gable entry porch tapered posts; Alexander Little Wing ca.1839 two-story late Federal 3x2 bays, side-hall, gable roof, weatherboard, west exterior stuccoed brick chimney, east-bay door with 3-pane transom, 9/9 sash both levels, faces north on Wade St, Boggan later moved behind it with garden between. Single chosen footprint is complex/merged-looking; model places Little Wing as east 2-story volume and Boggan as west 1-story volume within footprint - arrangement inside footprint is inference, flagged.

## Match decision

Chosen GERS `ca2979ce-b908-4f8e-989f-acbc15e935c5` v4, score 32.7, dist 7.3 m,
area 204.1 m², sources OpenStreetMap, Microsoft ML Buildings. score 32.7 (<34) nearest 7.3m <=25m at 210 Wade St, margin 13.7 over next (19.0/21.0m/231.4m2 rotated, rejected as not Wade-aligned house pair), area 204.1m2 complex 19.6x12.9m footprint; identity_held assumptive road match and complex two-house footprint, second house may be partly outside/merged in footprint.
Anchor = footprint ring vertex-mean (-80.08070312222223, 34.965248188888886), never the NRHP point
(-80.08061963199998, 34.96515412000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.6×12.9 m block on footprint axes (u at -0.6°), roof massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: cornice/bands, chimneys/porch/portico/steps as documented or flagged inference; ornament simplified.

Little Wing eave 6.3m ridge 8.5m (2 stories); Boggan eave 3.5m ridge 6.0m in model; Overture height 4.07m is between the two and not used as total. Gaps/inference flagged in held_reason and above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review - 72000923 Boggan-Hammond House and Alexander Little Wing

Scores: 2/3/3/3/2 = 2.6
Verdict: HELD
Largest discrepancy: two separated houses (Little Wing fronting Wade St, Boggan-Hammond behind it with garden between) are modelled side-by-side east-west as two ~11m-deep volumes filling one stepped footprint
footprintProblem: one-of-several

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category <3, footprint>=3.

## Critique
Massing: 2-storey Little Wing vs 1-storey Boggan heights correct in isolation, but arrangement, separation and plan proportions are wrong - each volume is far deeper (10.5-11.8m) than a 3x2-bay house and both fronts face north in a row. Openings: 3-bay fronts, east-bay Little door, centre Boggan door, 9/9-scale sash regular; side loop adds an upper window to 1-storey Boggan's gable end and side counts are assumed. Features: three chimneys (Little west, Boggan both ends) and Boggan porch present, but porch is a flat shed not one-bay gable entry porch, no high brick foundation/shouldered chimney detail. Materials: weatherboard both houses plausible, colours assumed. Footprint/identity: score 32.7/7.3m assumptive match to a single complex 204m2 footprint for two buildings; stepped outline not followed, second house may lie partly outside - one-of-several, fit poor.

## Regression / detail check
Stage-3 candidate judged as-is (rounds stage-1/2/3 present; no prior judge round, so no inter-round regression to score). Window/opening regularity checked in sculpt.py and render: bays are evenly spaced with no irregular overlapping shapes except where noted above. Silhouette details checked against text: chimneys, dormers, porch/portico, steeple/spire/cross, signage (none documented/modelled) and ornament as noted above; no statue-vs-spire confusion. Rendered candidate.gltf with pipeline/render_gltf_png.py and viewed it; diagonal wall triangulation/bowtie window shading in that renderer was not counted against the model where sculpt.py shows regular openings.

## Evidence quality
HPO Section 7 (AN0001) + district text via README/docstring; NPS placeholders, no photos viewed - text-only judging; arrangement evidence contradicts model layout. NPS nomination PDFs were not-digitized placeholders per README; substitute HPO/summary text in README + sculpt.py docstring was the evidence base. No Mapillary used.

## Independence
Independent judge J2: did not sculpt this building, did not edit sculpt.py or README.md. Local only, no GitHub.
