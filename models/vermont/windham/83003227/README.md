---
nrhp_ref: '83003227'
name: Londonderry Town House
state: vermont
county: Windham
city: South Londonderry
address: Middletown Rd.
gers_id: 21bd6981-e98e-43fb-84a3-6854f2e612c9
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix verified: original
  block, rear stage addition, two-story vestibule and gabled portico decomposed with separate heights/roofs;
  square+octagonal steeple flush at entry end. Still held: side fenestration sparse (2-3 tall windows
  legible), steeple spire is a plain cone, vestibule windows garbled.'
lon: -72.814199545
lat: 43.1947616375
eave_height_m: 5.6
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003227
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix verified:
    original block, rear stage addition, two-story vestibule and gabled portico decomposed with separate
    heights/roofs; square+octagonal steeple flush at entry end. Still held: side fenestration sparse (2-3
    tall windows legible), steeple spire is a plain cone, vestibule windows garbled.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
footprint_problem: none; footprint includes front/rear additions
sculpt: sculpt.py
anchor:
  lon: -72.814199545
  lat: 43.1947616375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000029000000e70533011a3452c08e188744eb984540bd8685ff193452c0b1924550eb984540f92b09f5193452c0f3afe595eb984540708d19f2193452c07c65deaaeb984540d5100b6b193452c0f760ad35ef9845404051346a193452c0099e8c3bef984540f9b8db9a193452c08016a64aef9845404c135be6193452c0c70a2362ef984540bdcba0351a3452c0387e4d7bef984540f8cc48731a3452c02c746f8fef984540c98dc7b11a3452c08baabaa2ef984540a58636001b3452c0fc1de5bbef9845408da08c4c1b3452c0441262d3ef9845405140248d1b3452c0cdc75ae8ef98454051b351e71b3452c09139e004f0984540339aa6191c3452c09d71d014f0984540e02582821c3452c04aa18735f0984540df5394a61c3452c06d1b4641f0984540a438471d1d3452c097c80567f09845408c0d82331d3452c03ec5bb6df0984540affa6d991d3452c055359c8df098454038c76fc01d3452c00e6f319af0984540740d33341e3452c0a35c1abff0984540de78d21d1f3452c0cc37ec08f1984540852dd1b41f3452c0212e4a1aed984540086e49b31e3452c093173ec7ec984540b5ceae311e3452c081ac4c9dec984540fd4ffeee1d3452c0f8f65388ec984540a90c88b51d3452c02e80df75ec984540b67526231d3452c00ad80e46ec9845405787927f1c3452c0fe710c12ec98454033dfc14f1c3452c0f2391c02ec9845409274cde41b3452c01c8bb7dfeb984540456458c51b3452c02290a6d5eb98454004029d491b3452c0cf6339aeeb98454057e9ee3a1b3452c052e630a9eb984540c39fe1cd1a3452c0e777f585eb984540696e85b01a3452c0823cbb7ceb984540342db1321a3452c099507754eb9845407cf31b261a3452c0b1924550eb984540e70533011a3452c08e188744eb984540
  bbox:
  - -72.8144352
  - 43.1946798
  - -72.8140512
  - 43.1948558
publishable: false
---

# 83003227 — Londonderry Town House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1860 Londonderry Town House: originally 3x3-bay 1-story meetinghouse clapboard gable roof, square+octagonal steeple flush entry end, 9/6 and 12/12 sash, later 2-story front vestibule/entry porch and rear stage additions, theater interior.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 21bd6981 score 39.9, dist 0.1m, area 397m2; evidence ['dist 0.1m']. Rejected neighbours: 0743fc59 (15, 272m), a32e9cf5 (12, 28m). Anchor = footprint ring vertex-mean (-72.814199545, 43.1947616375), never
the NRHP point ([-72.81442133699994, 43.194784637000055]). Identity: matched (score>=34).
Footprint problem: none; footprint includes front/rear additions.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 168°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 5 side bays, window bands [(1.1, 3.4), (4.4, 5.4)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.25, 0.25, 0.27];
   eave 5.6 m, roof ridge 9.6 m, overall 15.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 3.0, HELD): Front/rear additions are absorbed into one 29.0x13.8 m gabled block with no change of height or roof form; bays are swapped (5 front, 3 side vs 3x3 original) across two window bands, the two-story front vestibule is a flat porch slab, and the square+octagonal steeple is approximated by a cone on a plain box.

Fix applied: Additions decomposed from the single 29x13.8 m block: original 3x3-bay meetinghouse block, lower rear stage addition, two-story front vestibule and gabled entry portico, each with its own height/roof; bays corrected (3 front, 3 side, single tall window band); steeple rebuilt square stage + octagonal belfry + octagonal spire flush with the entry end, replacing cone-on-box.
