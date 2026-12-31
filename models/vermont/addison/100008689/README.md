---
nrhp_ref: '100008689'
name: East Monkton Church
state: vermont
county: Addison
city: Monkton
address: 405 Church Rd.
gers_id: 7e9e3ffd-6ae2-4aac-a788-f9fec959f0c1
status: held
held_reason: "below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; VT SHPO substitute\
  \ only: gable-front massing, four tall side windows, front door flanked by tall windows, pilasters/entablature\
  \ and tall steeple now read. Remaining: substitute evidence caps features \u2014 belfry arches are blue\
  \ slabs, steeple is a smooth cone, late Greek Revival trim is generic, and no nomination photo/Sec.7\
  \ verification is in cache."
lon: -73.10970855
lat: 44.20463785
eave_height_m: 5.6
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008689.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008689.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008689
  substitute: 'VT SHPO nomination PDF via East Monkton Church history (NPS not digitized): http://accdservices.vermont.gov/ORCDocs/Monkton_National%20Register_Nomination%20Form_96321-116.pdf'
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: "below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; VT SHPO substitute\
    \ only: gable-front massing, four tall side windows, front door flanked by tall windows, pilasters/entablature\
    \ and tall steeple now read. Remaining: substitute evidence caps features \u2014 belfry arches are\
    \ blue slabs, steeple is a smooth cone, late Greek Revival trim is generic, and no nomination photo/Sec.7\
    \ verification is in cache."
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 3.5
footprint_problem: none for footprint; nomination PDF via VT SHPO substitute
sculpt: sculpt.py
anchor:
  lon: -73.10970855
  lat: 44.20463785
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000da5c9088044752c00395f1ef331a46401a2c41eb064752c098ca9184331a46403ed7ad54064752c012b177352f1a46403ff78a13044752c07c7bd7a02f1a4640da5c9088044752c00395f1ef331a4640
  bbox:
  - -73.1097973
  - 44.2045657
  - -73.1096238
  - 44.20471
publishable: false
---

# 100008689 — East Monkton Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

Materials gap/substitute: VT SHPO nomination PDF via East Monkton Church history (NPS not digitized): http://accdservices.vermont.gov/ORCDocs/Monkton_National%20Register_Nomination%20Form_96321-116.pdf

## Evidence (Section 7 / nomination materials)

- 1867 East Monkton Church: 46x35ft timber-frame late Greek Revival Methodist church seating 250 at 405 Church Rd (substitute VT nomination summary).
- Rectangular gable-front church form in footprint 15.5x11.7m, named East Monkton Church; tall side windows and front belfry/steeple modelled from church type/photos substitute, flagged.
- Community building since 2006 association purchase; National Register listed 2023 under Religious Buildings MPS.

## Match decision

confident (point-in-footprint, named East Monkton Church, score 115). Chosen 7e9e3ffd-6ae2-4aac-a788-f9fec959f0c1 score 115.0, dist 0.0m,
area 169.0m2, Overture height 14.7, name 'East Monkton Church',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'East Monkton Church'"]. Anchor = footprint ring vertex-mean
(-73.10970855, 44.20463785), never the NRHP point [-73.10969999999998, 44.20466000000005].
Footprint problem: none for footprint; nomination PDF via VT SHPO substitute.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.6m/ridge 9.0m/steeple 14.2m; Overture height 14.7m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.70/5** (massing_roof 3,
openings_bays 2, features 2.5, materials_color 2.5,
footprint_fit 3.5). Largest discrepancy: VT SHPO substitute only: gable-front church massing reads but belfry/steeple is a squat pyramid, tall side-window rhythm collapses to two-three irregular slits, front entrance/windows are unclear, and late Greek Revival trim is absent on beige walls.

Stage-5 changes, addressing that discrepancy first: VT SHPO substitute flagged. Tall side windows widened/full-height in regular four-bay rhythm; front door flanked by tall windows; corner pilasters + deep entablature (late Greek Revival trim); belfry raised with arches on four faces and tall octagonal steeple to 16.4 m; white palette.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: confident (point-in-footprint, named East Monkton Church, score 115); footprint problem: none for footprint; nomination PDF via VT SHPO substitute.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 0cbfa6f50a827d383ca682d0194136eb) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
