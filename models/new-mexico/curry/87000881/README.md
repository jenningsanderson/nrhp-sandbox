---
nrhp_ref: '87000881'
name: Curry County Courthouse
state: new-mexico
county: curry
city: Clovis
address: 700 blk. of Main St.
gers_id: 95d8abe4-7381-4ab6-8061-1648c2afb01e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -103.20585592105263
lat: 34.405138921052625
eave_height_m: 11.0
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000881.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000881.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000881
sculpt: sculpt.py
anchor:
  lon: -103.20585592105263
  lat: 34.405138921052625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000ae6d403a2bcd59c04a534ec5d7334140f89edb9527cd59c038166fbfd7334140a4a0809227cd59c0b85274c9dd3341408742ba8e27cd59c0a3cfa2d2e3334140b4722f302bcd59c0b50c82d8e33341403d111f332bcd59c04c0c1357df334140197dbbdb2bcd59c0e1cbe957df33414084bde4da2bcd59c004b63984e0334140e745370c30cd59c0abb2ef8ae03341403b44920f30cd59c066bcadf4da3341408d3cb59f31cd59c025fb31f7da33414016dba4a231cd59c0ecf42801d6334140231631ec30cd59c057355200d63341404c95deed30cd59c011a96917d33341403c5002f62ccd59c06aacb310d33341408a3265f12ccd59c0018173ebda33414037db81df2bcd59c0d701c6e9da334140a21babde2bcd59c0774f79cfdc3341405b6fe5362bcd59c0e28fa2cedc334140ae6d403a2bcd59c04a534ec5d7334140
  bbox:
  - -103.2061545
  - 34.4048787
  - -103.2055394
  - 34.4053908
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fea427d9-b94a-4beb-a8ca-85e2497a4d75
  judge_agent: 61726d9a-05f9-49db-a9e5-48cff4cddc9d
  fix_agent: bc91fb1e-81a6-40a9-ac05-c23f8ebab0a1
  rejudge_agent: be8fec9c-48ee-4fac-8834-d463b0bc1642
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000881 — Curry County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (re-judged HELD), `stage-6.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-6 fix complete, awaiting independent re-judge. No stage-6 scores or verdict claimed.

## Evidence (Section 7 read; photos viewed)

1936 Art Deco courthouse, three-and-a-half stories, cruciform plan, blond brick and cast concrete, flat roof, geometric cast-concrete cornice, symmetrical east facade, recessed third-story jail, paired 1/1 windows, broad entry stairs, fluted pilasters, Zia-form spandrels on north/south wings and northwest chimney; 1954 two-story addition behind.

Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed. Mapillary not used for this model.

## Match decision

candidate 0: GERS `95d8abe4-7381-4ab6-8061-1648c2afb01e` v2, score 114.5, dist 0.0 m, area 1973.7 m², Overture name 'Curry County Court House', sources OpenStreetMap, Microsoft ML Buildings.

Named Curry County Court House, score 114.5, point-in-footprint. Footprint includes later addition, modelled lower and flagged.

Anchor = primary footprint ring vertex-mean (-103.20585592105263, 34.405138921052625), never the NRHP point
(-103.20579659599997, 34.40523497000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit masses on u axis at 0° from east,
   roof/tower forms per nomination.
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: parapets/cornices, porches/marquees/sign slabs, chimneys,
   columns, steps and other documented features; lettering not modelled.

Heights eave 11.0 m / total 14.2 m from nomination form,
documented dimensions where given, and photo proportion.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Three-and-a-half-storey cruciform Art Deco courthouse reads as squat sloped-roof mass; symmetrical facade, pilasters, Zia spandrels, entry stairs absent.

Stage-5 changes: central projecting east bay with paired windows, entry doors and broad stairs; Zia spandrel panels as circle-and-ray geometry; segmented flat caps with geometric cornice/parapet and dentils; recessed third-storey windows; blond brick/cast concrete. FOOTPRINTS/anchor/GERS unchanged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); added detail is signage/ornament/portico/parapet geometry and corrected roof form and materials colour per nomination/photos; wall material carries an explicit baseColorFactor (texture removed) so the colour reads in texture-blind renderers. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Addressing the stage-5 re-judge largest discrepancy: Courthouse verticality and cruciform hierarchy strengthened within the merged footprint: central bay raised with stepped Deco crown, full-height fluted pilasters projected, Zia spandrels rebuilt large (disc with long rays) on east, north and south faces, broad entry stairs widened, cornice dentils enlarged, 1954 addition differentiated by a lower cornice break. Merged footprint caps footprint fit. FOOTPRINTS/anchor/GERS unchanged; signature detail modelled at render scale, not token slabs; every material carries an explicit evidence-colour `baseColorFactor` (texture removed). Regression check vs stage 5: regular opening/bay rhythm retained or regularised; no irregular overlapping openings added. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Gaps / footprint problems

Footprint problem: merged 1954 addition in footprint. Addition/historic boundary follows footprint shape and nomination text; Zia relief simplified.

## Judge reviews

None yet — awaiting independent judge.
