---
nrhp_ref: '79000216'
name: Strong, Samuel Paddock, House
state: vermont
county: Addison
city: Vergennes
address: 82 W. Main St.
gers_id: d3390fbb-bea4-43b3-847e-27a4bbbc9d72
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Symmetrical 1.5-story
  3-bay wings on one front plane, Greek-fret pilaster blocks, denticulated cornice and triangular tympanum
  light fix the stage-3 offset-wing/disc discrepancy; still held because wing span remains ~36m in a merged
  T footprint, side/rear elevations are largely blank, and shutters/fret barely read.
lon: -73.26126790833334
lat: 44.16138885833333
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000216.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000216.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000216
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Symmetrical 1.5-story
    3-bay wings on one front plane, Greek-fret pilaster blocks, denticulated cornice and triangular tympanum
    light fix the stage-3 offset-wing/disc discrepancy; still held because wing span remains ~36m in a
    merged T footprint, side/rear elevations are largely blank, and shutters/fret barely read.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.5
footprint_problem: merged footprint main+wings+rear volumes; partition inferred
sculpt: sculpt.py
anchor:
  lon: -73.26126790833334
  lat: 44.16138885833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000006297f26bb55052c003475dc6a81446401d1d5723bb5052c089eaad81ad1446407c670f0fbc5052c0b44181d2ab144640a05a33e8ba5052c0d84baebdaa14464094675e0ebb5052c0b547b945aa144640fb1e9a1eb95052c050e4a48ba8144640965929a9b85052c05673caeda8144640618e1ebfb75052c01b199aa1a7144640247035fcb85052c0112f9974a514464043d7cfacb65052c0f4d9a61da314464086b58c2fb55052c0e1aafc7ca514464097790668b65052c081b63066a61446406297f26bb55052c003475dc6a8144640
  bbox:
  - -73.2614782
  - 44.1612279
  - -73.2610587
  - 44.161545
publishable: false
---

# 79000216 — Strong, Samuel Paddock, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Samuel Paddock Strong House: T-plan post-and-beam nogged brick, clapboard, slate gable roofs; 2.5-story main mass flanked by symmetrical 1.5-story 3-bay wings (Sec.7).
- Greek Revival corner pilasters with Greek fret, plain entablature/denticulated cornice, pedimented gable front with triangular glazed tympanum light.
- Original 6/6 sash with functional louvered shutters; wings same detailing simplified. Now Strong House Inn.

## Match decision

matched (named Strong House Inn, score 37.2, 16.8m). Chosen d3390fbb-bea4-43b3-847e-27a4bbbc9d72 score 37.2, dist 16.8m,
area 425.3m2, Overture height 9.4, name 'Strong House Inn',
evidence ['dist 16.8m', "name-sim 0.56 'Strong House Inn'"]. Anchor = footprint ring vertex-mean
(-73.26126790833334, 44.16138885833333), never the NRHP point [-73.26086720399996, 44.161428847000025].
Footprint problem: merged footprint main+wings+rear volumes; partition inferred.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 9.8m from 2.5 stories; Overture height 9.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3.0,
openings_bays 3.0, features 2.5, materials_color 3.5,
footprint_fit 2.5). Identity: matched (named Strong House Inn, score 37.2, 16.8m).
Largest discrepancy: Wings are offset/asymmetric in plan and span about 40m, contradicting symmetrical 1.5-story 3-bay wings flanking the 2.5-story main mass; Greek fret pilasters, denticulated cornice, triangular tympanum light and louvered shutters are plain bands/generic windows.

Stage-5 changes, addressing that discrepancy first: Offset asymmetric wings replaced by symmetrical 1.5-story wings on the same front plane flanking the 2.5-story main mass, each with a regular 3-bay front, eyebrow upper windows and louvered shutters; Greek-fret blocks on the corner pilasters, denticulated cornice row, and a true triangular glazed tympanum light replacing the disc. Wing span reduced from ~40 m to 36 m; footprint remains a merged T.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
