---
nrhp_ref: '98001319'
name: District School No. 8 School
state: vermont
county: Franklin
city: Georgia
address: US-7
gers_id: cce9b75a-25be-48cf-accb-9edadec8eb79
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Brick main block
  and ell, three tall segmental east windows, demi-lune and ell doors now read, fixing the stage-3 sparse/tan
  defects; still held because the exterior chimney remains an overscaled tower, plaque and segmental lintels/hoods
  barely read, and some ell windows are distorted triangles.
lon: -73.1174037875
lat: 44.7308017
eave_height_m: 5.0
total_height_m: 9.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001319.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001319.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001319
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Brick main block
    and ell, three tall segmental east windows, demi-lune and ell doors now read, fixing the stage-3 sparse/tan
    defects; still held because the exterior chimney remains an overscaled tower, plaque and segmental
    lintels/hoods barely read, and some ell windows are distorted triangles.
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
footprint_problem: merged main/ell footprint; modelled as two masses
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.1174037875
  lat: 44.7308017
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000028a4eb78824752c0dded7a698a5d4640f9ac2127824752c0594ba6af8c5d464016eb0a6c844752c04df910548d5d46405103bcbb844752c0ddd3d51d8b5d4640d412865c844752c042e1fd028b5d464087753e97844752c0d2730b5d895d464004cb6ceb824752c084f068e3885d46407ce761b2824752c0e9256b798a5d464028a4eb78824752c0dded7a698a5d4640
  bbox:
  - -73.1174764
  - 44.73074
  - -73.1173189
  - 44.7308755
publishable: false
---

# 98001319 — District School No. 8 School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1891 vernacular Italianate brick school, 3x3-bay 1.5-story main block and 3x1-bay one-story ell, stone/concrete foundation (Section 7).
- East gable front three segmental 2/2 triple-hung windows, demi-lune attic window/plaque, moulded cornice/frieze.
- Ell doors/window with segmental lintels/hoods, exterior stove chimney west; photos confirm brick school/ell/chimney.

## Match decision

confident: footprint 4.6m, main + ell plan. Chosen cce9b75a-25be-48cf-accb-9edadec8eb79 score 35.4, dist 4.6m,
area 132.8m2, Overture height 8.3, name None,
evidence ['dist 4.6m']. Anchor = footprint ring vertex-mean
(-73.1174037875, 44.7308017), never the NRHP point [-73.11742765399998, 44.730913282000074].
Footprint problem: merged main/ell footprint; modelled as two masses.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.0m/ridge 8.4m; Overture height 8.3m agrees.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.5 (massing/roof 3.0,
openings/bays 2.0, features 2.5, materials/color
2.0, footprint fit 3.0). Largest discrepancy:
Main block + ell and exterior chimney read, but chimney is an overscaled tower, east three tall segmental windows/demi-lune/plaque absent, ell doors/windows sparse, walls tan vs brick. Identity: confident: footprint 4.6m, main + ell plan. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): East gable front reads with three tall segmental triple-hung windows, demi-lune attic window and plaque under a bracketed moulded cornice; ell doors/windows have segmental hoods; the exterior stove chimney is a shouldered stack at chimney scale instead of an overscaled tower with a second chimney on top; walls render brick with dark glazing instead of tan with sparse slashes.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
