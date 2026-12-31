---
nrhp_ref: '88002058'
name: Joslin Farm
state: vermont
county: Washington
city: Waitsfield
address: E. Warren Rd., 1.5 mi. E of jct. with Bridge St.
gers_id: f998f75d-c778-4e4f-836f-300df2d5bebd
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Dominant 2.5-story
  gable-front farmhouse, sidehall entrance, paneled corner boards, columned porch, stepped-down ell/carriage
  barn and white clapboard fix the stage-3 merged-chain discrepancy with no regression; still held because
  the twelve-sided round barn remains unmodelled, footprint is a merged farmstead with inferred partition,
  and windows are jagged X-slashes.
lon: -72.8112059625
lat: 44.1676319875
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002058
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Dominant 2.5-story
    gable-front farmhouse, sidehall entrance, paneled corner boards, columned porch, stepped-down ell/carriage
    barn and white clapboard fix the stage-3 merged-chain discrepancy with no regression; still held because
    the twelve-sided round barn remains unmodelled, footprint is a merged farmstead with inferred partition,
    and windows are jagged X-slashes.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 2.5
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: merged farmstead footprint; house/ell partition inferred, round barn not modelled,
  flagged
sculpt: sculpt.py
anchor:
  lon: -72.8112059625
  lat: 44.1676319875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001747e526ea3352c025cb49287d154640ec623f30ec3352c02b18f08d7c154640bd29f6e1ea3352c0a7e26b7473154640bc202235ed3352c0257a19c572154640f85278d0ec3352c0c7d97404701546402a14330ce93352c0734bab2171154640a6ed5f59e93352c01eff603b73154640ad3a06bfe83352c05ae9ff66731546401747e526ea3352c025cb49287d154640
  bbox:
  - -72.811353
  - 44.167481
  - -72.8110807
  - 44.167882
publishable: false
---

# 88002058 — Joslin Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.4, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Joslin Farm: c.1860 vernacular/Greek Revival farmhouse, 2.5-story 3x4-bay gable-front clapboarded house with north ell and attached carriage barn, Greek Revival sidehall entrance, paneled corner boards (Section 7).
- 1910 twelve-sided polygonal (round) barn is separate footprint east, not modelled here; field barn/ice house/vegetable stand also separate.
- Photos viewed: farmhouse with metal roof, dormers on ell, porch; round barn in foreground. Footprint named Inn at Round Barn Farm merges house/ell/carriage barn.

## Match decision

reassigned within NRHP polygon: f998f75d named 'Inn at Round Barn Farm' is farmhouse+ell+carriage barn merged; round barn footprint 06e2e64a rejected for house model (contributing barn, later). Chosen f998f75d-c778-4e4f-836f-300df2d5bebd score 30.0, dist 149.1m,
area 505.7m2, Overture height 9.2, name 'Inn at Round Barn Farm',
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.8112059625, 44.1676319875), never the NRHP point [-72.80968174460699, 44.168693401738174].
Footprint problem: merged farmstead footprint; house/ell partition inferred, round barn not modelled, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.2m from 2.5 stories; Overture height 9.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Farmhouse restored as the dominant 2.5-story gable-front block with Greek Revival sidehall entrance (transom/sidelights), paneled corner boards and columned porch; ell and carriage barn stepped down as subordinate lower blocks instead of a dominating merged chain; walls corrected to white clapboard with regular 3x4-bay rhythm. Twelve-sided round barn remains unmodelled: separate footprint, flagged. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 259612, sha256 afbeb91e9e71956b2404425ab6be5e7e5abb23f5e059b7332db83e0216322f8b.
