---
nrhp_ref: '75000137'
name: McIndoes Academy
state: vermont
county: Caledonia
city: McIndoe Falls
address: Main St.
gers_id: bd398365-077c-41f1-928e-bb8880847acc
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Stage-5 fix lands:
  documented 45x56ft block, triangular portico pediment on Doric columns with pilasters, two-tiered cupola
  with Mansard dome at ridge junction, rear exit doors, double-door entrance with 12/12 above. Remaining:
  side elevations read two bays not three plus peak window (peak window sits in roof plane), portico centre
  bay/door partly obscured, cupola louvering token, identity assumptive-nearest.'
lon: -72.06402515714286
lat: 44.26417882142857
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000137
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Stage-5 fix lands:
    documented 45x56ft block, triangular portico pediment on Doric columns with pilasters, two-tiered
    cupola with Mansard dome at ridge junction, rear exit doors, double-door entrance with 12/12 above.
    Remaining: side elevations read two bays not three plus peak window (peak window sits in roof plane),
    portico centre bay/door partly obscured, cupola louvering token, identity assumptive-nearest.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: footprint includes portico/ell projection east; main block modelled at documented scale
  rooted in footprint
sculpt: sculpt.py
anchor:
  lon: -72.06402515714286
  lat: 44.26417882142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d0000009483d904180452c0a9dc442dcd2146407d5bb054170452c0f0880ad5cd214640c40776fc170452c04f5df92ccf2146408fe046ca160452c09bc6f65ad0214640a017ee5c180452c0ff23d3a1d3214640479edacf180452c0ac9b4132d3214640ca4ee4ee180452c0beaa0e14d321464094ae4fef180452c029eb3713d3214640c477071d190452c05941c2e6d22146405e6adf37190452c0530ec1ccd2214640b7c94d79190452c0232e008dd2214640701aec97190452c0353dcd6ed221464028b0a5ec190452c03be6971cd2214640ed66463f1a0452c06b0e10ccd1214640ab8ec12f1a0452c0539e2facd12146408d30fb2b1a0452c08322cca3d1214640cf9552e1190452c0f4af9b08d1214640705f07ce190452c0a1832ee1d02146400bdfb18e190452c05a057b5dd0214640528e1370190452c0bfe4901ed021464076c3b645190452c0b3507cc6cf21464082cd9431190452c0a2e58a9ccf214640642ab3f7180452c07ee19524cf2146402f5c0cd4180452c0c046edd9ce2146406ad37da5180452c079f64b7ace214640118b1876180452c0dea74f17ce2146404714a463180452c0203bb9f0cd2146402355ca21180452c0f0fed368cd2146409483d904180452c0a9dc442dcd214640
  bbox:
  - -72.064102
  - 44.264074
  - -72.063891
  - 44.264271
publishable: false
---

# 75000137 — McIndoes Academy

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2-story Greek Revival clapboard academy, rectangular 45x56ft, rough-cut stone foundation, standing-seam metal gable roof (nomination description).
- Full two-story projecting entrance portico framing two central bays of west front, pediment with scrolled brackets on fluted tapered Doric columns; pilasters separate centre from side bays.
- Double-door pedimented entrance with sidelights; large 12/12 window above with pedimented hood. Photos show portico front.

## Match decision

assumptive-nearest (9.5m; footprint L-shape 19.1m long vs documented 56ft/17.1m, portico projection included). Chosen bd398365-077c-41f1-928e-bb8880847acc score 30.5, dist 9.5m,
area 172.2m2, Overture height 10.3, name None,
evidence ['dist 9.5m']. Anchor = footprint ring vertex-mean
(-72.06402515714286, 44.26417882142857), never the NRHP point [-72.06389461399993, 44.264324911000074].
Footprint problem: footprint includes portico/ell projection east; main block modelled at documented scale rooted in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.4m from 2 stories; Overture height 10.3m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.9 (massing/roof 3.0,
openings/bays 2.5, features 2.5, materials/color
3.5, footprint fit 3.0). Largest discrepancy:
Portico pediment is a hipped pyramid, not the triangular pediment with scrolled brackets in the photo, and the two-tiered cupola with Mansard dome at the ridge junction is absent (a chimney sits there instead); side elevations have two windows per floor against documented three bays plus a peak window, rear exit doors are absent, and the block is undersize at 13.6x11.1m against documented 45x56ft. Identity: assumptive-nearest (9.5m; footprint L-shape 19.1m long vs documented 56ft/17.1m, portico projection included). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Block resized to documented 45x56ft with the main ridge running front-to-back; portico pediment rebuilt as a triangular pediment with scrolled-bracket row on fluted tapered Doric columns (collars), pilasters separating centre from side bays; two-tiered cupola with louvered openings and Mansard dome added at the main/portico ridge junction (chimney that sat there moved to the documented north ridge position, dark masonry); side elevations three bays plus peak windows, rear four bays with two exit doors; double-door entrance with sidelights and large 12/12 window with pedimented hood above; walls whitened with wall colour as baseColorFactor.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
