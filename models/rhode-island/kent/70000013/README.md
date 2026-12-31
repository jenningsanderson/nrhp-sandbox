---
nrhp_ref: '70000013'
name: Kent County Courthouse
state: rhode-island
county: Kent
city: East Greenwich
address: 127 Main St.
gers_id: af6a2b18-597a-4959-9dd1-d35b70d58e7f
overture_version: 2
gers_id_secondary: 2d441745-ee26-4f9d-98fa-a525130ccf72
overture_version_secondary: 1
status: held
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
lon: -71.45021924
lat: 41.66083043
eave_height_m: 11.2
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000013.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000013.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000013
sculpt: sculpt.py
anchor:
  lon: -71.45021924
  lat: 41.66083043
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a230de45cedc51c03ccbe2b496d444407d1dddadd1dc51c042a2bf8696d444405fa80d98d1dc51c079ad84ee92d444400c0c0f50d0dc51c0af64220093d44440bf29ac54d0dc51c0f63efacb93d4444002391735cedc51c04f7056e993d44440a230de45cedc51c03ccbe2b496d44440
  bbox:
  - -71.4504159
  - 41.660734
  - -71.4500823
  - 41.6609441
publishable: false
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: 2e79d2f7-0fc9-487c-bddd-cfe69f8f279c
  judge_agent: 3078d5e1-adf6-47d1-aa02-ce2683a5ebfd
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000013 — Kent County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1804-06 timber-framed clapboard courthouse, two principal storeys above stone basement ground storey, decked hipped roof with dormers, seven-bay front, pediment over three central bays, principal entrance first-storey centre (Section 7).
- Corner quoins + quoins marking central pavilion, belt course between floors, 12/12 sash keystoned lintels, Tuscan entrance porch, modillioned cornices.
- Oblong one-storey clock tower on balustraded roof deck, cupola concave pyramidal roof, tall weathervane, quoins, rusticated clock surround; one-storey rear addition. Photo: white walls, dark basement, dormers flanking pediment.

## Match decision

SPLIT FOOTPRINT same building: af6a2b18 score 39.0 dist 1.0m (south part, floors 3) + 2d441745 score 38.7 dist 1.3m (north part incl rear addition west) together give 23.3m seven-bay east front x 17.5m depth matching photo; neither alone fits. Rejected eb48b647 north neighbour and East Greenwich Meeting House 73529457 east across Main St. Flagged split/merged, anchor vertex-mean of both rings.
Chosen GERS af6a2b18-597a-4959-9dd1-d35b70d58e7f (Overture version 2, score 39.0, dist 1.0m, area 179.0m2), 2d441745-ee26-4f9d-98fa-a525130ccf72 (Overture version 1, score 38.7, dist 1.3m, area 222.6m2).
Anchor = footprint ring vertex-mean (-71.45021924, 41.66083043), never the
NRHP point (-71.45009978299998, 41.66085790300008).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 11.2m/deck 13.6m/clock tower+cupola 19.5m from 2 storeys over stone basement ground storey + tower in photo; Overture height 5.34m rejected.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering on signs/friezes is a plain band, not modelled text.

## Judge reviews

# Judge review — 70000013 Kent County Courthouse

Independent critical judge (did not sculpt this model). Candidate rendered to
judge-render.png from rounds/stage-3.gltf and compared with cache-kent-2
nomination photos/text, README evidence and sculpt.py; regression/detail/
identity pass included (window regularity, bay rhythm, silhouette details,
stage-1 vs stage-3, match identity). Pass bar: mean >=3.5, no category <3,
footprint fit >=3. Ship everything with quality noted either way.

Final scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 3.5 (mean 3.50)
Verdict: PASS
Largest discrepancy: Clock tower is squat/wide with double-cone cap instead of oblong tower + concave pyramidal cupola and tall weathervane; central pediment barely reads
footprintProblem: true - split footprint across two GERS parts of one building; combined 23.3 m seven-bay front fits, but anchor/match must stay flagged split

Justification: Decked hipped roof, seven-bay front, stone basement storey, belt/cornice bands, quoin strips, Tuscan porch, dormers, balustraded deck, clock disc and rear addition all present vs photo. Basement band too black/tall in render; pediment over three central bays weak; cupola profile wrong in detail though silhouette category correct. White clapboard plausible. Regression/detail: bay rhythm regular, no over-complication stage-1 to 3; identity confident as combined split footprint.

Fixes: Narrow/raise clock tower, concave cupola profile, taller weathervane; strengthen central pediment projection; lighten basement to stone grey; keep split-GERS flag in index.
