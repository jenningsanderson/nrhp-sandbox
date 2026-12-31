---
nrhp_ref: '85002768'
name: Starksboro Village Meeting House
state: vermont
county: Addison
city: Starksboro Village
address: VT 116
gers_id: bece34d9-f73a-4e4d-a21c-f9d583a59625
status: finished
held_reason: null
lon: -73.057357275
lat: 44.225884175000004
eave_height_m: 5.8
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002768.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002768.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002768
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -73.057357275
  lat: 44.225884175000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009dc0cf13aa4352c0edd808c4eb1c4640fb5dd89aad4352c06accda5ceb1c464084b7ac67ad4352c0601624c7e71c4640f1790fe1a94352c077e2282fe81c46409dc0cf13aa4352c0edd808c4eb1c4640
  bbox:
  - -73.057471
  - 44.2258233
  - -73.0572436
  - 44.225945
publishable: true
---

# 85002768 — Starksboro Village Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Starksboro Village Meeting House: rectangular 3x3-bay 1-story clapboard on high fieldstone basement, centre gable-front entrance, asphalt roof returned eaves (Sec.7).
- Pointed-arch sash with curved intersecting muntins, louvered shutters, Greek Revival cornice, Federal entry surround with pilasters/entablature, pointed-arch sash above door and in gable.
- Two-stage clapboard belfry on front roof peak with pointed-arch louvered shutters, cresting, brick chimney near NW corner.

## Match decision

confident (named Starksboro Village Meeting House, score 56.4, 8.6m). Chosen bece34d9-f73a-4e4d-a21c-f9d583a59625 score 56.4, dist 8.6m,
area 210.3m2, Overture height 15.4, name 'Starksboro Village Meeting House',
evidence ['dist 8.6m', "name-sim 1.00 'Starksboro Village Meeting House'"]. Anchor = footprint ring vertex-mean
(-73.057357275, 44.225884175000004), never the NRHP point [-73.05721451799997, 44.22576136600003].
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.8m/ridge 9.2m/belfry 15.4m; Overture height 15.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.40/5** (massing_roof 3.5,
openings_bays 3.0, features 3.0, materials_color 3.5,
footprint_fit 4.0). Identity: confident (named, score 56.4, 8.6m).
Largest discrepancy: Meeting-house massing and two-stage belfry read, but belfry cap is a plain pyramid without cresting, pointed-arch sash with curved intersecting muntins/louvered shutters are generic gothic openings, and high fieldstone basement is a dark band.

Stage-5 changes, addressing that discrepancy first: Belfry cap given cresting row and finial; pointed-arch sash given intersecting muntin bars and louvered shutters; high fieldstone basement given stone course strips and basement windows instead of a plain dark band; louvered Gothic openings added on three belfry faces.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
