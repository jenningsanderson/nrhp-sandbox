---
nrhp_ref: '82001028'
name: Postles House
state: delaware
county: new_castle
city: Wilmington
address: 1007 N. Broom St.
gers_id: 4f22f829-49fa-4ccd-bf43-717ca1101b81
overture_version: 2
status: finished
lon: -75.56207344166667
lat: 39.75236854166666
eave_height_m: 9.5
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001028.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001028.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001028
anchor:
  lon: -75.56207344166667
  lat: 39.75236854166666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c9ee5ddef7e352c0b61d09ea4ae0434017612fb9f6e352c0b46dbd4b4ee04340cec29e76f8e352c0ae3484be4fe043400ac446b4f8e352c0ef3db72b4fe043405d63e135f9e352c0d7851f9c4fe04340f267d36cf9e352c0198f52094fe043406eb191dafae352c0548d5e0d50e04340f002db77fbe352c043cc800e4ee0434003a5b272f9e352c0e5c97f924ce043409eae939ff9e352c09213dcfe4be0434034a2b437f8e352c045aaded04ae04340816d0e21f8e352c0f107a8154be04340c9ee5ddef7e352c0b61d09ea4ae04340
  bbox:
  - -75.5622234
  - 39.7522832
  - -75.5619338
  - 39.752443
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001028 — Postles House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, status held pending judge.

## Evidence

"three-story ... Tudor Gothic elements"; "facade and main block are of random-coursed ashler with granite trim"; "Two-story polygonal bays emerge on either side of the entrance" topped with battlements, "steep parapeted gables rise above them"; Tudor-arched double doorway, flattened-arch window above and in third-story dormer; "Double chimneys are symmetrically placed at either end of the front section"; "roof is of slate"; rear wing pebble stucco/wood, 12-over-12. Photos 1-3,5-6 viewed: symmetrical stone facade, twin steep gables, arched entry. Adjacent carriage house (2nd contributing building) NOT in matched footprint, not modelled.

## Match decision

Top candidate accepted: exact name, score 52.3, dist 12.7 m; nearer unnamed candidate (4.8 m, score 35.2) rejected on exact-name evidence. T-plan footprint (front block + rear wing) matches text. Chosen GERS 4f22f829-49fa-4ccd-bf43-717ca1101b81 v2, score 52.3, dist 12.7 m, area 238.0 m2, Overture height 6.271252632141113, name 'Postles House', evidence ['dist 12.7m', "name-sim 1.00 'Postles House'"]. NRHP point [-75.56203531499995, 39.75216818500007] (never the anchor). Anchor = footprint ring vertex-mean (-75.56207344166667, 39.75236854166666), unverified. No Mapillary used; NPS photos sufficient.

Identity confidence: confident (exact/near-exact Overture name + footprint form agreement) unless footprint problem noted above.

## Model / stages / heights

Form modelled: T-plan: stone front block with polygonal battlemented bays, steep front gables, central Tudor entry/dormer, slate roofs, stucco rear wing, paired end chimneys.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands, chimneys/dormers/porches as documented; lettering not modelled.

Heights: Three stories: main eave 9.5 m, steep gable/dormer tops 13.2 m; Overture height 6.27 m below eave, not used.
Uncertainties: Rear-wing openings irregular per text, approximated; bay polygon simplified; carriage house excluded. Unseen elevations follow the documented bay rhythm.

## Judge reviews

# Judge review — 82001028 (NJ17, separate critical judge)

Final scores: 3.5/3.5/4.0/3.5/4.0 = 3.7
Verdict: PASS
Largest discrepancy: Steep parapeted front gables are rendered as large dormers and the central dormer has one window instead of the documented two.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Candidate rendered with pipeline/render_gltf_png.py and compared with nomination text/photos in cache-NC16; wall material has no baseColorFactor (texture only), so texture average colour was checked against the sculpt WALL palette, with roof/trim/accent baseColorFactors as noted.

Identity: confident — exact Overture name 'Postles House' (nearer unnamed candidate rejected on name evidence) and T-plan footprint matches text; adjacent carriage house is outside the matched footprint and correctly not modelled. Massing/openings: symmetrical stone front block, two-storey polygonal battlemented bays flanking the Tudor-arched entry, flattened-arch window above, paired end chimneys and stucco rear wing all read; deducted for attic windows crossing the eave line and approximated irregular rear-wing openings. Materials: ashlar texture avg ~(0.51,0.46,0.42) with cream granite trim and slate-blue roof (0.30,0.32,0.36) fit; rear wing in plain cream trim lacks pebble-stucco/wood distinction.
