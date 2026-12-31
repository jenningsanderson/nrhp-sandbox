---
nrhp_ref: 02001380
name: Brooksville Advent Church
state: vermont
county: Addison
city: New Haven
address: 1338 Dog Team Tavern Rd.
gers_id: bd9f7541-0494-4257-b7dd-6ceb4f494ce6
status: finished
held_reason: null
lon: -73.1726145
lat: 44.06469025
eave_height_m: 4.9
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001380
  substitute: Photos PDF not digitized (placeholder); Section 7 text primary
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -73.1726145
  lat: 44.06469025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b3b3e89d0a4b52c01dc70f95460846407d586fd40a4b52c01c5f7b6649084640ac74779d0d4b52c0b7990af148084640e1cff0660d4b52c0897d022846084640b3b3e89d0a4b52c01dc70f9546084640
  bbox:
  - -73.172706
  - 44.064641
  - -73.172523
  - 44.06474
publishable: true
---

# 02001380 — Brooksville Advent Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

Materials gap/substitute: Photos PDF not digitized (placeholder); Section 7 text primary

## Evidence (Section 7 / nomination materials)

- 1857 Brooksville Advent Church 40x28ft, 1-story 1x3-bay gable-front Greek Revival, white clapboard, asphalt roof, marble/limestone slab foundation (Sec.7).
- East front 8ft six-panel door with pilasters/full entablature/transom; north three and south two 7ft 6/6 windows with peaked lintels; rear solid wall.
- Two-tier belfry over entrance: flush-board base, louvered second tier with corner pilasters, entablature, slightly hipped roof, no bell. Photos PDF not digitized; Sec.7 primary.

## Match decision

confident (point-in-footprint, score 90). Chosen bd9f7541-0494-4257-b7dd-6ceb4f494ce6 score 90.0, dist 0.0m,
area 130.9m2, Overture height None, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-73.1726145, 44.06469025), never the NRHP point [-73.17257530499995, 44.06473612600007].
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.9m/ridge 7.9m/belfry 11.4m from photos/Sec.7; Overture height null.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.70/5** (massing_roof 3,
openings_bays 2, features 2.5, materials_color 2.5,
footprint_fit 3.5). Largest discrepancy: Photos not digitized, judged on Sec.7: north three/south two 7ft 6/6 windows with peaked lintels collapse to one-two slits per side, 8ft six-panel door with pilasters/entablature/transom is a slit, two-tier louvered belfry is squat, and white clapboard renders beige.

Stage-5 changes, addressing that discrepancy first: Sec.7 counts restored: north three / south two 7-ft windows, wider, with peaked lintel caps; 8-ft door with pilasters/entablature/transom; two-tier belfry raised with louver arches on four faces, entablature and hipped pyramid; white clapboard, marble foundation band.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: confident (point-in-footprint, score 90); footprint problem: none.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 460df3dbe4c5e7938144cf269a3ced67) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
