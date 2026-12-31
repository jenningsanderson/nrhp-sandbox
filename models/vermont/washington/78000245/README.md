---
nrhp_ref: '78000245'
name: Green Mountain Seminary
state: vermont
county: Washington
city: Waterbury Center
address: off VT 100
gers_id: 9d85f907-b8ae-4ac5-aaca-cc196d5e8c98
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Removing the destroyed
  cupola, white clapboard correction, arched gable windows and regular 9-bay/5-bay rhythm fix the stage-3
  stub-cupola/grey-wall discrepancy with no massing regression; still held because paired bracket cornice
  barely reads, ridge chimneys render as tiny pale stubs vs prominent brick stacks in photos, and the
  58-point footprint is simplified to a T of two blocks.
lon: -72.71750299827586
lat: 44.37769589482758
eave_height_m: 11.2
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000245
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Removing the destroyed
    cupola, white clapboard correction, arched gable windows and regular 9-bay/5-bay rhythm fix the stage-3
    stub-cupola/grey-wall discrepancy with no massing regression; still held because paired bracket cornice
    barely reads, ridge chimneys render as tiny pale stubs vs prominent brick stacks in photos, and the
    58-point footprint is simplified to a T of two blocks.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 2.5
  - 3.0
  - 3.0
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: footprint plan complex (58 pts) simplified to T of two blocks; cupola reconstruction
  flagged
sculpt: sculpt.py
anchor:
  lon: -72.71750299827586
  lat: 44.37769589482758
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000003b000000ca81c3b0e82d52c00a11700855304640dc31d010e92d52c05d99017855304640a7913b11e92d52c0f258d878553046406ba400ace92d52c05d7f5c2c5630464011a1b6b2e92d52c02dfbbf34563046403baa9a20ea2d52c08cbb41b456304640be439b2dea2d52c003345bc356304640c4769c47ea2d52c0f1248ee156304640d6b37b4dea2d52c0982144e856304640c91ccbbbea2d52c08ca19c6857304640a0b426ccea2d52c05618117b5730464052e9cce2ea2d52c0f10ae99557304640edc49bebea2d52c0eb05fa9f57304640dbb5ce09eb2d52c0567435c35730464005357c0beb2d52c080f3e2c45730464022ef6657eb2d52c02047ce1d58304640b7c5466aeb2d52c03ebc9d3358304640e15bfd7deb2d52c0f1f0434a5830464005d6bb89eb2d52c0d3a98658583046406a28ffa4eb2d52c0565a9077583046401c469ca9eb2d52c0d3d7987c58304640e6fe8fb8ec2d52c06d3a02b8593046404507c9a7ec2d52c0dead2cd1593046409f6637e9ec2d52c0c6c7821d5a3046402e97e887ec2d52c04e91e80a5b304640287bf07fec2d52c0aec7331e5b304640bd23be6eec2d52c0bf3225485b304640ab2bfa9eec2d52c0789acc785b304640f82466acec2d52c0c59338865b304640e03ebcf8ec2d52c0426d65d35b304640b0d12813ed2d52c048a066ed5b304640e6fbf37eed2d52c0dde9735a5c30464015979988ed2d52c0d7e484645c30464051af4ad8ed2d52c0a7bc0cb55c30464051c653eaed2d52c0dc73aac65c3046401bc7fe68ee2d52c0d0f302475d304640df388485ee2d52c012e390685d3046403925c56cee2d52c0774cdd955d304640687517cdef2d52c058ffe7305f3046402b0f779af12d52c0661536035c3046409c3d867df12d52c02426a8e15b304640e4310395f12d52c013bbb6b75b3046406ff607caed2d52c04ab20e4757304640634e8699ec2d52c0c86361e3553046402dab5560ed2d52c0d5cf9b8a54304640d479f942ed2d52c0fe20376854304640e6cde15aed2d52c082751c3f5430464017d4b7cce92d52c02409c215503046405a2bda1ce72d52c058aeb7cd54304640b35c363ae72d52c0999d45ef54304640a2084e22e72d52c0ab083719553046406c932f0de82d52c0b682a62556304640a74fbc14e82d52c069893a18563046405a84622be82d52c0165dcdf0553046404270a653e82d52c03f8056aa5530464006e22b70e82d52c0f258d878553046408f801b73e82d52c075dbcf7355304640b916d286e82d52c09f2c6b5155304640ca81c3b0e82d52c00a11700855304640
  bbox:
  - -72.7178713
  - 44.377444
  - -72.717231
  - 44.377905
publishable: false
---

# 78000245 — Green Mountain Seminary

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.6, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 render attempted with `pipeline/render_gltf_png.py` but timed out under parallel load on this large panelized model (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Green Mountain Seminary: Italianate 3.5-story wood-frame clapboard building, high stone foundation, T-plan with intersecting gable roofs, entrances at corners of central wing and gable ends (nomination description).
- 9-bay front, 5-bay sides, 6/6 windows first three floors (2nd elongated, 3rd shortened), full cornice with paired scrolled brackets/pendants, arched gable window flanked by segmental windows.
- Asphalt shingle roof, two ridge chimneys, original central cupola destroyed (modelled small cupola as documented original, flagged).

## Match decision

confident (point-in-footprint, score 90). Chosen 9d85f907-b8ae-4ac5-aaca-cc196d5e8c98 score 90.0, dist 0.0m,
area 819.3m2, Overture height 9.2, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.71750299827586, 44.37769589482758), never the NRHP point [-72.71755400199999, 44.377659566000034].
Footprint problem: footprint plan complex (58 pts) simplified to T of two blocks; cupola reconstruction flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 11.2m/ridge 14.6m from 3.5 stories; Overture height 9.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Destroyed cupola removed rather than reconstructed as a stub; paired bracket cornice added along the front/rear eaves, arched gable windows with flanking segmental windows added to the gable ends, and the clapboard walls corrected to white (stage-5 material/panelization fix) with the regular 9-bay front / 5-bay side rhythm preserved. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 786988, sha256 fc61291b523ad9da0b4c5f4918445ac7d69a74bdc46e6152e28e8305304ce9b4.
