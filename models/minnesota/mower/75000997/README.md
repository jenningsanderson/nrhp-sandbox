---
nrhp_ref: '75000997'
name: Exchange State Bank
state: minnesota
county: mower
city: Grand Meadow
address: NW corner of Main and 1st Sts.
gers_id: bcf9b73d-63b8-462e-af63-6be6607a059b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -92.57146803333335
lat: 43.70617636666666
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000997.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000997.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000997
sculpt: sculpt.py
anchor:
  lon: -92.57146803333335
  lat: 43.70617636666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000014419c87932457c0049f307260da4540b6413745912457c0fe99417c60da4540033ba352912457c0b4bbf6bb66da454008aaebf5932457c0904138b066da45401fecb9f1932457c032b500c864da4540797cd690932457c05b34aec964da454014419c87932457c0049f307260da4540
  bbox:
  - -92.5715308
  - 43.7060683
  - -92.5713666
  - 43.7062602
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000997 — Exchange State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1910 Purcell & Elmslie Exchange State Bank: simple cubic mass, unconventional lack of visible corner supports, banking floor large windows (partially opaque south), unbroken row of second-story windows above, red-brown unglazed terracotta floral ornaments and polychrome mosaic framing sign over main east entrance (ornate cartouche photographed), north addition after north wall removed. Photo 1 is cartouche detail.

## Match decision

identity_held assumptive: nearest candidate score28.5 dist11.5m area247m2 on NW corner Main/1st; named Grand Meadow Public Library candidate (27.5, south) explicitly rejected as library; east candidates rejected across Main St. Footprint likely includes north addition, modelled as cubic bank block within it.
Chosen GERS `bcf9b73d-63b8-462e-af63-6be6607a059b` v4, score 28.5, dist 11.5 m, area 247.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-92.57146803333335, 43.70617636666666), never the NRHP point [-92.57123884099997, 43.706023609000056].
Frame 21.09×12.96 m at 270.7°, front at +v, centre offset (1.37, 1.54).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) per nomination form/roof (see sculpt.py Stage 1).
2. Openings/features: bay rhythm, doors/windows per Section 7/photos (Stage 2).
3. Refinement: bands/cornices, porch/tower/chimneys/signage bands as documented (Stage 3); lettering not modelled.

Heights eave 7.4 m / total 8.2 m from nomination dimensions/storeys and photo proportion.
Palette wall [0.62, 0.42, 0.32, 1], roof [0.25, 0.24, 0.23, 1], accent [0.45, 0.25, 0.18, 1], texture brick.
Gaps/inference flagged in Match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 75000997 Exchange State Bank

Scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: assumptive identity: chosen footprint (score 28.5, 11.5 m) likely includes the north addition and is unverified; ornate terracotta cartouche reduced to a disc panel
footprintProblem: unsure-match

Independent judge (mn18j, not the sculptor): nomination Section 7 text and Photos PDF from cache-mn18 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the building README match record. Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Text: Purcell & Elmslie cubic bank, large banking-floor windows, unbroken second-story window row, red-brown terracotta floral ornament and mosaic sign cartouche over east entrance; photo is cartouche detail only. Model cubic mass, large lower windows, upper row and brown palette are plausible, but entrance/cartouche/ornament — the identity feature — is barely modelled and footprint identity remains held.

Regression/detail check: Upper windows regular as documented; no invented roof features. Silhouette is a plain cube, which fits text, but signage/cartouche detail fails the detail check.
