---
nrhp_ref: '77000097'
name: Stannard Schoolhouse
state: vermont
county: Caledonia
city: Stannard
address: Off VT 16
gers_id: 86640e60-d66c-4357-8d2b-237b11cfc84a
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix lands:
  green Doric pilasters as narrow strips on white clapboards (no longer solid green gable ends), star
  panel + sign board, east three-part window bank and external stair, small rear ell/woodshed at photographed
  scale. Remaining: pilasters over-thick full-height green corner posts, star reads on the roof plane
  in two azimuths, sign lettering absent, window bank/stair token, front sash green X panels.'
lon: -72.21307841666668
lat: 44.54277975
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000097
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix lands:
    green Doric pilasters as narrow strips on white clapboards (no longer solid green gable ends), star
    panel + sign board, east three-part window bank and external stair, small rear ell/woodshed at photographed
    scale. Remaining: pilasters over-thick full-height green corner posts, star reads on the roof plane
    in two azimuths, sign lettering absent, window bank/stair token, front sash green X panels.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: footprint merges main block + rear ell/woodshed additions; both modelled
sculpt: sculpt.py
anchor:
  lon: -72.21307841666668
  lat: 44.54277975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000072b90bdea10d52c037f4bb557c454640171d7f58a50d52c0912b50e67a454640c3abf6faa40d52c004ed69e27845464024eb15bba20d52c0ebbe08bf794546405a2f8672a20d52c06942493778454640ddfcd016a10d52c0ec7c89c27845464072b90bdea10d52c037f4bb557c454640
  bbox:
  - -72.2132169
  - 44.5427312
  - -72.2129571
  - 44.5428569
publishable: false
---

# 77000097 — Stannard Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Wood-frame 2-story gable-roofed vernacular Greek Revival schoolhouse on granite foundation; south front three bays, 6/6 windows, projecting cornice, Doric corner pilasters painted green against white clapboards (nomination description).
- Box cornice in gable with overlapping-board entablature simulation, five-point star and 'Stannard' sign between stars; granite steps to double doors.
- Later additions: woodshed west, rear ell c.1910, east 3-part window bank. Town hall since school closing 1964. Photos show front and additions.

## Match decision

reassigned-confident: chosen named 'Stannard Town Office' 86640e60 (schoolhouse became town hall; nomination itself calls it Town Hall); nearer unnamed dc7780f8 rejected. NRHP point 53.3m from chosen. Chosen 86640e60-d66c-4357-8d2b-237b11cfc84a score 13.8, dist 53.3m,
area 164.1m2, Overture height None, name 'Stannard Town Office',
evidence ["name-sim 0.55 'Stannard Town Office'"]. Anchor = footprint ring vertex-mean
(-72.21307841666668, 44.54277975), never the NRHP point [-72.21388002299994, 44.54288423300005].
Footprint problem: footprint merges main block + rear ell/woodshed additions; both modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.4m from 2 stories; Overture height null.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.6 (massing/roof 2.5,
openings/bays 2.5, features 2.5, materials/color
2.5, footprint fit 3.0). Largest discrepancy:
Corner pilasters are modelled as full green side walls, so both gable ends render solid green against white clapboards with green Doric pilasters in photo 1; the five-point star is a disc window and the 'Stannard' sign is absent, the east three-part window bank and external stair in photo 3 are missing, and the rear ell is an oversize 6.9x12.7m block against the small ell/woodshed additions photographed. Identity: reassigned-confident: chosen named 'Stannard Town Office' 86640e60 (schoolhouse became town hall; nomination itself calls it Town Hall); nearer unnamed dc7780f8 rejected. NRHP point 53.3m from chosen. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Green corner pilasters rebuilt as narrow Doric strips with capitals on the front corners only (was full green side walls rendering both gable ends solid green against white clapboards); five-point star modelled as a star panel with a sign board below it in the gable entablature (lettering not modelled); east three-part window bank and external stair added; oversize rear block replaced by a small rear ell and west woodshed at the photographed scale; disc window removed; chimney dark masonry; wall colour written as baseColorFactor so the white clapboards render white.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
