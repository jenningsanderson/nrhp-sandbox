---
nrhp_ref: '82001765'
name: Evarts-McWilliams House
state: vermont
county: Franklin
city: Georgia
address: Georgia Shore Rd.
gers_id: bc4a9d1a-fe17-4555-8898-0476ed6d21b2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; White clapboard,
  shuttered front windows, Tuscan entrance portico and seated chimneys fix the stage-3 tan/floating-chimney
  defects; still held because the rear ell hip roof is overscaled and merges with the main roof, chimneys
  are undersized against the photos, and the five-bay 12/2 rhythm is grouped rather than evenly spaced.
lon: -73.14235296
lat: 44.78227554666667
eave_height_m: 6.8
total_height_m: 11.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001765.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001765.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001765
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; White clapboard,
    shuttered front windows, Tuscan entrance portico and seated chimneys fix the stage-3 tan/floating-chimney
    defects; still held because the rear ell hip roof is overscaled and merges with the main roof, chimneys
    are undersized against the photos, and the five-bay 12/2 rhythm is grouped rather than evenly spaced.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: merged main + rear ell footprint; modelled as two masses
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.14235296
  lat: 44.78227554666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000100000009f0b7e761b4952c08f17d2e12164464092d0f12c1c4952c0b94ec873226446409e67a2be1b4952c053831f8b23644640c2b0b26c1c4952c06b7d361724644640cdb1bcab1e4952c0c3d66ce525644640a81abd1a204952c054e57b46226446409d19b3db1d4952c0fb8b4578206446407ad0a22d1d4952c0e4912eec1f644640bc1ef1d01c4952c0195d39d620644640c8597d1a1c4952c0ef254344206446401581fb4b1c4952c0bae46ec61f6446403a01f2ca1a4952c032bfe4901e644640c38b74f5194952c007f247ac20644640f3e1fec8194952c05a7ad91b2164464099c1734a1b4952c0e39f6351226446409f0b7e761b4952c08f17d2e121644640
  bbox:
  - -73.1425845
  - 44.7821828
  - -73.1421988
  - 44.7824065
publishable: false
---

# 82001765 — Evarts-McWilliams House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- c.1799 Federal house, gable-roofed rectangular 2.5-story 5x3-bay wood frame/clapboard, 46.5x26.2ft, two interior chimneys (old-form Section 7).
- Central eaves-front entrance with Tuscan columns/entablature/sidelights, modillioned cornice/pedimented gables, 12/2 sash.
- Projecting rear ell c.1835; photos show white five-bay house, shutters, chimneys and ell.

## Match decision

confident: point-in footprint. Chosen bc4a9d1a-fe17-4555-8898-0476ed6d21b2 score 90.0, dist 0.0m,
area 336.2m2, Overture height 9.7, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-73.14235296, 44.78227554666667), never the NRHP point [-73.14230086799995, 44.78227248500008].
Footprint problem: merged main + rear ell footprint; modelled as two masses.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 10.2m; Overture height 9.7m agrees.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.2 (massing/roof 2.5,
openings/bays 2.0, features 2.0, materials/color
2.0, footprint fit 2.5). Largest discrepancy:
Main gable block + rear ell read, but one chimney floats detached, ell hip roof is overscaled, five-bay 12/2 shuttered front and Tuscan entrance do not read in render, windows sparse/black, walls tan vs white clapboard. Identity: confident: point-in footprint. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Five-bay front reads with shuttered 12/2 sash both floors and a Tuscan entrance portico (four columns, entablature, pediment, sidelights, steps) under a modillion cornice; ell roof lowered to its documented scale (stage 3 overscaled it); both interior chimneys moved onto the ridge and seated (one previously floated detached); walls render white clapboard with dark glazing.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
