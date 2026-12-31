---
nrhp_ref: '85002994'
name: Original Slope County Courthouse
state: north-dakota
county: Slope
city: Amidon
address: Second St.
gers_id: 5b726d32-a2de-4baa-bec5-da1b89e2557f
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; White siding/red
  roofs/windows improved vs 2014 photos, but merged 525.5m2 footprint with offset anchor and 2015 NRHP
  removal status remain.
lon: -103.322468
lat: 46.481660833333336
eave_height_m: 3.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002994.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002994.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002994
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; White siding/red
    roofs/windows improved vs 2014 photos, but merged 525.5m2 footprint with offset anchor and 2015 NRHP
    removal status remain.
  sculptor_agent: d25cc829-3da2-4219-a1d3-0fe5ade7ab08
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 4
  - 2
sculpt: sculpt.py
anchor:
  lon: -103.322468
  lat: 46.481660833333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a10f96b1a1d459c0111b2c9ca43d4740728bf9b9a1d459c0c5025fd1ad3d4740ed2aa4fca4d459c0f486fbc8ad3d474035f10ef0a4d459c07d0569c6a23d4740b2463d44a3d459c07d0569c6a23d47409b046f48a3d459c0111b2c9ca43d4740a10f96b1a1d459c0111b2c9ca43d4740
  bbox:
  - -103.32257
  - 46.48153
  - -103.322369
  - 46.481867
publishable: false
---

# 85002994 — Original Slope County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (1985 description + 2014 removal documentation pp.1-3 read; Text PDF photos pp.3-5 viewed (2014 SW/SE); Photos PDF placeholder)

- Original Slope County Courthouse: diminutive wood-frame, lap siding/cornerboards, gable roof, gabled vestibule with projecting gabled tower signed 'Prairie Senior Citizens Center', rear shed-roofed 22x18ft addition; moved to site c.1915.
- 2014 removal: siding replaced larger lap, bright red metal roof, entry framed to single six-panel steel door, concrete slab steps, windows replaced/framed smaller; interior remodelled; integrity lost, REMOVAL requested 2015, census STATUS=Removed.
- 2014 photos: white siding, red standing-seam roofs on main/vestibule/tower, sign on tower, ramp.

## Match decision

Chosen 5b726d32 score90 point-in-footprint but ML polygon 15.3x37.1m/525.5m2 merges far beyond the building; model built to photo proportions in southern part of footprint, anchor (ring vertex-mean) offset north. Flagged merged. Anchor = footprint ring vertex-mean (-103.322468, 46.481660833333336), never the
NRHP point (-103.32242524699996, 46.48162395800006). Identity: confident point-in-footprint, footprint merged (score 90).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.6m/main ridge 5.6m/tower 8.4m from 2014 photos.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage-5 fix round (2026-12-30)

Regular side sash completed (five per side, no duplicates), vestibule/tower windows and enlarged tower sign board with red lettering band added, cornerboards added. Merged-footprint trap and 2015 removal/2014-form status remain as judged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
