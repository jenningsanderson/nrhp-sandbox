---
nrhp_ref: '78003202'
name: Addison Baptist Church
state: vermont
county: Addison
city: Addison
address: jct. of VT 22A and VT 17
gers_id: 591e65d6-235f-4ab2-b870-a626ac8e3e5b
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Main church split
  from lower narrower 1962 rear ell, two-stage chamfered spire with ball finial and pilaster-bay side
  elevations fix the stage-3 merged-block/squat-pyramid discrepancy; still held because the spire remains
  squat/tiered against the photo, rear-ell entablature framing reads skeletal (regression), and footprint
  merges main block and ell.
lon: -73.30285745
lat: 44.08867775
eave_height_m: 7.2
total_height_m: 17.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78003202.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78003202.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78003202
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Main church split
    from lower narrower 1962 rear ell, two-stage chamfered spire with ball finial and pilaster-bay side
    elevations fix the stage-3 merged-block/squat-pyramid discrepancy; still held because the spire remains
    squat/tiered against the photo, rear-ell entablature framing reads skeletal (regression), and footprint
    merges main block and ell.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: footprint rectangle merges main block and rear ell zone
sculpt: sculpt.py
anchor:
  lon: -73.30285745
  lat: 44.08867775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000262122e645352c0a3f7d73c580b46404cf26d0b605352c03e3267c7570b4640c92a5bda5f5352c0602aec585b0b46407f9afffc635352c0c5ef5cce5b0b46400262122e645352c0a3f7d73c580b4640
  bbox:
  - -73.3029895
  - 44.0886163
  - -73.3027254
  - 44.0887392
publishable: false
---

# 78003202 — Addison Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- 1816 Addison Baptist Church: large 2-story rectangular post-and-beam clapboard, stone foundation, 3 bays wide x 3 wider bays deep, panelled pilasters, full entablature/pediment (Sec.7).
- Three-tier tower: cubical clapboard first stage on ridge, flushboard second stage with louvered panels, chamfered tapering square slate spire with ball finial.
- 1962 rear clapboard gable ell; basement 10-light windows.

## Match decision

confident (named Addison Baptist Church, score 41.1, 23.9m). Chosen 591e65d6-235f-4ab2-b870-a626ac8e3e5b score 41.1, dist 23.9m,
area 246.0m2, Overture height 10.8, name 'Addison Baptist Church',
evidence ['dist 23.9m', "name-sim 1.00 'Addison Baptist Church'"]. Anchor = footprint ring vertex-mean
(-73.30285745, 44.08867775), never the NRHP point [-73.30254006199993, 44.08845500500007].
Footprint problem: footprint rectangle merges main block and rear ell zone.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 10.8m/spire 17.8m; Overture height 10.8m is ridge.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.00/5** (massing_roof 3.0,
openings_bays 2.5, features 3.0, materials_color 3.5,
footprint_fit 3.0). Identity: confident (named Addison Baptist Church, score 41.1, 23.9m).
Largest discrepancy: 20.2m block merges main church and 1962 rear ell; signature spire is a short squat pyramid with no chamfered taper or ball finial, panelled pilaster bays/entablature and tall 15/15 side windows over basement 10-light windows are absent.

Stage-5 changes, addressing that discrepancy first: 20.2 m merged block split into the main church and a lower, narrower 1962 rear ell in trim/clapboard material; squat pyramid replaced by a two-stage chamfered tapering spire with ball finial; side elevations rebuilt as panelled pilaster bays under a projecting entablature with tall 15/15 windows over basement 10-light windows.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
