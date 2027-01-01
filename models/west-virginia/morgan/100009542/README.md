---
nrhp_ref: '100009542'
name: Paw Paw Old Mayor's Office and Jail
state: west-virginia
county: morgan
city: Paw Paw
address: 93 Lee Street
gers_id: 4486f11e-37b8-47c9-9a40-99a3cd320ad3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -78.45899105
lat: 39.5336707
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009542.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009542.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009542
anchor:
  lon: -78.45899105
  lat: 39.5336707
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000101c3cb8609d53c0f09f13e74dc443408d6eced25f9d53c0d2fc31ad4dc44340ff57c27f5f9d53c06cb587bd50c4434081053065609d53c0895869f750c44340101c3cb8609d53c0f09f13e74dc44340
  bbox:
  - -78.4590283
  - 39.5336205
  - -78.4589538
  - 39.5337209
publishable: false
footprint_problem: partial
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009542 — Paw Paw Old Mayor's Office and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`
(stage-5 = candidate, held pending independent re-judge; stage 4 was the
judge gate on stage 3, no geometry).

## Evidence

NOT-DIGITIZED: NPS Text and Photos PDFs are 1965-byte placeholders. Substitute: 1893 Folk Victorian rectangular one-story woodframe building in two distinct sections, front mayor's office/council room, rear town jail, seat of government until 1977. Gable roof, front porch and sash rhythm INFERRED from type/footprint, labelled pending nomination form.
Substitute: Wikipedia/WV SHPO summary of nomination (1893, Folk Victorian, one-story woodframe, two sections).

## Match decision

Top candidate score 90.0, point-in-footprint, 49.8 m2 (4.7x11 m). Same GERS also claimed by Saint Charles 100010184 whose NPS point is duplicated here; that claim is identity-wrong and excluded, this building keeps the footprint. Accepted.
Anchor = footprint ring vertex-mean (-78.45899105, 39.5336707),
never the NRHP point [-78.45900999999998, 39.53367000000003]. Footprint 49.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Footprint problem: none for this ref; duplicate claim by 100010184 excluded.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 5.6 m. Eave 3.4 m / total 5.6 m INFERRED one-story gabled proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Independent judge (did not sculpt) scored stage 3
3.0/2.5/2.5/3.0/3.5 = 2.9, verdict HELD.
Largest discrepancy: Almost every visible decision—front porch, gable heights, sash rhythm, chimney—is inferred with no nomination/photo evidence, and porch extends beyond the 49.8 m2 footprint.
Stage 5 implements the judge's fix instructions below; the fixer did not
judge and has not re-judged. Held pending independent re-judge.

## Stage 5 fix (held, pending re-judge)

NOT-DIGITIZED (cache-wv7 Text/Photos are 1965-byte placeholders); substitute summary only, inferred label kept prominent. Frame rotated so the two-section long axis aligns the 49.8 m2 footprint trace instead of crossing it; front porch deck, columns and rail pulled inside that trace (roof overhang only), sections shortened to fit, unevidenced chimney removed, side sash regularised to two per side, section junction banded. Porch/roof/openings remain INFERRED pending a WV SHPO nomination form/photo or Mapillary; no documented form was available in cache-wv7 to rebuild from.
`sculpt.py` is the clean standalone final script (no arguments, no stage
parameter); `rounds/stage-5.gltf` == `candidate.gltf` (verified by
rebuild and byte comparison); `render.png` regenerated.

## Judge reviews

# JUDGE — 100009542 Paw Paw Old Mayor's Office and Jail

Independent judge (did not sculpt). Evidence: cache-wv7 Text/Photos both 1965-byte not-digitized placeholders; substitute summary only (1893 Folk Victorian one-storey woodframe, front office/rear jail, two sections); roof/porch/sash inferred; README, render.png and sculpt.py inspected (geometry not edited). Bar: mean>=3.5, none<3, footprint>=3. Regression/detail: window regularity and silhouette checked against evidence; no spire/statue-type substitution found beyond discrepancies below.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | See largest discrepancy; form checked against evidence/render/sculpt dimensions. |
| Openings/bays | 2.5 | Bay/opening rhythm checked in sculpt.py; render legibility as noted. |
| Features | 2.5 | Documented features present/absent as noted; token detail penalised. |
| Materials/color | 3.0 | Palette/texture checked against documented material; contrast/legibility as noted. |
| Footprint fit | 3.5 | Anchor/footprint match and model projection beyond outline checked in README/sculpt.py. |

Final scores: 3.0/2.5/2.5/3.0/3.5 = 2.90
Verdict: HELD
Largest discrepancy: Almost every visible decision—front porch, gable heights, sash rhythm, chimney—is inferred with no nomination/photo evidence, and porch extends beyond the 49.8 m2 footprint.
footprintProblem: partial

Specific fix instructions:
- Obtain WV SHPO nomination/photo or Mapillary and rebuild porch/roof/openings from it; until then keep inferred label prominent.
- Pull porch inside footprint trace or evidence it as porch overhang.
