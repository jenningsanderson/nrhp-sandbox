---
nrhp_ref: '01000213'
name: Georgia Plain Baptist Church
state: vermont
county: Franklin
city: Geogia
address: Stonebridge Rd. and Georgia Plain Rd.
gers_id: c68327ad-8073-40b2-9d95-a09adfa4a5ae
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix lands: red
  brick, slender slate steeple on belfry, vestry mansard cap, stained glass, floating rail removed. Remaining:
  steeple still well short of the very tall photo spire, buttresses barely read, pointed Gothic windows
  are dark X slits with sandy accents absent, ell massing simplified. No regression.'
lon: -73.16578149
lat: 44.7208015
eave_height_m: 6.8
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000213.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000213.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000213
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix lands: red
    brick, slender slate steeple on belfry, vestry mansard cap, stained glass, floating rail removed.
    Remaining: steeple still well short of the very tall photo spire, buttresses barely read, pointed
    Gothic windows are dark X slits with sandy accents absent, ell massing simplified. No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3
footprint_problem: complex L footprint; tower/vestry simplified within footprint, ell merged in plan
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.16578149
  lat: 44.7208015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000009f9bec559a4a52c0a94c3107415c4640d5c853fb994a52c0662321db435c46409e08e23c9c4a52c0bfdeb364445c4640e67228e89b4a52c0e2c2cb1d475c464062180b9e9d4a52c0f98ed085475c4640c1ef952f9e4a52c049c8f610435c4640209caad69d4a52c0a8d02f00435c46405cb45b269e4a52c085d272fb405c464099092bba9a4a52c080b9162d405c464063528da89a4a52c04a44f817415c46409f9bec559a4a52c0a94c3107415c4640
  bbox:
  - -73.1659049
  - 44.7207085
  - -73.1656483
  - 44.7209327
publishable: false
---

# 01000213 — Georgia Plain Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.30); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1877 High Victorian Gothic church, English-bond red brick with sandy brick accents, patterned slate roof, L-shaped main gable-front section + north ell (Section 7).
- Pointed Gothic windows/doors, large central stained-glass window, buttresses, entrance vestibule/belfry/steeple and smaller vestry/mansard-capped tower.
- Photos confirm brick Gothic church, tall steeple and ell.

## Match decision

reassigned-confident from full Overture extract: footprint at corrected 1493 Stone Bridge Rd location; NRHP point displaced west. Chosen c68327ad-8073-40b2-9d95-a09adfa4a5ae score 0, dist Nonem,
area 315.8m2, Overture height 11.9, name None,
evidence ['reassigned from full Overture extract (see identity)']. Anchor = footprint ring vertex-mean
(-73.16578149, 44.7208015), never the NRHP point [-73.16686838899994, 44.72082392300007].
Footprint problem: complex L footprint; tower/vestry simplified within footprint, ell merged in plan.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/main ridge 11.2m/steeple 15.5m from photos; Overture height 11.9m is roof/steeple-base scale.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): Tall slender steeple is a squat pyramid on a stub tower, red/sandy brick renders beige, pointed Gothic and central stained-glass windows are sparse X slits, buttresses/vestry mansard are unreadable, and a brown rectangular rail floats detached around the building.

Fix applied: slender slate steeple on louvered belfry, mansard vestry tower, stepped buttresses, floating whole-complex band removed, stained glass. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
