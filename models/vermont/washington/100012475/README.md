---
nrhp_ref: '100012475'
name: Ward 5 School
state: vermont
county: Washington
city: Barre City
address: 4 Humbert Street
gers_id: dc69735e-b832-499a-818f-34cdf9b3a30e
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Entrance pavilion
  rebuilt legibly with columns, pediment disc, arched window and steps; belt course/pilasters and wider
  sash help. Front elevation renders part cream/part brick and brick/fenestration remain assumed without
  nomination text (PDFs placeholders).
lon: -72.51256075
lat: 44.201847425
eave_height_m: 9.8
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012475.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012475.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012475
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Entrance pavilion
    rebuilt legibly with columns, pediment disc, arched window and steps; belt course/pilasters and wider
    sash help. Front elevation renders part cream/part brick and brick/fenestration remain assumed without
    nomination text (PDFs placeholders).
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 2.5
  - 3.5
footprint_problem: duplicate-GERS trap resolved in favour of Ward 5; materials/fenestration inferred without
  nomination text, flagged
sculpt: sculpt.py
anchor:
  lon: -72.51256075
  lat: 44.201847425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004208c897d02052c0cef5227fd51946400fa8ed15cc2052c0c481ebe5d219464009336dffca2052c0219221c7d61946403d934781cf2052c09746825fd91946404208c897d02052c0cef5227fd5194640
  bbox:
  - -72.5127315
  - 44.2017486
  - -72.51239
  - 44.2019462
publishable: false
---

# 100012475 — Ward 5 School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute Preservation Trust of Vermont / Downstreet summaries via web search 2026-12-30.
- 1901 Ward 5 School, four classrooms plus principal's office, cafeteria and gym; served Barre granite-immigrant neighbourhood until 1995 consolidation; rehabilitated 2023-25 as nine apartments.
- Rectangular 24x14m footprint, tall two-story school mass; brick assumed period-typical for Barre ward school and flagged; central entrance pavilion inferred.

## Match decision

confident (nearest footprint 3.1m at 4 Humbert St; same GERS also claimed by Woodbury Graded School whose NRHP point erroneously falls in Barre - that claim rejected, see index). Chosen dc69735e-b832-499a-818f-34cdf9b3a30e score 36.9, dist 3.1m,
area 336.0m2, Overture height 13.4, name None,
evidence ['dist 3.1m']. Anchor = footprint ring vertex-mean
(-72.51256075, 44.201847425), never the NRHP point [-72.51253999999994, 44.201940000000036].
Footprint problem: duplicate-GERS trap resolved in favour of Ward 5; materials/fenestration inferred without nomination text, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 9.8m/ridge 13.0m from tall 2 stories; Overture height 13.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.6 (massing/roof 3, openings/bays 2.5, features 2, materials/color 2, footprint fit 3.5). Largest discrepancy: Tall two-story school mass reads, but inferred central entrance pavilion is a warped blank wedge, windows are sparse bowtie shapes, and beige walls contradict the assumed brick (itself flagged as inferred without nomination text). Duplicate-GERS trap is resolved for Ward 5, but materials/fenestration are unverified. Nomination PDFs are placeholders.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Rebuilt the warped entrance wedge as a legible pavilion with columns, entablature, pediment disc, arched upper window, side lights and steps, added belt course and corner pilasters, widened the tall school sash, and deepened the (flagged, assumed) brick with dark glass. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
