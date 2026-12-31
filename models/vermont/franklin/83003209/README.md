---
nrhp_ref: '83003209'
name: Hathaway's Tavern
state: vermont
county: Franklin
city: St. Albans
address: 255 N. Main St.
gers_id: 2b7fb4ac-1fdf-466e-bc40-c38bf9de9887
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; White walls, Doric
  portico and shuttered windows now read, fixing the stage-3 absent-portico/tan defects; still held because
  main/ell/north-wing roofs merge into oversize flat hip slabs, the five-bay front rhythm is sparse, modillion
  cornice does not read, and the one-story north wing remains illegible.
lon: -73.08081853076922
lat: 44.82269296153846
eave_height_m: 6.6
total_height_m: 10.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003209
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; White walls, Doric
    portico and shuttered windows now read, fixing the stage-3 absent-portico/tan defects; still held
    because main/ell/north-wing roofs merge into oversize flat hip slabs, the five-bay front rhythm is
    sparse, modillion cornice does not read, and the one-story north wing remains illegible.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: merged main/ell/north wing footprint; three masses modelled
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.08081853076922
  lat: 44.82269296153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b0000003dddd49b2c4552c0e38ffd874f6946409ce50d8b2c4552c078634161506946407e8747872c4552c0d7c79e9850694640662e70792c4552c06b6dd04d516946409cce04792c4552c0bf6b2b51516946404e03ab8f2c4552c0126a8654516946405aab2cc02d4552c0a1528083516946408358ece52d4552c09cc992944f694640b3c2e3912e4552c0ddb820b64f6946407d957cec2e4552c0d4eefc474b694640a7142aee2e4552c08cfa7f304b694640007ad0a22d4552c0155454fd4a694640e9adcb3a2d4552c0091c64ed4a69464072d98de32c4552c0bc22f8df4a6946404e1ab4a12c4552c0c227e7d54a694640f5ff60962c4552c098a839d44a694640fbd63d682c4552c05094dffd4c694640ebd3e06c294552c0ebce6e884c6946402074756c294552c091cb248f4c694640f7f4c76a294552c0f10170a24c694640ebbcd75a294552c08bdaa2714d694640d363004d294552c00e43f5204e694640d968ef42294552c001c34da14e6946406823d74d294552c02b42fba24e694640ae39f6a22c4552c0078085274f694640e3d98aa22c4552c084fd8d2c4f6946403dddd49b2c4552c0e38ffd874f694640
  bbox:
  - -73.0809894
  - 44.8225961
  - -73.0806434
  - 44.8228001
publishable: false
---

# 83003209 — Hathaway's Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1793 Federal tavern/house, large rectangular two-story wood frame/clapboard, hip roof, five-bay symmetrical front, centre entrance (Section 7).
- Main block 46x32ft, shallow hip roof, Doric entrance portico, modillion cornice, stone foundation.
- Long narrow 1.5-story gable ell rear/east and one-story flat north wing; photos confirm white hip-roof house/ell.

## Match decision

confident: footprint 3.4m, main + ell plan. Chosen 2b7fb4ac-1fdf-466e-bc40-c38bf9de9887 score 36.6, dist 3.4m,
area 318.1m2, Overture height 7.9, name None,
evidence ['dist 3.4m']. Anchor = footprint ring vertex-mean
(-73.08081853076922, 44.82269296153846), never the NRHP point [-73.08079941399996, 44.82262112500007].
Footprint problem: merged main/ell/north wing footprint; three masses modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/ridge 9.4m; Overture height 7.9m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.5 (massing/roof 3.0,
openings/bays 2.5, features 2.0, materials/color
2.0, footprint fit 3.0). Largest discrepancy:
Hip-roof main block + gable ell and chimneys read, but five-bay front/Doric portico/modillion cornice absent, windows X-slashes, walls tan vs white clapboard, one-story north wing not legible. Identity: confident: footprint 3.4m, main + ell plan. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Five-bay front with shuttered sash and a pedimented Doric portico (four columns, entablature, steps) now reads on the front face; modillion brackets run under the cornice; the one-story north wing is a distinct pale volume with parapet band, windows and door; ell fenestration regularised; chimneys in dark masonry seated on the hip ridge; walls render white clapboard with dark glazing instead of cream X-slashes.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
