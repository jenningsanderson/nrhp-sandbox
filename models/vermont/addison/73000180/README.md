---
nrhp_ref: '73000180'
name: Ripton Community House
state: vermont
county: Addison
city: Ripton
address: On VT 125
gers_id: 332220bb-575f-4ba7-8318-a8ce351d85d7
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Two-tier louvered
  tower with two-stage spire and large triple-hung windows improve stage 3. Remaining: recessed columned
  portal with pediment sits on the long side elevation, not under the gable front as in the photo, so
  the defining front composition does not read; side entrances are faint blue slabs and weathervane is
  absent.'
lon: -73.03716575
lat: 43.975078975
eave_height_m: 5.2
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000180
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Two-tier louvered
    tower with two-stage spire and large triple-hung windows improve stage 3. Remaining: recessed columned
    portal with pediment sits on the long side elevation, not under the gable front as in the photo, so
    the defining front composition does not read; side entrances are faint blue slabs and weathervane
    is absent.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3.5
  - 3
footprint_problem: none; footprint 17.6x13.2m vs documented 50x40ft
sculpt: sculpt.py
anchor:
  lon: -73.03716575
  lat: 43.975078975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006ebf7cb2624252c095038761d1fc4540aa398abd614252c0a3c3e85eccfc454094a46b265f4252c00841a264cdfc4540582a5e1b604252c08e401768d2fc45406ebf7cb2624252c095038761d1fc4540
  bbox:
  - -73.037274
  - 43.9749869
  - -73.0370575
  - 43.9751711
publishable: false
---

# 73000180 — Ripton Community House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Ripton Community House: large 1-story 40x50ft, stone block foundation, narrow clapboards, asphalt gable roof, two-tier tower with louvered openings (Sec.7).
- Main south elevation divided by four pilasters framing recessed entrance portal with columns; 1-story rectangular side entrances; moulded pediment.
- Four large 12/12 triple-hung windows.

## Match decision

confident (named Ripton Community House, score 43.2, 21.8m). Chosen 332220bb-575f-4ba7-8318-a8ce351d85d7 score 43.2, dist 21.8m,
area 231.8m2, Overture height 10.8, name 'Ripton Community House',
evidence ['dist 21.8m', "name-sim 1.00 'Ripton Community House'"]. Anchor = footprint ring vertex-mean
(-73.03716575, 43.975078975), never the NRHP point [-73.03679041199996, 43.975055173000044].
Footprint problem: none; footprint 17.6x13.2m vs documented 50x40ft.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.2m/ridge 8.6m/tower 13.2m; Overture height 10.8m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 3,
openings_bays 2, features 2, materials_color 2.5,
footprint_fit 3). Largest discrepancy: Two-tier tower is squat with no concave spire/weathervane, recessed entrance portal with columns and four pilasters is absent/flat, four large 12/12 triple-hung windows collapse to two irregular openings, and moulded pediment/side entrances are blank.

Stage-5 changes, addressing that discrepancy first: Four large triple-hung windows widened/full-height; recessed portal opened up (solid portal box removed) with stouter columns, wider pilasters, entablature+moulded pediment; side entrances added; two-tier tower raised with louver arches on all faces both tiers and two-stage concave-read spire to 15.4 m; stone foundation band.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: confident (named Ripton Community House, score 43.2, 21.8m); footprint problem: none; footprint 17.6x13.2m vs documented 50x40ft.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 c3e45035e19c9e7121c11ec2cd79575b) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
