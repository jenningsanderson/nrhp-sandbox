---
nrhp_ref: '89001788'
name: Thurston, Phineas, House
state: vermont
county: Caledonia
city: Barnet
address: Barnet Town Hwy. 12
gers_id: 0f3b50d9-7c8b-46ac-9589-6cf565173e2a
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Shuttered five-bay
  Cape facade, paneled doorway treatment, dormer removal and articulated house/ell/carriage junctions
  fix part of the stage-3 discrepancy with no footprint regression; still held because the twin arched
  carriage openings render as garbled green shards rather than readable arched bays, green shutters dominate
  every opening, and identity remains assumptive-nearest (22.8 m).
lon: -72.02418424999999
lat: 44.365902
eave_height_m: 3.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001788.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001788.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001788
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Shuttered five-bay
    Cape facade, paneled doorway treatment, dormer removal and articulated house/ell/carriage junctions
    fix part of the stage-3 discrepancy with no footprint regression; still held because the twin arched
    carriage openings render as garbled green shards rather than readable arched bays, green shutters
    dominate every opening, and identity remains assumptive-nearest (22.8 m).
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.0
  - 4.0
footprint_problem: 'none: connected house/ell/carriage shed in one footprint, modelled as three masses'
sculpt: sculpt.py
anchor:
  lon: -72.02418424999999
  lat: 44.365902
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000017b83cd68c0152c0a1698995d12e4640895fb1868b0152c071e5ec9dd12e4640fad2db9f8b0152c0de205a2bda2e464070e998f38c0152c00da5f622da2e464017b83cd68c0152c0a1698995d12e4640
  bbox:
  - -72.024228
  - 44.365771
  - -72.024141
  - 44.366033
publishable: false
---

# 89001788 — Thurston, Phineas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Story-and-a-half Cape Cod farmhouse, five-bay one-story facade under broad cedar-shingle roof, 9/6 windows with louvered shutters, paneled central doorway with transom, faces east to Barnet Town Hwy 12 (Section 7).
- Connecting ell north with summer kitchen, then barn with two arched open-bay carriage openings; ell one story with high attic, metal roof; backs of house and ell aligned.
- South gable end 1.5 stories/two bays with attic window. Long thin footprint (28.9x6.4m) matches house+ell+carriage-shed string.

## Match decision

assumptive-nearest (22.8m; only nearby candidate, long connected plan matches description). Chosen 0f3b50d9-7c8b-46ac-9589-6cf565173e2a score 17.2, dist 22.8m,
area 186.3m2, Overture height 7.1, name None,
evidence ['dist 22.8m']. Anchor = footprint ring vertex-mean
(-72.02418424999999, 44.365902), never the NRHP point [-72.02426562499994, 44.36556827100003].
Footprint problem: none: connected house/ell/carriage shed in one footprint, modelled as three masses.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.2m/ridge 6.2m Cape; Overture height 7.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 3.1 (massing/roof 3.5,
openings/bays 2.5, features 2.5, materials/color
3.0, footprint fit 4.0). Largest discrepancy:
Long house-ell-carriage string fits footprint but five-bay Cape facade, paneled central doorway and twin arched carriage openings do not read; windows sparse with green shutters/chimneys, ell/barn articulation weak. Identity: assumptive-nearest (22.8m; only nearby candidate, long connected plan matches description). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Five-bay Cape facade given louvered shutters, doorway pilasters/entablature/transom and paneled door; dormers removed; twin arched carriage openings enlarged with arch surrounds, dark interiors and door rails; house/ell/barn junctions, ell eaves band and ell door added to articulate the connected string; chimneys in brick tone, green shutters retained.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
