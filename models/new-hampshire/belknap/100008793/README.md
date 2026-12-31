---
nrhp_ref: 100008793
name: Gilman, Dudley, Homestead
state: new-hampshire
county: belknap
city: Belmont
address: 60 Mile Hill Rd.
gers_id: 6e618755-29ee-4e47-9f3c-bdc4d0b64c6a
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity_held (belknap-0): house-vs-barn identity in NRHP polygon
  unverified (JUDGE)'
lon: -71.47208165
lat: 43.50745464
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008793.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008793.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008793
sculpt: sculpt.py
anchor:
  lon: -71.47208165
  lat: 43.50745464
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a8e15b5837de51c0ac545051f5c04540a25236f636de51c089b2b794f3c04540efbb332438de51c072b8a008f3c045405be8ef4a37de51c07ae3a430efc0454003a95ec834de51c0734e475bf0c04540c188224935de51c0aeeaf6a3f2c045408c5e57dd34de51c090d14bd6f2c045400e09298936de51c0274ae768fac0454019c8b3cb37de51c01555bfd2f9c04540a8401cda36de51c05fb7088cf5c04540a8e15b5837de51c0ac545051f5c04540
  bbox:
  - -71.4721766
  - 43.5072995
  - -71.4719716
  - 43.5076419
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity_held (belknap-0): house-vs-barn identity
    in NRHP polygon unverified (JUDGE)'
  sculptor_agent: 60b01c62-c3a4-4a2a-ac1c-e7b61e9916c2
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008793 — Gilman, Dudley, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence

Not digitized at NPS (placeholder PNG). Web evidence (NH DHR via targetednews/linpub): built 1780s/c.1785 by Dudley Gilman, 2.5-story clapboarded farmhouse with ell, two rooms deep, center chimney, central stair hall, parlors either side front, long rear kitchen with cooking hearth; c.1800 barn separate contributing building (not modelled here). Fenestration inferred 5-bay Georgian/Federal farmhouse rhythm, flagged.

## Match decision

Assumptive polygon-overlap: both candidates inside NRHP polygon (score30, dist274/307m to locator point). Chose 6e618755 342.4m2 L/long outline = house+ell; rejected 8986c3f1 186.5m2 plain rectangle as the c.1800 barn. identity_held.
Chosen GERS `6e618755-29ee-4e47-9f3c-bdc4d0b64c6a` v4, score 30.0, dist 274.1 m,
area 342.4 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-71.472081650, 43.507454640), never the NRHP point
(-71.47548842387995, 43.50813240187024).

## Model / stages / heights

1. Massing rooted in footprint outline on u-axis at -78°.
2. Openings/features per evidence above; unseen elevations follow documented rhythm.
3. Refinement: bands/cornices, chimneys/cupola/porch/steps as documented; lettering not modelled.
5. Stage-5 fix (`rounds/stage-5.gltf` = candidate): main house moved to near-square east block (2.5-story, 5-bay front, two rooms deep), ell rebuilt as long narrow lower west strip so it no longer exceeds main house in width/bulk; brick center + ell chimneys (accent=brick, glass dark), stone foundation bands, entry pilasters/entablature. House-vs-barn identity still assumptive/unverified.

Heights eave 5.6 m / total 8.6 m from nomination form and
photo proportion. Gaps/inference flagged in match decision. Mapillary not used.

Web source: NH DHR announcement via https://targetednews.com/pr_disp.php?pr_id=8132320

## Judge reviews

# Judge review — 100008793 Gilman, Dudley, Homestead
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Verify house-vs-barn identity in polygon before refining; ell block is wider/longer than the 2.5-story main house.
footprintProblem: unsure-match
No digitized NPS evidence; web summary supports clapboard farmhouse, center chimney and ell only in outline.
Five-bay fenestration is explicitly inferred and rear/ell windows are generic regular sash with no documented rhythm.
Center chimney is white accent rather than brick and no entry surround, foundation or ell differentiation is shown.
Both candidates lie in NRHP polygon 274+ m from locator; choosing L outline over rectangular barn is assumptive, footprint 2.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Verify house-vs-barn identity in the NRHP polygon before further refinement.
footprintProblem: unsure-match
Main house is now the near-square two-room-deep block and ell is lower/narrower, with brick chimneys, stone foundation bands and entry surround; no regularity regression. Ell still dominates in length, fenestration is inferred, and both candidates remain 274+ m from the locator, so footprint fit stays 2. Improvement from prior mean 2.60.
