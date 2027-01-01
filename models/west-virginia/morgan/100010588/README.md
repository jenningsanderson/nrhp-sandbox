---
nrhp_ref: '100010588'
name: Paw Paw Black School
state: west-virginia
county: morgan
city: Paw Paw
address: 149 North Amelia Street
gers_id: 0ed1c7d5-d531-4530-9ab9-13a794f45a45
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -78.45959235
lat: 39.53140445
eave_height_m: 4.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010588
anchor:
  lon: -78.45959235
  lat: 39.53140445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000028c643296b9d53c0de10f46107c44340ffa8f2e2699d53c08234081802c44340ca98ccc2689d53c00ba249bd02c44340f3b51d096a9d53c0677e350708c4434028c643296b9d53c0de10f46107c44340
  bbox:
  - -78.4596656
  - 39.5313139
  - -78.4595191
  - 39.531495
publishable: false
footprint_problem: assumptive
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010588 — Paw Paw Black School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`
(stage-5 = candidate, held pending independent re-judge; stage 4 was the
judge gate on stage 3, no geometry).

## Evidence

NOT-DIGITIZED: NPS Text and Photos PDFs are 1965-byte placeholders. Substitute: 1928 two-room school by Raymond Hunter, Collegiate Gothic Revival, rectangular brick-faced building over hollow ribbed terracotta block on raised concrete foundation, taught Black students through 8th grade until 1954, community social/civic center. Tall classroom sash, arched entrance and parapet/gable cap INFERRED from style/type, labelled pending nomination form.
Substitute: Wikipedia/WV SHPO summary (1928, Collegiate Gothic, brick over terracotta block, raised concrete foundation).

## Match decision

Top candidate score 90.0, point-in-footprint, 119.8 m2. Accepted.
Anchor = footprint ring vertex-mean (-78.45959235, 39.53140445),
never the NRHP point [-78.45959199999999, 39.53140300000007]. Footprint 119.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Footprint problem: unchecked form: not-digitized, footprint only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 6.2 m. Eave 4.6 m / total 6.2 m INFERRED one tall classroom story on raised foundation; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Independent judge (did not sculpt) scored stage 3
3.0/3.0/2.5/3.5/3.0 = 3.0, verdict HELD.
Largest discrepancy: Invented entrance tower/pyramid cap and plain hip roof are unevidenced for a Collegiate Gothic school and entrance volume protrudes beyond footprint; no photo/nomination form checked.
Stage 5 implements the judge's fix instructions below; the fixer did not
judge and has not re-judged. Held pending independent re-judge.

## Stage 5 fix (held, pending re-judge)

NOT-DIGITIZED (cache-wv7 Text/Photos placeholders); substitute summary only, inferred label kept prominent. Invented entrance tower and pyramid cap removed, plain hip replaced with a plain gable/parapet-banded cap, entrance re-rooted flush in the end wall within the footprint with trim surround, building depth trimmed from 9.4 m to the 6.1 m footprint trace, unevidenced chimney removed, tall classroom sash regularised. Roof/entrance/sash remain INFERRED from Collegiate Gothic type pending a nomination form/photo or Mapillary; none was available in cache-wv7.
`sculpt.py` is the clean standalone final script (no arguments, no stage
parameter); `rounds/stage-5.gltf` == `candidate.gltf` (verified by
rebuild and byte comparison); `render.png` regenerated.

## Judge reviews

# JUDGE — 100010588 Paw Paw Black School

Independent judge (did not sculpt). Evidence: cache-wv7 Text/Photos both not-digitized placeholders; substitute summary only (1928 two-room Collegiate Gothic brick over terracotta block, raised concrete foundation); sash/arch/parapet inferred; README, render.png and sculpt.py inspected (geometry not edited). Bar: mean>=3.5, none<3, footprint>=3. Regression/detail: window regularity and silhouette checked against evidence; no spire/statue-type substitution found beyond discrepancies below.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.0 | See largest discrepancy; form checked against evidence/render/sculpt dimensions. |
| Openings/bays | 3.0 | Bay/opening rhythm checked in sculpt.py; render legibility as noted. |
| Features | 2.5 | Documented features present/absent as noted; token detail penalised. |
| Materials/color | 3.5 | Palette/texture checked against documented material; contrast/legibility as noted. |
| Footprint fit | 3.0 | Anchor/footprint match and model projection beyond outline checked in README/sculpt.py. |

Final scores: 3.0/3.0/2.5/3.5/3.0 = 3.00
Verdict: HELD
Largest discrepancy: Invented entrance tower/pyramid cap and plain hip roof are unevidenced for a Collegiate Gothic school and entrance volume protrudes beyond footprint; no photo/nomination form checked.
footprintProblem: assumptive

Specific fix instructions:
- Obtain nomination form/photo/Mapillary; replace hip+pyramid entrance with documented roof/parapet/entrance form.
- Re-root entrance within footprint or evidence projection.
