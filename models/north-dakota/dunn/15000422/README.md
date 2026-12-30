---
nrhp_ref: '15000422'
name: Independence Congregational Church
state: north-dakota
county: Dunn
city: Mandaree
address: BIA Rd. 13
gers_id: 10f65ce7-b298-443a-820a-dd824c3da2d8
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Church now at documented
  21x24ft scale with de-greened chimney/windows, but 120.5m2 oversize footprint/54m cemetery-point identity
  trap remains.
lon: -102.376335075
lat: 47.69451935
eave_height_m: 4.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000422
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Church now at
    documented 21x24ft scale with de-greened chimney/windows, but 120.5m2 oversize footprint/54m cemetery-point
    identity trap remains.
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
  lon: -102.376335075
  lat: 47.69451935
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009cf3f862149859c0c5515ed0e7d84740fbdef0cc159859c05320b3b3e8d847408377a85c179859c0a95ec834e4d847405a2c45f2159859c01b907351e3d847409cf3f862149859c0c5515ed0e7d84740
  bbox:
  - -102.3764259
  - 47.6944372
  - -102.3762443
  - 47.6946015
publishable: false
---

# 15000422 — Independence Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Section 7 pp.4-8 read; Text PDF photos pp.61-65 viewed (front SW, rear NE); Photos PDF placeholder (22151B, not digitized as separate file))

- 21x24ft gable-roofed wood-frame church 1910-12, articulated vestibule and corner bell tower, Craftsman/Mission, steel lap siding (orig. cedar), asphalt shingles.
- Front SW gabled end flanked by projecting gabled entrance and corner bell tower with broadly overhanging low-pitched hipped roof on exposed brackets; bell visible in open timber framework; square window in upper gable; two small 3-panel windows in stair infill.
- Each side three equally spaced windows; dark-green 30in exposed concrete foundation, basement windows; rear blank gable, brick chimney 8ft above roofline, low-slope rear basement extension 16x21ft.
- Photos: white siding, dark foundation, green handrail, six concrete entry steps.

## Match decision

Reassigned to 10f65ce7 'Independence Church' (only building within 566m in local search; NRHP point at cemetery/UTM west of building). Nearest-is-wrong rejected: no nearer candidate exists; name+isolation convergence. Footprint 16.8x7.1m oversize vs documented plan, flagged. Anchor = footprint ring vertex-mean (-102.376335075, 47.69451935), never the
NRHP point (-102.37714775499995, 47.69443050800004). Identity: reassigned by name (score 17.9, dist 54.3m).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.6m/ridge 7.4m/belfry roof 10.2m from Section 7 (tower 12ft above eave) + photos.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage-5 fix round (2026-12-30)

Composition rescaled toward the documented 21x24 ft church inside the oversize footprint; chimney/bell/windows de-greened (green only on foundation), rear basement extension connected with foundation/roof. Identity/footprint trap remains as judged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
