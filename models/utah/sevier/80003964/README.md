---
nrhp_ref: 80003964
name: Redmond Hotel
state: utah
county: sevier
city: Redmond
address: 15 E. Main St.
gers_id: 1ef7ce16-effe-4247-87ef-96bbc8c26b5a
overture_version: 2
status: held
lon: -111.86418666666667
lat: 39.006275975
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003964.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003964.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003964
anchor:
  lon: -111.86418666666667
  lat: 39.006275975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b3c00de750f75bc0c0eac891ce804340fa8678da50f75bc0b6903644cb804340376046674ff75bc0038aa251cb804340ef82d2614ff75bc063c625d8c98043404f6331a04df75bc06ffe15e8c9804340557f29a84df75bc0fd6a0e10cc804340265a4d324df75bc0e5284014cc8043409dd266414df75bc06ce6351bd08043406d6237224ef75bc0302aa913d0804340a81ec4294ef75bc0ca726d03d2804340ae3484be4ff75bc0e8b92af5d1804340f5faeeb14ff75bc04fa5b09cce804340b3c00de750f75bc0c0eac891ce804340
  bbox:
  - -111.8643129
  - 39.0061598
  - -111.8640867
  - 39.0064091
publishable: false
quality:
  verdict: HELD
  score: 2.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 80003964 — Redmond Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

Two-story hotel evolved from c.1879 single-story stone T-plan dwelling: c.1904 adobe second story + hipped north wing + two-story front (south) portico with gabled pediment, turned balusters, Tuscan columns; western shed porch, eastern frame shiplap extensions c.1920, end chimneys. NPS Text Sec.7 + Photos viewed.

## Match decision

Nearest 11.1m (score 28.9), 372.7m2 irregular 19.6x27.6m trace east of town hall on Main St; size/irregular additions converge. Assumptive, identity held.
Anchor = footprint ring vertex-mean (-111.86418666666667, 39.006275975), never the NRHP point [-111.86410859799997, 39.006061260000024].
Footprint 372.7 m2, dist 11.1 m, score 28.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stucco palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.2 m. Eave 6.6m, hip ridge 9.2 from front photo; Overture ML 4.4 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): two-story portico rebuilt full-width: decks, Tuscan columns both tiers, balcony railing on front and sides, pedimented gable over centre; stone ground floor vs adobe upper, frame east extension lowered/lightened, end chimneys seated on ridge. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 2/2/2/3/2 = 2.20 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 80003964 Redmond Hotel

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: The two-story front portico with gabled pediment, Tuscan columns, turned balusters and balcony railing is reduced to thin floating slabs on sticks with no pediment or railing, while the eastern extensions form a huge blank mass that dominates the irregular footprint.
footprintProblem: merged

## Fix instructions
1. Rebuild south portico: full-width two-tier porch, pedimented gable over the center, columns at both levels, balcony deck with railing/balusters.
2. Subordinate the eastern frame shiplap extensions and western shed porch; check whether the 372.7 m2 irregular outline merges later/non-historic mass and trim the model to the documented hotel volumes.
3. Regularize facade openings (three bays, centered door, paired upper windows) and end chimneys.
4. Differentiate stone ground floor / adobe second story / frame extensions in material.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 2/2/2/3/2 = 2.20
Verdict: HELD
Largest discrepancy: Two-story portico is still small/thin at one end with pediment and balcony railing barely legible, while blank eastern extensions dominate the irregular merged footprint.
footprintProblem: merged
Regression check: Portico decks/columns added over stage 3 and chimneys seated; regression: extension mass remains blank and openings sparse/irregular. Detail: Tuscan columns/balusters not legible at render scale.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
