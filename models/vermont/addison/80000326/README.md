---
nrhp_ref: '80000326'
name: Strong, John, House
state: vermont
county: Addison
city: Addison
address: SW of Addison VT A
gers_id: 9295d639-34de-4067-bcc7-0bc91814901b
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Subordinate 1-story
  rear ell, jack-arch bands, stringcourse, glazed-brick checker, semi-elliptical fanlight with 9/9 sidelights
  and 12/12 muntins address the stage-3 second-full-mass/plain-band discrepancy with no massing regression;
  still held because Flemish-bond/jack-arch/checker patterning remains plain bands, fanlight reads disc-like,
  and footprint merges main block and ell.
lon: -73.41173306666667
lat: 44.054748
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000326
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Subordinate 1-story
    rear ell, jack-arch bands, stringcourse, glazed-brick checker, semi-elliptical fanlight with 9/9 sidelights
    and 12/12 muntins address the stage-3 second-full-mass/plain-band discrepancy with no massing regression;
    still held because Flemish-bond/jack-arch/checker patterning remains plain bands, fanlight reads disc-like,
    and footprint merges main block and ell.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: merged footprint main block + rear ell
sculpt: sculpt.py
anchor:
  lon: -73.41173306666667
  lat: 44.054748
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000139040cd5a5a52c0279b17cc040746404ed603415b5a52c0bd7acb8b02074640de37633d5a5a52c0bdf0941f02074640fb1f60ad5a5a52c01e47bdf1ff064640f63a4e76585a52c054bcdb06ff0646409e0c8e92575a52c05d86ff7403074640139040cd5a5a52c0279b17cc04074640
  bbox:
  - -73.4118197
  - 44.0546578
  - -73.411595
  - 44.0548339
publishable: false
---

# 80000326 — Strong, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- John Strong House: 5x2-bay 2-story symmetrical Flemish-bond brick, hipped roof, large brick chimneys each side, central gable pediment with semi-elliptical fanlight (Sec.7).
- 12/12 sash with rubbed-brick jack arches, high water table, brick stringcourse, glazed-brick patterns, 9/9 sidelights, 1-bay gabled entrance porch on columns/pilasters.
- Rear ell volume in footprint modelled as second mass.

## Match decision

matched (named John Strong Mansion, score 38.3, 1.7m). Chosen 9295d639-34de-4067-bcc7-0bc91814901b score 38.3, dist 1.7m,
area 217.3m2, Overture height 6.558748245239258, name 'The John Strong Mansion',
evidence ['dist 1.7m']. Anchor = footprint ring vertex-mean
(-73.41173306666667, 44.054748), never the NRHP point [-73.41161650299995, 44.054684818000055].
Footprint problem: merged footprint main block + rear ell.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/hip 9.4m; Overture height 6.56m is eave-scale.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.30/5** (massing_roof 3.5,
openings_bays 3.5, features 3.0, materials_color 3.5,
footprint_fit 3.0). Identity: matched (named John Strong Mansion, score 38.3, 1.7m).
Largest discrepancy: Hip roof, central pediment and entrance porch read, but rear ell is a second full mass and Flemish-bond/jack-arch/stringcourse/glazed-brick patterning, 9/9 sidelights and fanlight detail are plain bands and generic sash.

Stage-5 changes, addressing that discrepancy first: Rear ell lowered from a second full mass to a subordinate 1-story volume; front sash given rubbed-brick jack-arch bands, a projecting stringcourse, and an alternating glazed-brick checker pattern; entrance given a semi-elliptical fanlight and 9/9 sidelights; 12/12 muntin bars added.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
