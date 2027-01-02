---
nrhp_ref: '99000868'
name: Yopps Meeting House
state: north-carolina
county: onslow
city: Sneads Ferry
address: NC 172, jct. with Sneads Ferry Rd.
gers_id: e645a422-d2c5-417a-ad5c-cc967ed60523
overture_version: 2
status: held
held_reason: identity_held borderline 27.6/25.3m accepted on name+size convergence
lon: -77.404080125
lat: 34.558833899999996
eave_height_m: 3.7
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000868.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000868.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000868
sculpt: sculpt.py
anchor:
  lon: -77.404080125
  lat: 34.558833899999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000001f1730dc5953c066a3737e8a4741401184d0e6dd5953c019de510889474140711c78b5dc5953c003c2983e854741402b172affda5953c05087bab486474140001f1730dc5953c066a3737e8a474140
  bbox:
  - -77.4041688
  - 34.5587538
  - -77.4039915
  - 34.558914
publishable: false
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: identity_held borderline 27.6/25.3m accepted on name+size convergence
  sculptor_agent: 8fbb0c44-13e6-4248-b549-72bc8d9f96ff ncD2
  judge_agent: 9a8ff4e0-6d29-4971-95e7-76c0ebfe3479 J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000868 — Yopps Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Cache-shared NPS PDFs are not-digitized placeholders. Substitute: NC HPO nomination ON0586 Section 7 text read via web extract (c.1890, one-story rectangular frame, steep gable-front, white weatherboarding, corner boards with Greek Revival caps, curvilinear verge boards, metal roof, lightwood-post foundation; east front twin entrances with triangular louvered transoms and diamond attic vent; 6/6 sash sides; rear twin doors flanking pulpit window; interior ~30x44 ft). No photos viewed; side window count inferred (4 per side). Substitute: https://files.nc.gov/ncdcr/nr/ON0586.pdf

## Match decision

Sole candidate, named 'Yopps Church' in Overture, score 27.6, dist 25.3 m, area 156.4 m2, no runner-up. Borderline: score <34 and dist marginally over 25 m, but exact-name + documented 30x44 ft interior vs 10.8x14.4 m footprint + sole candidate makes identity defensible. Flagged identity_held for judge/coordinator.
Anchor = footprint ring vertex-mean (-77.404080125, 34.558833899999996), never the NRHP point
(-77.40401800499995, 34.558535463000055).

## Model / stages / palette / heights

1. Massing: 14.4x10.8 m block (u at -62 deg toward SE front gable), steep gable roof, post-foundation plinth.
2. Openings: twin front doors + diamond vent, 6/6 sash sides, rear twin doors + pulpit window.
3. Refinement: corner boards, fascia band, transom blocks, concrete steps front/rear.

Eave 3.7m, ridge 6.9m inferred from one-story steep gable-front form over 10.8m width; Overture height 3.87m not used as total. Palette wall [0.94, 0.93, 0.89, 1], roof [0.62, 0.65, 0.66, 1], accent [0.2, 0.24, 0.26, 1]
(inferred where noted above). Gaps/inference flagged in held_reason and above; unseen
elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review - 99000868 Yopps Meeting House

Scores: 4/4/3/4/3 = 3.6
Verdict: PASS
Largest discrepancy: diamond attic vent is a circular disc and triangular louvered transoms are rectangular blocks; footprint width exceeds documented interior width
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category <3, footprint>=3.

## Critique
Massing: one-storey steep gable-front meeting house on post-foundation plinth, correct proportions/orientation. Openings: twin east entrances, rear twin doors flanking pulpit window, regular 6/6-scale side sash (4/side inferred) - documented pattern faithfully kept. Features: corner boards, fascia/verge line, steps present; curvilinear verge boards and Greek Revival caps simplified, vent/transom shapes wrong in detail (see largest discrepancy). Materials: white weatherboarding and light metal roof as documented. Footprint/identity: sole candidate named 'Yopps Church' - name+size convergence overcomes borderline 27.6/25.3m score; 10.8m width vs ~30ft interior makes footprint somewhat too-big, fit 3.

## Regression / detail check
Stage-3 candidate judged as-is (rounds stage-1/2/3 present; no prior judge round, so no inter-round regression to score). Window/opening regularity checked in sculpt.py and render: bays are evenly spaced with no irregular overlapping shapes except where noted above. Silhouette details checked against text: chimneys, dormers, porch/portico, steeple/spire/cross, signage (none documented/modelled) and ornament as noted above; no statue-vs-spire confusion. Rendered candidate.gltf with pipeline/render_gltf_png.py and viewed it; diagonal wall triangulation/bowtie window shading in that renderer was not counted against the model where sculpt.py shows regular openings.

## Evidence quality
Full HPO Section 7 text (ON0586) via README/docstring; NPS placeholders, no photos viewed - text-only judging. NPS nomination PDFs were not-digitized placeholders per README; substitute HPO/summary text in README + sculpt.py docstring was the evidence base. No Mapillary used.

## Independence
Independent judge J2: did not sculpt this building, did not edit sculpt.py or README.md. Local only, no GitHub.
