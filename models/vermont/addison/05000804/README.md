---
nrhp_ref: 05000804
name: Cornwall General Store
state: vermont
county: Addison
city: Cornwall
address: 2635 VT 30, Seth Warner Highway
gers_id: 50762040-033d-4c16-8287-be6288e47cd8
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Full-front porch
  with eight posts, centre store entrance flanked by large windows, paired gable windows and non-green
  chimneys improve stage 3. Remaining: identity remains weak/reassessed so footprint fit cannot pass;
  store and 2x3 addition still merge, porch brackets/balustrade/valance are thin/faint, sash are green
  slabs, and carriage barn/false passage remain absent.'
lon: -73.208666575
lat: 43.96290755
eave_height_m: 4.7
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000804.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000804.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000804
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Full-front porch
    with eight posts, centre store entrance flanked by large windows, paired gable windows and non-green
    chimneys improve stage 3. Remaining: identity remains weak/reassessed so footprint fit cannot pass;
    store and 2x3 addition still merge, porch brackets/balustrade/valance are thin/faint, sash are green
    slabs, and carriage barn/false passage remain absent.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
footprint_problem: weak match reassessed; footprint rectangle merges store, addition and porch
sculpt: sculpt.py
anchor:
  lon: -73.208666575
  lat: 43.96290755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f6515788584d52c062b4d83741fb4540fa8c55945c4d52c09c3c1ba842fb45404710f80d5d4d52c0eb9d1be43ffb454079758e01594d52c0b015d9733efb4540f6515788584d52c062b4d83741fb4540
  bbox:
  - -73.2088046
  - 43.9628434
  - -73.2085286
  - 43.9629717
publishable: false
---

# 05000804 — Cornwall General Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- c.1880 Cornwall General Store: 3x5-bay 1.5-story gable-front frame, clapboard, ashlar limestone foundation, 1-story 2x3-bay residential addition in same front plane (Sec.7).
- Full-front 1-story shed porch, eight square chamfered posts, brackets, balustrade/valance; centre store entrance, 2/2 windows, paired gable window.
- Asphalt roofs, two brick chimneys on north slope; carriage barn/shed connected by false passage are separate/merged rear volumes not modelled.

## Match decision

reassigned-assumptive: named church/town-hall candidates rejected; chosen 50762040 26.5m, 20.4x9.6m plan = store+addition+porch zone. Chosen 50762040-033d-4c16-8287-be6288e47cd8 score 13.5, dist 26.5m,
area 197.2m2, Overture height 3.6, name None,
evidence []. Anchor = footprint ring vertex-mean
(-73.208666575, 43.96290755), never the NRHP point [-73.20909981599993, 43.96301923900006].
Footprint problem: weak match reassessed; footprint rectangle merges store, addition and porch.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.7m/ridge 7.3m from 1.5 stories; Overture height 3.6m is porch/eave ML.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.30/5** (massing_roof 2.5,
openings_bays 2, features 2, materials_color 2.5,
footprint_fit 2.5). Largest discrepancy: Weak reassessed match: 3x5-bay store plus 2x3-bay addition merge, full-front shed porch with eight chamfered posts/brackets/balustrade is a thin slab on sticks, centre store entrance and 2/2 windows are irregular green shapes, chimneys render green, and carriage barn/false passage are absent.

Stage-5 changes, addressing that discrepancy first: Weak reassessed identity retained/flagged. Full-front porch thickened with fascia/valance, eight stouter chamfered-scale posts, brackets and balustrade both sections; centre store entrance widened flanked by large store windows; paired gable windows; brick chimneys (not green); carriage barn/false passage still absent, flagged.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: reassigned-assumptive: named church/town-hall candidates rejected; chosen 50762040 26.5m, 20.4x9.6m plan = store+addition+porch zone; footprint problem: weak match reassessed; footprint rectangle merges store, addition and porch.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 5aa0adccd7dd7ed1e114ab90674d22cf) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
