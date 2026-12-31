---
nrhp_ref: '84003456'
name: Whittier House
state: vermont
county: Caledonia
city: Danville
address: US 2
gers_id: b730dbec-f987-40c4-ab24-392f3e923580
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Gambrel Cape profile,
  dormer removal, Georgian entrance with pilasters/transom, enlarged 12/12 sash and weathered dark texture
  fix the stage-3 steep-gable discrepancy and match the nomination photo form; still held because identity
  remains unverified (nearest footprint 57.6 m, no name/address convergence), the rear shed wing renders
  as a garbled box, and the five-bay front is not fully regular in render.
lon: -72.12252960000001
lat: 44.379329816666676
eave_height_m: 3.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003456.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003456.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003456
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Gambrel Cape profile,
    dormer removal, Georgian entrance with pilasters/transom, enlarged 12/12 sash and weathered dark texture
    fix the stage-3 steep-gable discrepancy and match the nomination photo form; still held because identity
    remains unverified (nearest footprint 57.6 m, no name/address convergence), the rear shed wing renders
    as a garbled box, and the five-bay front is not fully regular in render.
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
footprint_problem: unverified identity; gambrel roof approximated
sculpt: sculpt.py
anchor:
  lon: -72.12252960000001
  lat: 44.379329816666676
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000097491e99d80752c09bcaa2b08b304640ced8e1f9d60752c09bcaa2b08b304640ced8e1f9d60752c09a208f858d304640ced8e1f9d60752c0346953758f30464086127706d70752c0346953758f30464097491e99d80752c0346953758f30464097491e99d80752c09bcaa2b08b304640
  bbox:
  - -72.1225951
  - 44.379263
  - -72.1224961
  - 44.379378
publishable: false
---

# 84003456 — Whittier House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1.5-story gambrel-roofed Cape dwelling c.1785, 5x3 bays, c.40x33ft, post-and-beam, cut granite blocks, central chimney, small 1-story shed-roofed rear wing (Section 7).
- Georgian entrance: transom lights, flanking pilasters with entasis, oversize nine-panel door; four flanking 12/12 windows, plain cornerboards/frieze, moulded eaves cornice; weathered unpainted exterior.
- Identity is the weakest in the county: no named candidate; chosen b730dbec is nearest footprint (57.6m) at documented scale. Gambrel approximated with steep gable + dormers.

## Match decision

assumptive-nearest only (57.6m, no name/address convergence) — flag for judge/Mapillary verification; southern hollow candidates rejected as Greenbanks Hollow village buildings. Chosen b730dbec-f987-40c4-ab24-392f3e923580 score 0.0, dist 57.6m,
area 100.9m2, Overture height 7.5, name None,
evidence []. Anchor = footprint ring vertex-mean
(-72.12252960000001, 44.379329816666676), never the NRHP point [-72.12219583299998, 44.37879167500006].
Footprint problem: unverified identity; gambrel roof approximated.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.4m/ridge 6.8m (1.5-story Cape); Overture height 7.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.3 (massing/roof 2.5,
openings/bays 2.5, features 2.0, materials/color
2.5, footprint fit 2.0). Largest discrepancy:
Identity unverified (nearest footprint 57.6m, no name/address convergence) and gambrel Cape approximated as steep gable with odd dormer/shed masses; Georgian entrance, 12/12 five-bay front and weathered dark exterior absent/sparse. Identity: assumptive-nearest only (57.6m, no name/address convergence) — flag for judge/Mapillary verification; southern hollow candidates rejected as Greenbanks Hollow village buildings. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Roof rebuilt as gambrel Cape profile and dormers removed; Georgian entrance given tapered pilasters, entablature, transom panel and paneled door; four flanking 12/12 windows enlarged with caps/sills on the five-bay front; cornerboards and granite foundation band added; exterior darkened to weathered unpainted tone. Identity remains unverified (57.6m nearest, no convergence) — flagged, not smoothed over.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
