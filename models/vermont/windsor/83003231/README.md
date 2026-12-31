---
nrhp_ref: '83003231'
name: Moon, Owen, Farm
state: vermont
county: Windsor
city: South Woodstock
address: S of South Woodstock off VT 106
gers_id: 00010f4c-7986-450e-a816-352d3800d33e
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Wood ell/porch/rear
  block re-materialled light against brick main, Palladian window, elliptical gable discs and shouldered
  chimneys now read, no regression; still held: main block still stretched, long ell fenestration is sparse
  slits, assumptive merged footprint.'
lon: -72.53314464
lat: 43.554875190000004
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003231.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003231.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003231
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Wood ell/porch/rear
    block re-materialled light against brick main, Palladian window, elliptical gable discs and shouldered
    chimneys now read, no regression; still held: main block still stretched, long ell fenestration is
    sparse slits, assumptive merged footprint.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 2
footprint_problem: assumptive match (score 15.3); merged footprint sub-blocks, flagged
sculpt: sculpt.py
anchor:
  lon: -72.53314464
  lat: 43.554875190000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000f0fd68931e2252c0dedca9ca08c74540f028df7d1f2252c0ae580dd308c7454020ad7b751f2252c0063c7a0d0bc74540e4a837fe1f2252c083b982120bc74540a7cf6971212252c0a733411e0bc74540a71485a7212252c0a81c93c5fdc645407274f0a7212252c0c66350b7fdc6454078aa8dfb202252c0c66350b7fdc6454078aa8dfb202252c0a81c93c5fdc64540d196cee2202252c07bb3171b04c745403ee0cb8e1e2252c00a40ed0104c7454097e315881e2252c0445266de05c745405006a2821e2252c09117885407c745405006a2821e2252c0de10f46107c745407a466cc11c2252c09117885407c745409e36f4601c2252c03e192d5107c745409e36f4601c2252c09117885407c74540981afc581c2252c03cb198220ac74540d9efe42e1d2252c0e3ad4e290ac745403ee0cb8e1e2252c0dda85f330ac74540f0fd68931e2252c0dedca9ca08c74540
  bbox:
  - -72.5333042
  - 43.5546178
  - -72.5329802
  - 43.5550268
publishable: false
---

# 83003231 — Moon, Owen, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.3/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- 1816 main block 2.5-story 5x4-bay Federal brick house, end chimneys, outstanding central entrance, elliptical gable windows, Palladian window over entry (Section 7).
- 1938 rambling wood ell rear clapboard/shingle, tall shouldered chimneys, small-paned fenestration Colonial Revival; large north gable porch 3x1 bay columns flat roof.
- Stone terraces/amphitheater grounds not modelled. Photos viewed.

## Match decision

weak-assumptive defensible: nearest footprint 24.7m, 486m2 merged house+ell+porch; 405m2 candidate is barn, rejected. Chosen 00010f4c-7986-450e-a816-352d3800d33e score 15.3, dist 24.7m,
area 486.9m2, Overture height 10.8, name None,
evidence ['dist 24.7m']. Anchor = footprint ring vertex-mean
(-72.53314464, 43.554875190000004), never the NRHP point [-72.53267449499998, 43.55497483100004].
Footprint problem: assumptive match (score 15.3); merged footprint sub-blocks, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.4m; Overture height 10.8m.
4. Judge gate (stage 3, HELD mean 2.3/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Rambling wood ell, north porch wing and rear block re-materialled in light clapboard/shingle (trim) against the brick main block, main block partitioned from its east volume, Palladian window completed with flanking sash and pilasters, elliptical (disc) gable windows, shouldered end chimneys in brick, small-paned paired Colonial Revival sash with shutters on the ell, porch rails added; window accent darkened.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
