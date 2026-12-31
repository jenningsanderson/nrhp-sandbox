---
nrhp_ref: '96001326'
name: Fairfield Street School
state: vermont
county: Franklin
city: St. Albans
address: 78 Fairfield St.
gers_id: 6e06b13d-f86f-4915-b080-7c365182509b
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brick flat-roof
  school, recessed pillared entrance, cornice/parapet bands and regular window banks now read, fixing
  the stage-3 plain rectangle; still held because stepped parapet/datstone and denticulated cornice are
  only bands, side/rear elevations are largely blank, and some windows remain irregular X-slashes.
lon: -73.078884325
lat: 44.8085626
eave_height_m: 9.4
total_height_m: 11.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001326
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Brick flat-roof
    school, recessed pillared entrance, cornice/parapet bands and regular window banks now read, fixing
    the stage-3 plain rectangle; still held because stepped parapet/datstone and denticulated cornice
    are only bands, side/rear elevations are largely blank, and some windows remain irregular X-slashes.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
footprint_problem: simplified rectangle; recessed bays/entrance approximated by projections/bands
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.078884325
  lat: 44.8085626
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005ed72fd80d4552c0b6589b108467464004e21a44104552c0adf0d35d7e6746401e7e48090b4552c0156cc8e47967464043d3c89d084552c01ed48f977f6746405ed72fd80d4552c0b6589b1084674640
  bbox:
  - -73.0791178
  - 44.8084074
  - -73.0786509
  - 44.8087178
publishable: false
---

# 96001326 — Fairfield Street School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1911 Colonial Revival brick school, large two-story rectangle, concrete foundation, flat asphalt roof, raised basement/limestone watertable (Section 7).
- Three recessed front bays, regular 4/4 sash, decorative brick bands, denticulated metal cornice/modillions and parapet.
- Centred recessed entrance with pillars/steps, stepped parapet/datstone; photos confirm flat-roof brick school/entrance.

## Match decision

confident: point-in footprint. Chosen 6e06b13d-f86f-4915-b080-7c365182509b score 90.0, dist 0.0m,
area 665.1m2, Overture height 8.735998153686523, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-73.078884325, 44.8085626), never the NRHP point [-73.07873655999998, 44.80858828200007].
Footprint problem: simplified rectangle; recessed bays/entrance approximated by projections/bands.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 9.4m/flat 10.0m; Overture height 8.7m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.6 (massing/roof 3.0,
openings/bays 2.5, features 2.0, materials/color
2.0, footprint fit 3.5). Largest discrepancy:
Large flat-roof rectangle reads, but recessed three-bay front, centred pillared entrance, stepped parapet/datstone and denticulated cornice absent; windows sparse X-slashes vs regular 4/4 banks, walls tan vs brick. Identity: confident: point-in footprint. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Recessed three-bay front built with projecting brick piers framing a recessed entrance bay; centred pillared entrance porch with four columns, entablature and steps; stepped parapet with datestone over the front; denticulated cornice with bracket row and decorative brick bands; fenestration reset to raised basement plus two regular 4/4-sash floors (stage 3 stacked three equal rows); limestone watertable; walls render brick with dark glazing.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
