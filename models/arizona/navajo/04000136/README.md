---
nrhp_ref: '04000136'
name: Palmer, Jordan, House
state: arizona
county: navajo
city: Taylor
address: 101 S. Main St.
gers_id: 85467d5e-1577-4472-9eeb-b11d8ac2c608
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive: 2nd candidate chosen by square-plan/size
  convergence'
lon: -110.09080925
lat: 34.46333395
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000136
sculpt: sculpt.py
anchor:
  lon: -110.09080925
  lat: 34.46333395
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000043c9e4d4ce855bc06626625b503b4140fa8678dad0855bc09bafed48503b41400cad4eced0855bc0fc3960b24c3b414055efbac8ce855bc0c7b0d4c44c3b414043c9e4d4ce855bc06626625b503b4140
  bbox:
  - -110.0908724
  - 34.4632781
  - -110.0907461
  - 34.4633898
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity assumptive: 2nd candidate chosen by square-plan/size
    convergence'
  sculptor_agent: 11c365ba-1f7f-4cbf-bf99-28ca97ec883d
  judge_agent: 430f5dde-e041-4890-8faf-dc41155646cd
  fix_agent: 3b9ab810-c5b4-476a-8c49-27e2371aa3dc
  rejudge_agent: 1c6b8797-6d88-43b8-a0fe-fe0905cdfedf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000136 — Palmer, Jordan, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing the judge's largest discrepancy; awaiting independent re-judge. No new scores claimed.

## Evidence

One-story Neoclassical cast-stone rusticated-block house 33x35ft incl. porch, recessed NW corner porch on 3 classical columns, medium hip roof, gablet dormer-ventilators, bellcast eaves, 2/2 windows. Photo 1 viewed.

## Match decision

Chosen GERS `85467d5e-1577-4472-9eeb-b11d8ac2c608` v2, score 27.5, dist 12.5 m,
area 137.2 m², sources OpenStreetMap, Microsoft ML Buildings. Nearest candidate rejected: 16.3x9.9m elongated, h3.0. Chosen 2nd candidate score27.5 dist12.5m area137.2, 11.6x12.3m near-square, h4.9, fits 33x35ft+porch and hip height; identity_held.
Anchor = footprint ring vertex-mean (-110.09080925, 34.46333395), never the NRHP point
(-110.09100610599995, 34.46327323400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.6×12.3 m frame (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/sign bands as documented; lettering not modelled.
5. Fix round (stage-5): recessed NW porch rebuilt as an open corner: deck, dark recessed back panels, three classical columns with capitals at the wall line and a porch roof under the eave; porch-zone window removed, gablet dormer-ventilators enlarged. Regression check: no added complexity without evidence; openings verified on modelled walls.

Heights eave 3.6 m / total 6.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 04000136 Palmer, Jordan, House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7 / description and Photos PDF page 1 from cache-az1-3 (100012635: not digitized, README web summary only), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py and README match decision. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Note: render tool ignores wall texture, so materials scored from sculpt.py WALL/TEXTURE values. Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: recessed corner front porch on classical columns — the house's identity feature — is not legible: columns sit inside the wall line with no porch roof/opening
footprintProblem: wrong-building

## Critique
Near-square one-story cast-stone block with medium hip roof and regular 2/2-type windows matches the 33x35 ft description in outline, but the hip roof is oversized/high, gablet dormer-ventilators are token-sized, and the recessed NW porch is effectively absent in the render. Match is a second candidate chosen over the nearer elongated footprint, so identity is unverified and footprint fit cannot score above 2.

## Regression / detail check
Windows regular; silhouette hip correct, bellcast eaves and porch silhouette missing; no chimney/signage expected.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model). Evidence: BRIEF.md judge/fix brief, prior JUDGE.md, README evidence/match/fix round, nomination Text/Photos from cache-az1-3 (100012635 not digitized), stage-5 (= candidate.gltf, hash-verified) and stage-3 renders via pipeline/render_gltf_png.py. Scores massing/roof, openings/bays, features, materials/color, footprint fit (0-5); pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: identity unverified: second candidate chosen over nearer elongated footprint; recessed NW porch/columns are on the far corner and not legible in render under the oversized hip roof
footprintProblem: wrong-building

### Critique
Near-square cast-stone block, hip roof and regular windows match 33x35 ft description; porch rebuild and larger gablet ventilators claimed in code but weakly visible.

### Regression / detail check
No regression vs stage-3; window regularity kept, silhouette hip still high, dormer-ventilators token-sized, no signage/chimney issue.
