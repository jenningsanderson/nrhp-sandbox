---
nrhp_ref: '73000198'
name: Barre City Hall and Opera House
state: vermont
county: Washington
city: Barre
address: 12 N. Main St.
gers_id: a69cd7bb-cd6b-43f7-b032-5f5c02822639
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Towering three-story
  arch frontispiece with recessed entrance, balcony, fanlight disc and pediment band rebuilt; rusticated
  stone first story under brick upper stories. Side elevation renders cream, attic story/bracketed cornice
  weak, and rear opera-house mass is undifferentiated.
lon: -72.501944225
lat: 44.196754875
eave_height_m: 15.6
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000198.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000198.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000198
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Towering three-story
    arch frontispiece with recessed entrance, balcony, fanlight disc and pediment band rebuilt; rusticated
    stone first story under brick upper stories. Side elevation renders cream, attic story/bracketed cornice
    weak, and rear opera-house mass is undifferentiated.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3.5
  - 3
  - 3
footprint_problem: footprint includes rear opera-house mass; modelled as single 4-story block with arch
  frontispiece
sculpt: sculpt.py
anchor:
  lon: -72.501944225
  lat: 44.196754875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b7f75f9d192052c0194c0d7e2c194640a56f2dee1a2052c0983a23a534194640adbab31b222052c00a16e2ec31194640fb29e9bc212052c07ca3b1513119464071b66fa4222052c0abcb290131194640e9482eff212052c0847291312d194640e32fd230212052c0ef0edf782d194640c619c39c202052c02043c70e2a194640b7f75f9d192052c0194c0d7e2c194640
  bbox:
  - -72.5021144
  - 44.196596
  - -72.5015634
  - 44.1969191
publishable: false
---

# 73000198 — Barre City Hall and Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- Four-story rectangular City Hall and Opera House, stone foundation, flat roof, Beaux-Arts classicism (nomination description).
- East main elevation: towering three-story archway with recessed iron entrance, arcade of small round-arched windows, balcony with wrought-iron railing, art-glass fanlight, stone pilasters and pediment inscribed City Hall.
- First story rusticated stone, upper stories brick with stone trim, round-arched/circular windows, shallow fourth attic story behind moulded belt course, bracketed metal cornice.

## Match decision

confident (named Barre City Hall, 16.4m, score 39.9). Chosen a69cd7bb-cd6b-43f7-b032-5f5c02822639 score 39.9, dist 16.4m,
area 1042.9m2, Overture height None, name 'Barre City Hall',
evidence ['dist 16.4m', "name-sim 0.65 'Barre City Hall'"]. Anchor = footprint ring vertex-mean
(-72.501944225, 44.196754875), never the NRHP point [-72.50229185699999, 44.19688185500007].
Footprint problem: footprint includes rear opera-house mass; modelled as single 4-story block with arch frontispiece.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 15.6m flat from 4 stories incl. attic; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.5 (massing/roof 3, openings/bays 2.5, features 2, materials/color 2, footprint fit 3). Largest discrepancy: East frontispiece is a warped wedge: towering three-story archway, recessed iron entrance, balcony, art-glass fanlight and inscribed pediment are absent, round-arched/circular windows become bowtie slots, and rusticated stone first story renders as an X-pattern band. Beige loses brick upper stories with stone trim; attic story and bracketed cornice are weak.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Rebuilt the warped frontispiece wedge as a towering three-story arch with recessed iron entrance, art-glass fanlight disc, balcony with railing, inscribed pediment band and stone pilasters; rusticated stone first story (cream with groove bands) under brick upper stories, round-arched and circular windows, and bracketed cornice. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
