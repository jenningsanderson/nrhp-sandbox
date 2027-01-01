---
nrhp_ref: '100012518'
name: Henrietta Dismukes Hospital Nurses Home
state: west-virginia
county: mcdowell
city: Kimball
address: 21 Lavania Street
gers_id: 74af202f-21f5-44ab-a5f6-ee372ceff359
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.505771275
lat: 37.42796275
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012518
anchor:
  lon: -81.505771275
  lat: 37.42796275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000041a9ac5c5e6054c0475dc6a8c6b642400635d7c45d6054c0766b990cc7b6424065822bea5d6054c0e1630b9cc7b64240b8c83d5d5d6054c0d5b551f8c7b64240c4735bc75d6054c0636a0190c9b6424063ec8497606054c01116bab7c7b642402ec2b92b606054c071242b1ac6b64240767753805e6054c0a0185932c7b6424041a9ac5c5e6054c0475dc6a8c6b64240
  bbox:
  - -81.5058955
  - 37.4279206
  - -81.5056985
  - 37.4280262
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.0
  - 2.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012518 — Henrietta Dismukes Hospital Nurses Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

NOT-DIGITIZED: NPS Text and Photos PDFs are 1965-byte placeholders. Substitute evidence: detached 11-room nurses' quarters (1929-32 Henrietta Dismukes Hospital, largest privately owned African American hospital in US at time; hospital burned 2013, nurses home survives at 21 Lavania St, listed Jan 2026). Form/materials not in substitute text: model is a conservative two-story gabled residence sized to the 103.4 m2 footprint, pale siding and regular sash labelled INFERENCE pending nomination form.
Substitute sources: WV Press/HDMedia listing announcement (11-room detached quarters, hospital burned 2013); MCC Appalachian history (nurses home survives, 5 nurses housed). URLs in tranche report.

## Match decision

Top candidate score 90.0, point-in-footprint, 103.4 m2. Accepted; identity by point/address, form inferred (flagged).
Anchor = footprint ring vertex-mean (-81.505771275, 37.42796275),
never the NRHP point [-81.50580635899996, 37.427993134000076]. Footprint 103.4 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Footprint problem: unchecked form: not-digitized, footprint only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.2 m. Eave 6.4 m / total 9.2 m INFERRED two-story residence proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Held pending independent judge; sculptor did not self-judge.

## Judge reviews

# JUDGE — 100012518 Henrietta Dismukes Hospital Nurses Home

Independent judge (did not sculpt). Evidence: NOT-DIGITIZED — NPS Text and Photos PDFs in cache-wv7 are 1965-byte placeholders; substitute evidence in README only (detached 11-room nurses' quarters, 1929-32 Henrietta Dismukes Hospital, nurses home survives at 21 Lavania Street, listed Jan 2026; form/materials not in substitute text, model labelled INFERENCE). README, render.png and sculpt.py inspected, geometry not edited. Triangular shards in the render are a painter's-algorithm artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3. An inferred generic form cannot pass without nomination form evidence.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 2.5 | Conservative two-story gabled residence sized to footprint, but roof form, porch and chimney are inferred, not documented. |
| Openings/bays | 2.5 | Regular sash and centre door are invented bay rhythm; no documented openings to judge against. |
| Features | 2.0 | Porch columns, steps and chimney are generic inference; no documented identity features modelled. |
| Materials/color | 2.5 | Pale siding and dark roof are labelled inference; actual wall/roof materials unknown from substitute evidence. |
| Footprint fit | 4.0 | Point-in-footprint score 90, 103.4 m2, model plan close to footprint; identity by point/address is strong even though form is unchecked. |

Final scores: 2.5/2.5/2.0/2.5/4.0 = 2.70
Verdict: HELD
Largest discrepancy: Entire form — gable roof, porch, chimney, siding and sash rhythm — is inference from a not-digitized nomination, so there is no documented building to pass against.
footprintProblem: none

Specific fix instructions:
- Obtain the nomination form/photos or other form evidence (SHPO/substitute imagery) and re-sculpt massing, openings and materials from it; keep INFERENCE labelling until then.
- Do not present the generic residence as the documented nurses home in counts or viewer.
- Regression/detail pass: sash rhythm regular, gable silhouette is inference not evidence, no spire/statue-type error; no prior judged round.
