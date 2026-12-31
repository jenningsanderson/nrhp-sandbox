---
nrhp_ref: '07000160'
name: Scampini Block
state: vermont
county: Washington
city: Barre
address: 289 N. Main St.
gers_id: 349d210a-899e-4859-bffa-66b0bbf0643a
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Granite ashlar front
  with Tuscan columns, recessed entrance, dentil/bracket cornices and central three-sash band now legible
  against brick sides. Front is narrow within the severely merged footprint, relief panels/pilasters are
  thin strips, and the internal partition remains inferred.
lon: -72.503613825
lat: 44.20202088125
eave_height_m: 11.4
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000160.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000160.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000160
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Granite ashlar
    front with Tuscan columns, recessed entrance, dentil/bracket cornices and central three-sash band
    now legible against brick sides. Front is narrow within the severely merged footprint, relief panels/pilasters
    are thin strips, and the internal partition remains inferred.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: severely merged footprint; internal partition inferred from documented 3x5 bays, flagged
sculpt: sculpt.py
anchor:
  lon: -72.503613825
  lat: 44.20202088125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000142e9a84412052c019a99c9bdb1946405503835a422052c067046564da19464086938f383f2052c00303ad65d719464010f0ff3e3e2052c0b5311b09d9194640387705ec342052c0138dff4cce194640e69b23e1312052c0e7c75f5ad4194640bac21616372052c0556b6116da194640a3f611ae362052c0d1860d60db194640bac21616372052c0188ff74fdc194640a9fe9cdd352052c05f077360de1946401f6ee23f382052c09f0436e7e01946400da43094382052c0cf746506e0194640abb7616f3d2052c03dbc427ae51946400941fd1d402052c0e6f8b2fee0194640b0ca85ca3f2052c0e712584ae019464091a80650422052c02a9ec431dc194640142e9a84412052c019a99c9bdb194640
  bbox:
  - -72.5040499
  - 44.2016083
  - -72.5030444
  - 44.2023156
publishable: false
---

# 07000160 — Scampini Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1904 Italianate three-story 3x5-bay commercial brick block, granite facade, flat roof, granite foundation (Section 7).
- West front: dentiled mid cornice on granite pilasters and two polished Tuscan columns flanking recessed central entrance; grey quarry-faced ashlar above; heavy bracketed top cornice.
- 2nd/3rd story central band of three 1/1 sash flanked by singles, relief granite panels, round-arch 3rd-story flankers; brick side elevations 5 bays. Photos PDF placeholder; text only.

## Match decision

assumptive within merged footprint: 349d210a (2701m2) covers Scampini Block plus neighbours/additions; 3x5-bay block modelled at west portion of footprint. Chosen 349d210a-899e-4859-bffa-66b0bbf0643a score 36.4, dist 3.6m,
area 2700.8m2, Overture height 7.9, name None,
evidence ['dist 3.6m']. Anchor = footprint ring vertex-mean
(-72.503613825, 44.20202088125), never the NRHP point [-72.50404968899994, 44.20207890300003].
Footprint problem: severely merged footprint; internal partition inferred from documented 3x5 bays, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 11.4m flat from 3 tall stories; Overture height 7.9m is merged-mass ML.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.2 (massing/roof 2.5, openings/bays 2, features 2, materials/color 2, footprint fit 2.5). Largest discrepancy: Granite Italianate front is not legible: Tuscan columns and recessed entrance sit on a long side, dentiled/bracketed cornices are thin strips, central three-sash band with round-arch flankers and relief panels is absent, and 5-bay brick sides have sparse irregular X windows. Uniform beige loses granite facade vs brick sides; partition inside severely merged footprint is inferred. Photos placeholder, judged on Section 7.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Gave the west front its granite ashlar face (cream panel) over brick side elevations, enlarged the polished Tuscan columns with an entablature over the recessed central entrance, added dentil/bracket rows at both cornices, the central three-sash band with round-arch flankers on both upper stories, relief panels and corner pilasters; side sash are now arched and wider. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
