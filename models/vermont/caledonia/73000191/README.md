---
nrhp_ref: '73000191'
name: Burklyn Hall
state: vermont
county: Caledonia
city: East Burke
address: Bemis Hill Rd.
gers_id: df8523ed-282d-4510-aeb1-73a64f385b90
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stage-5 fix lands:
  wide triangular portico pediment with columns, veranda deck/balustrade both sides, Palladian windows,
  dormer count up, wings given doors/arches/pilasters. Remaining: roofs are flat dark slabs with dormers
  as small diamonds, Palladian/veranda detail token and veranda reads as a ramp, west/service wings still
  near-blank, chimneys missing/small vs photo 1, interior court/secondary wings simplified away.'
lon: -71.962719595
lat: 44.58481004
eave_height_m: 9.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000191
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stage-5 fix lands:
    wide triangular portico pediment with columns, veranda deck/balustrade both sides, Palladian windows,
    dormer count up, wings given doors/arches/pilasters. Remaining: roofs are flat dark slabs with dormers
    as small diamonds, Palladian/veranda detail token and veranda reads as a ramp, west/service wings
    still near-blank, chimneys missing/small vs photo 1, interior court/secondary wings simplified away.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: 'complex: merged mansion footprint incl. veranda/wings; interior court/secondary wings
  simplified, main masses modelled'
sculpt: sculpt.py
anchor:
  lon: -71.962719595
  lat: 44.58481004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000551ffe509ffd51c0edef6c8fde4a46400d2549c6a0fd51c0523f1471df4a4640d7af2ab1a1fd51c03c09b65bdc4a4640073aff1ba0fd51c00d439a67db4a4640a8be98d29ffd51c0fa473a5edc4a4640cd9d4fd39dfd51c007e28629db4a46406d7b71989efd51c0506caa93d84a4640f7eeeab09dfd51c038729307d84a4640fc917deb9efd51c0ab819ce6d34a464092431f879cfd51c0477aac74d24a464010de68119bfd51c07448c55ad74a46409307d8fd99fd51c0571badb4d64a4640f32c527298fd51c0adc497e4db4a4640ffebdcb499fd51c024230ca8dc4a464070d5d06199fd51c029988cbedd4a464075029a089bfd51c07cd866bede4a4640758cd0749bfd51c0becd2c53dd4a4640b602f9c89cfd51c02f27b220de4a46408003a4479dfd51c0007b3b78dc4a4640b4835b889ffd51c0470d5cd4dd4a4640551ffe509ffd51c0edef6c8fde4a4640
  bbox:
  - -71.9629939
  - 44.5845476
  - -71.9624296
  - 44.5849439
publishable: false
---

# 73000191 — Burklyn Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 3-story neo-Georgian country house, wood with granite foundations, hipped roof, numerous Palladian windows, two-storied portico front topped with wide pediment forming main-roof gable (nomination description).
- Main entrance north with two-story porch and flanking veranda extending far down either side; two side entrances on house axes.
- Footprint is the full mansion complex (850m2); modelled as main block + west wing + north service wing with portico/veranda. Photos show portico, Palladian windows and veranda.

## Match decision

confident (name-sim 1.00, polygon overlap, 16.0m). Chosen df8523ed-282d-4510-aeb1-73a64f385b90 score 79.0, dist 16.0m,
area 849.6m2, Overture height 13.6, name 'Burklyn Hall',
evidence ['dist 16.0m', 'polygon-overlap 1.00', "name-sim 1.00 'Burklyn Hall'"]. Anchor = footprint ring vertex-mean
(-71.962719595, 44.58481004), never the NRHP point [-71.96302620791194, 44.58458187112532].
Footprint problem: complex: merged mansion footprint incl. veranda/wings; interior court/secondary wings simplified, main masses modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 9.6m/ridge 13.4m from 3 stories; Overture height 13.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.8 (massing/roof 3.0,
openings/bays 2.5, features 2.5, materials/color
3.0, footprint fit 3.0). Largest discrepancy:
Portico is four columns with a floating slab and pyramid, not the two-story portico topped by a wide pediment forming the main-roof gable; veranda is a slab on thin columns, Palladian windows are reduced to three ground-floor arches on one face with uniform small windows elsewhere, dormers are three small gabled boxes against the many dormers in photo 1, and the west/service wings are blank-gabled blocks. Interior court/secondary wings of the merged mansion footprint are simplified away. Identity: confident (name-sim 1.00, polygon overlap, 16.0m). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Portico rebuilt with a wide triangular pediment (tympanum window, entablature, six columns) forming the front gable instead of a floating slab and pyramid; veranda given a deck, columns, balustrade and fascia'd roof extending both sides with a west return; Palladian windows (arched centre, flanking sash) modelled on front and side elevations in place of uniform small windows; dormers increased to the photographed count on front/rear main slopes and west wing; west/service wings given doors, arched windows, bands and corner pilasters instead of blank gabled blocks; walls whitened with wall colour as baseColorFactor.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
