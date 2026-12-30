---
nrhp_ref: '95001523'
name: Grand Isle County Courthouse
state: vermont
county: Grand Isle
city: North Hero
address: US 2
gers_id: 5b4d0b10-7c45-4dad-9186-77b64ff7ffd2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; East first story
  has only the two end windows flanking the portico where the photo/5-bay rhythm shows an inner pair as
  well (four windows + central door), and the north/south long facades carry four upper windows against
  the documented five-by-three-bay block (south centre/west/east bays in Section 7); portico pediment
  is small with a disc sunburst.
footprintProblem: merged-complex
lon: -73.28975999444444
lat: 44.818674611111106
eave_height_m: 7.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001523.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001523.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001523
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; East first story
    has only the two end windows flanking the portico where the photo/5-bay rhythm shows an inner pair
    as well (four windows + central door), and the north/south long facades carry four upper windows against
    the documented five-by-three-bay block (south centre/west/east bays in Section 7); portico pediment
    is small with a disc sunburst.
  sculptor_agent: de5d4c10-35c3-4eed-a41e-8a8bce480e94
  judge_agent: d02e5bb5-10b5-4293-81a1-24e793446d77 (stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
sculpt: sculpt.py
anchor:
  lon: -73.28975999444444
  lat: 44.818674611111106
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000eae687b6885252c0f0124141ce684640a09b470f8d5252c001a60c1cd0684640bdf671d98d5252c0dfdb99aecc6846402424777d8b5252c0d9380774cb6846401831a2a38b5252c03989f7d2ca684640d6cb4aee8b5252c0a4f732f6ca6846403b1e8e098c5252c0fe704683ca6846405990c1e58c5252c03fbcf8ecca684640d580f7448d5252c01643835ec9684640d05092648c5252c016b94cf2c868464082ca53b18c5252c09498b1b2c768464077989b148b5252c0ca3be2ebc66846407d6f78e68a5252c0171ba9adc7684640665e58488a5252c0c4c02962c7684640cbf852d3895252c04ccc0e4cc96846401f6adb308a5252c01c768478c96846408432e8df895252c0fdcc6acbca6846400759bb92895252c069df81a6ca684640eae687b6885252c0f0124141ce684640
  bbox:
  - -73.2899078
  - 44.8185706
  - -73.2895943
  - 44.818851
publishable: false
---

# 95001523 — Grand Isle County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; independently judged HELD, mean 3.30/5,
see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4 geometry, judge gate). Stage-5 = candidate, verified
by no-argument `uv run python sculpt.py` exit 0 with candidate/stage-5 hash
match on 2026-12-30, rendered against the nomination photos, with a
regression/detail check against stage 3. **Stage-5 pending independent
re-judge; no self-score claimed.** footprintProblem: merged-complex

## Evidence (nomination Section 7 read; Photos PDF pages viewed as images.)

- 1824 Federal courthouse main block: 5x3-bay 2-story rectangle, slate hipped roof, random-coursed Isle La Motte limestone facades/foundation (east/south smooth).
- East main entry: Tuscan pilasters/in-antis columns, sidelights, one-story pedimented Colonial Revival portico (1903) with Tuscan columns, denticulated entablature/pediment lettered COURTHOUSE / 1824-1903, concrete steps.
- 1/1 windows with limestone sills/massive splayed lintels, four across second story east, Palladian window above portico with semicircular keystone arch; basement openings below end windows; surviving exterior brick chimney on south facade.
- Wooden octagonal cupola centre of hip: clapboard base, pilastered faces with paired louvered shutters, molded cornice, flared metal dome, round finial.
- Complex: 2.5-story flat-roof addition west of main block; 1-story gable ell south connecting 6x2-bay 2.5-story American foursquare clapboard house (hipped slate roof, dormer, flat-roof entry porch) with small west ell.

## Match decision

Chosen 5b4d0b10 score52.7 name-sim 0.72 'Grand Isle County Sheriff', 5.2m; 442.7m2 outline = main block + west addition + ell + house complex. Rejected 597b72ff (10.9m, neighbouring rectangle). footprintProblem merged-complex. Anchor = footprint ring vertex-mean (-73.28975999444444, 44.818674611111106),
never the NRHP point (-73.28961355199993, 44.818599593000044).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Main eave 7.6m/hip 10.4m/cupola 14.6m (2 stories + octagonal cupola, photos); house eave 6.8m/hip 9.6m. Overture height 9.5m near main hip.
4. Judge gate (stage 3, HELD mean 3.30/5): largest discrepancy in `JUDGE.md`.
5. Fix round: East portico rebuilt pedimented: entablature with dentils, inscription band, tympanum sunburst, Tuscan columns on limestone plinths and entry pilasters (was a flat slab). House given its flat-roof entry porch on turned posts with rails and three east entries, flanking/between windows and basement window; south main facade and west-addition (west triple windows, basement, north entry + hood, south windows), ell windows and main basement openings added; cupola louver panels. East upper count kept at four identical windows plus the Palladian above the portico (five openings, per nomination text and photo), respaced narrower -- the judge read four total, for the re-judge to settle.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
