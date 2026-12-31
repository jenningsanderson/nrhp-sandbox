---
nrhp_ref: '70000739'
name: Vermont Statehouse
state: vermont
county: Washington
city: Montpelier
address: State St.
gers_id: 62752887-90b5-43a2-8458-0a166b6da608
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Gilded hemispherical
  dome on drum with enlarged Ceres lantern and front-facing portico pediment over thicker hexastyle columns
  now read against photos; granite beige plausible. Windows remain small slots, portico entablature renders
  gold, and central/annex partition inside the whole-complex footprint is inferred.
lon: -72.58059765909091
lat: 44.26273831590909
eave_height_m: 12.6
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000739.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000739.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000739
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Gilded hemispherical
    dome on drum with enlarged Ceres lantern and front-facing portico pediment over thicker hexastyle
    columns now read against photos; granite beige plausible. Windows remain small slots, portico entablature
    renders gold, and central/annex partition inside the whole-complex footprint is inferred.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 2.5
footprint_problem: severely merged footprint (2837m2, whole capitol complex); central block/annex partition
  inferred, portico/dome placed from photos, flagged
sculpt: sculpt.py
anchor:
  lon: -72.58059765909091
  lat: 44.26273831590909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002d000000fc2191112b2552c0ad5bf399a2214640ad78d9652e2552c094e5da06a4214640292158552f2552c0bacd65b49f214640b3f391ef2d2552c06d1cb1169f214640606e9cb92c2552c0a920f58d9e214640d10c3dbd2d2552c0bdb7335d99214640d2d3916d2a2552c08962f2069821464002cb5bbf2a2552c054df9e8c962146401c959ba8252552c0c03fa54a94214640e781d94e252552c08ab0e1e995214640d7ac8e77222552c0b491eba6942146407862d68b212552c0edb199e898214640f9aa4b7c242552c0528b77369a214640350e5075232552c0f18a3b399e214640d3c2c0ce282552c04fcfbbb1a02146406899a0e1282552c01feffa71a0214640af14b82b2a2552c019a2540ca1214640f69507e9292552c060d85020a2214640a9407793292552c0d722580ba221464014538e6e292552c0484ecbb4a221464033ce95f7272552c0ef92382ba2214640512c5cfb272552c0a13da8d5a1214640f8b880e1262552c0427d2656a1214640b196f1a5262552c0fb2c85f6a02146402ea1cc50262552c0d784b4c6a0214640e77e3d15262552c06d8c4237a0214640e1aafc7c252552c0f5413b4ca02146404cbd1358252552c0c014d4a6a0214640059b841c252552c02b27eb81a02146404c1cd4d9242552c0fb2c85f6a02146400b19d9df232552c0ab4f83b3a5214640c34c3679252552c0b10cbb39a62146401d226e4e252552c0937d46d8a6214640ecc20fce272552c057314bf1a7214640e07316ac272552c0627da8d9a8214640d3abb7bc282552c01b13622ea9214640f1ad5978282552c0c009e0c1aa2146401439e9222a2552c00e8d823bab214640500c7f3c2a2552c073b44f6caa2146406d640dcd2b2552c055f7c8e6aa214640b455eeaa2c2552c04bb7dbe4a6214640e9c4d44c2d2552c0041f8315a721464030e763882d2552c0c9def714a521464049a8cfc42a2552c0052bf3fba3214640fc2191112b2552c0ad5bf399a2214640
  bbox:
  - -72.581014
  - 44.262338
  - -72.5801725
  - 44.2630381
publishable: false
---

# 70000739 — Vermont Statehouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1859 Vermont State House, granite exterior walls, Doric portico with granite columns/entablature, windows with moulded granite caps and brackets (nomination description).
- Central building surmounted by dome and cupola capped by Ceres, Goddess of Agriculture; 1886 rough-granite annex (remodelled 1918) for committee rooms.
- Photos viewed: hexastyle portico, pediment, gilded dome on drum, flanking wings. Modelled central block + annex wing inside merged footprint.

## Match decision

confident (point-in-footprint, named Vermont State Capitol, score 107.9). Chosen 62752887-90b5-43a2-8458-0a166b6da608 score 107.9, dist 0.0m,
area 2837.0m2, Overture height 9.400527954101562, name 'Vermont State Capitol',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.72 'Vermont State Capitol'"]. Anchor = footprint ring vertex-mean
(-72.58059765909091, 44.26273831590909), never the NRHP point [-72.58055812399994, 44.26248344700008].
Footprint problem: severely merged footprint (2837m2, whole capitol complex); central block/annex partition inferred, portico/dome placed from photos, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 12.6m/ridge 16.4m, dome top 27.5m, Ceres lantern to 30.6m; Overture height 9.4m excludes dome.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.7 (massing/roof 3, openings/bays 2.5, features 3, materials/color 2.5, footprint fit 2.5). Largest discrepancy: Portico, wings and central dome read against photos, but dome is a dark cone instead of the gilded hemispherical dome on a drum, Ceres lantern is a tiny cap, hexastyle Doric portico columns are thin with a flat/absent pediment, and windows are tiny slots. Beige granite is plausible; central/annex partition inside the whole-complex footprint is inferred.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Replaced the dark cone with a gilded hemispherical dome on its drum, enlarged the lantern and Ceres figure, turned the portico pediment to face front over thicker hexastyle Doric columns with a full entablature, widened windows (dark glass, gold reserved for dome/lantern), and banded the annex wing. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
