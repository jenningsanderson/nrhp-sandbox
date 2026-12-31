---
nrhp_ref: '85001491'
name: H-T Ranch
state: north-dakota
county: Slope
city: Amidon
address: 10 mi. W of Amidon
gers_id: a30b6c81-89a4-43dd-8720-7dc933a75b81
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Gabled dormers/log
  banding added to Shackford house, but documented log long barn east of Deep Creek still unmodelled and
  house identity reassigned 91m.
lon: -103.533191375
lat: 46.4886424
eave_height_m: 7.8
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001491.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001491.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001491
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Gabled dormers/log
    banding added to Shackford house, but documented log long barn east of Deep Creek still unmodelled
    and house identity reassigned 91m.
  sculptor_agent: d25cc829-3da2-4219-a1d3-0fe5ade7ab08
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -103.533191375
  lat: 46.4886424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000026cfabf01de259c060cc96ac8a3e4740c7f1e8eb1ee259c0ed3257618e3e4740eff1f8ac21e259c0ffa380fe8c3e4740846f50b120e259c0723dc049893e474026cfabf01de259c060cc96ac8a3e4740
  bbox:
  - -103.5333054
  - 46.4885647
  - -103.5330774
  - 46.4887201
publishable: false
---

# 85001491 — H-T Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Section 7 read; Photos pp.1,3,5,7 viewed (Shackford S/W and E, long barn W/S and E/N, 1984))

- H-T Ranch survives in Shackford ranch house and log long barn, separated by Deep Creek; house 3 stories square 36x36ft basement/35x35ft main, barn 31x62ft10in rectangular; bark-less log walls on sawn posts, mortar chinking, cedar shingle roofs.
- Shackford two-tiered veranda all but west side, 7ft7in deep, rustic branch-stump posts; hipped roof flared/broad eaves S/E, balustraded deck crown, chimney west, gabled dormers other three sides.
- Windows: Shackford 1/1 predominate (W2,N4,S5,E dormer1; east front mixed sash flanking doors); barn fixed 2/2 sashes, three 2/2 in east gable, gabled dormers N/S.

## Match decision

Complex: modelled Shackford only, long barn flagged not modelled. Reassigned to local a30b6c81 (91.3m west, 13.7x13.3m square, 182.5m2, height 6.02) by square plan matching 35ft house+veranda and west-of-point/creek position; east elongated 0d910a26 (212m2) read as barn-side candidate and rejected for this model. nd-matches top-5 (159m+) rejected as farther ranch fabric. Anchor = footprint ring vertex-mean (-103.533191375, 46.4886424), never the
NRHP point (-103.53262356699997, 46.489465247000055). Identity: reassigned by size/shape/position (local search; nd-matches candidates 159m+ score-0).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.8m/hip 10.8m/deck rail 11.4m from 3 stories+photos.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage-5 fix round (2026-12-30)

Gabled dormers on three sides enlarged; log walls darkened with frequent mortar-chinking bands. The log long barn east of Deep Creek is still not modelled (complex trap as judged) — no barn geometry invented at the house anchor. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
