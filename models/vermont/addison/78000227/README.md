---
nrhp_ref: '78000227'
name: Union Meetinghouse
state: vermont
county: Addison
city: Ferrisburg
address: U.S. 7
gers_id: 9174f4fd-8191-4941-b699-49b1e00d884f
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Narrowed gable-front
  church body, flat entablature with louvered/ogee top tier, triple-hung Gothic tracery and lug sills
  fix the stage-3 near-square/pyramid-cap discrepancy; still held because the 251m2 footprint remains
  far wider than the photographed body and tower/door detail is still boxy and generic.
lon: -73.2451334
lat: 44.206070249999996
eave_height_m: 7.4
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000227
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Narrowed gable-front
    church body, flat entablature with louvered/ogee top tier, triple-hung Gothic tracery and lug sills
    fix the stage-3 near-square/pyramid-cap discrepancy; still held because the 251m2 footprint remains
    far wider than the photographed body and tower/door detail is still boxy and generic.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: none; tower modelled at gable front
sculpt: sculpt.py
anchor:
  lon: -73.2451334
  lat: 44.206070249999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000836c59beae4f52c0b8978fff5d1a4640420a9e42ae4f52c0bc00a02f621a46409fa7a6c9b14f52c0fdd58805631a4640e0096245b24f52c0f96c78d55e1a4640836c59beae4f52c0b8978fff5d1a4640
  bbox:
  - -73.2452558
  - 44.2059936
  - -73.245011
  - 44.2061469
publishable: false
---

# 78000227 — Union Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Union Meetinghouse Ferrisburg: gable-front 2-story 3-bay brick American bond, ashlar limestone foundation, slate roof (Sec.7).
- Doorways topped by Gothic sash, triple-hung Gothic-arched side windows with intersecting tracery, stone lug sills.
- Two-tier frame tower with Gothic-arch openings, exact copy of fire-destroyed original; now Ferrisburg Community Church.

## Match decision

confident (named Ferrisburg Community Church, 8.3m, score 31.7 just below threshold). Chosen 9174f4fd-8191-4941-b699-49b1e00d884f score 31.7, dist 8.3m,
area 251.0m2, Overture height 19.4, name 'Ferrisburg Community Church',
evidence ['dist 8.3m']. Anchor = footprint ring vertex-mean
(-73.2451334, 44.206070249999996), never the NRHP point [-73.24534941399997, 44.20607162200008].
Footprint problem: none; tower modelled at gable front.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.4m/ridge 11.0m/tower 17.6m; Overture height 19.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 2.5,
openings_bays 3.0, features 2.5, materials_color 3.5,
footprint_fit 2.5). Identity: confident by name (Ferrisburg Community Church, 8.3m, score 31.7).
Largest discrepancy: Near-square 17.4x14.4m block loses the narrow gable-front church massing in the photo; two-tier tower gets a pyramid cap instead of flat/ogee-louvered top tier, and triple-hung Gothic tracery, twin recessed doors and stone lug sills are generic.

Stage-5 changes, addressing that discrepancy first: Near-square block narrowed to a gable-front church body (9.6 m wide) with the two-tier tower at the front; pyramid cap replaced by a flat entablature with octagonal louvered/ogee top tier; side Gothic windows given triple-hung horizontal bars, centre tracery and projecting stone lug sills; twin doors recessed in trim surrounds with Gothic sash above.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
