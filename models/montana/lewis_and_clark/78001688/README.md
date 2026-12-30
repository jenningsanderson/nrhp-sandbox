---
nrhp_ref: '78001688'
name: Wassweiler Hotel and Bath Houses
state: montana
county: Lewis and Clark
city: Helena
address: W of Helena on U.S. 12
gers_id: d481ed87-bdd0-4141-a96f-bf9ebb712785
status: finished
publishable: true
held_reason: null
lon: -112.10602388888888
lat: 46.597463777777776
eave_height_m: 3.4
total_height_m: 6.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001688.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001688.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001688
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.10602388888888
  lat: 46.597463777777776
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000865451bcca065cc057056a31784c4740d525e318c9065cc07c43e1b3754c4740948444dac6065cc0ab5fe97c784c47408e791d71c8065cc0e529abe97a4c474046cd57c9c7065cc03e4162bb7b4c4740706072a3c8065cc0cc99ed0a7d4c474099d9e731ca065cc0c710001c7b4c474040c23060c9065cc0d9af3bdd794c4740865451bcca065cc057056a31784c4740
  bbox:
  - -112.106124
  - 46.597342
  - -112.105887
  - 46.597566
  index_anchor_offset_m: 15.84
---

# Wassweiler Hotel and Bath Houses — NRHP 78001688 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
iterations 1/2/3 are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `d481ed87-bdd0-4141-a96f-bf9ebb712785`
- Anchor (sculpt origin): lon -112.10602388888888, lat 46.597463777777776 — verified
  footprint-ring vertex mean from `models/model-anchors.json`
  (footprint source: conflation/montana-review-queue.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 3.4 m, total 6.75 m. Eave 3.4m/ridge 6.75m from index; one-story brick hotel proportions from 1978 photos.
- Materials: Red brick walls, dark shingle roofs, pale fieldstone foundation/porch, dark glass.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001688.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001688.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001688

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "ONE-story red brick hotel on fieldstone foundation, steep gable roof"
> "L-shaped older part + lower gabled east/rear addition + shed-roof west addition"
> "wood porch across front (south), segmental-arched 2/2 & 6/6 double-hung windows with carved wood caps"
> "FOUR brick chimneys, north addition doors (porch gone), no north windows except basement door"

## Improvements by stage

Stage 1 main steep gable + east wing + west shed. Stage 2 south porch/posts, arched windows, four chimneys, north door. Stage 3 foundation band, porch rail, carved caps.

## Gaps / labelled inference

- Separate rubble-stone bathhouse (2nd contributing building) excluded — not in matched footprint.
- East/west addition roof steps approximated; porch modelled across SE front only per 1978 photo.
- Colours estimated (B/W photos; text says red brick).

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Material identity fixed: wall material now carries red-brick baseColorFactor with light brick pattern (was rendering plain tan), native fieldstone foundation band + course line + brick water table on all three parts, four brick chimneys rebuilt in wall (red brick) material with trim caps, segmental-arch windows and brick belt courses re-read on the south front. Separate bathhouse still excluded (not in footprint). `candidate.gltf` is now stage 5; iteration 5 rendered.

## Judge reviews

# 78001688 Wassweiler Hotel and Bath Houses — independent blind critical judge (stage 4)

- Sculptor: d17596af-251b-4edc-a79d-4338d74b9f23
- Judge: 188c6d7c-979f-44d1-ae55-f89a9674aee7 (different agent; blind — sculptor README/self-assessment not read)
- Evidence: nomination text/photo where digitized (labelled text-only/not-digitized where not), county index evidence, candidate.gltf bounds (21.1x19.2m bbox, h7.5m; 824 tris), sculptor iteration 3, judge-rendered iteration 4 (judge) (4 views).
- Rubric (each /5): Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail.
- Pass bar: footprint >= 3, no category < 3, mean >= 3.5.

| Footprint | Massing | Roof | Facade | Identity | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.5 | 3.5 | 2.5 | 3.30 | **FAIL** |

One-story steep-gable hotel, front wood porch, segmental-arch windows and four chimneys match the text; separate bathhouse correctly excluded from this footprint. Identity material fails: documented red brick on native fieldstone foundation renders as plain tan stucco-like walls with no brick/fieldstone separation, so the building does not read as the red-brick hotel.

**Largest fix:** Apply red-brick wall material with native fieldstone foundation band (and brick chimneys) so material identity matches the nomination.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: iteration 5 + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.5 / 3.5 / 4.0 / 3.5 (mean 3.60)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Red-brick identity, brick chimneys, porch and segmental openings now match nomination; fieldstone band partly obscured by porch.
- Verdict: **PASS**

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78001688 Wassweiler Hotel and Bath Houses - manual review**

Sources actually read/viewed: Text continuation sheets 1-2; Photos pp.1 (bathhouse),3 (house rear N/W),5 (south fronts).
Nomination Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001688.pdf
Nomination Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001688.pdf
Script: pipeline/manual/78001688.py (bespoke; _batch2_builder footprint-rooted)
Renders: render1, render2 ()

### Render vs photo iteration
Render1: fan gable roof over L plan read as flat single slope, chimneys off-ridge. Render2: explicit NE-SW axis still flat; iteration3 true steep gable prism + chimneys relocated onto prism ridge. Front porch across SE front, arched openings, stone foundation match Photos p.5; bathhouse excluded (separate building, not footprint) and labeled.

Remaining gaps/mismatch: see bestModel.gaps and bestModel.footprintMismatch in
models/montana/by-gers/<gers>/metadata.json. Colours estimated where photos are
B/W and text is silent. No photo textures, no generic generator.

### Independent review (render3) — FIXED/PASS

Render2 single prism over the L-plan bbox covered both empty notches and read as one huge slope. Rebuilt as two block roofs in footprint local axes (south main block ridge NE-SW + rear/east wing slightly lower, per text) plus SE cross-gable over the porch (Photos p.5); chimneys 2 per ridge; openings as panels. Render3 (az35) vs Photos pp.3,5: two masses, cross-gable, porch, 4 chimneys match. Bathhouse still excluded/labeled.
Renders: render3 added; metadata iterations/renders/bytes updated by rerun.
