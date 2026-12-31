---
nrhp_ref: '73000529'
name: Mermaid Tavern
state: delaware
county: new_castle
city: Newark
address: NE of Newark on DE 7
gers_id: 8caff83f-a73b-426c-afae-ee589b30a192
overture_version: 2
status: held
lon: -75.6944349857143
lat: 39.74277852857143
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000529.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000529.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000529
anchor:
  lon: -75.6944349857143
  lat: 39.74277852857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003892ba5370ec52c0cc8e9e6c14df43407ef0901873ec52c0ee44a40117df4340dcad765e74ec52c0d8e033c813df434025523f1471ec52c015a930b610df43403733fad170ec52c05c55f65d11df4340a8305b5771ec52c068171dda11df43403892ba5370ec52c0cc8e9e6c14df4340
  bbox:
  - -75.6946026
  - 39.7426975
  - -75.6943559
  - 39.7428896
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000529 — Mermaid Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (unjudged).

## Evidence

Section 7: 'two-story stone structure with a frame addition'; 'log house was rebuilt in stone around 1725 to form the first section of the building and was enlarged circa 1750 and in the early nineteenth century'; 'exterior stone has been covered with stucco'; 'older two-story stone section is composed of two bays, with irregular fenestration. This section has been extended by a three-bay frame wing of similar proportions. To the rear is a frame lean-to wing that extends the roofline of the main structure'; 'most of the windows are glazed with six-over-six sash, except in the south end wall where each sash is single-pane'. Photo viewed: stucco gable end with door under small hood porch and attic window, long facade with stucco two-bay section then frame three-bay wing under one gable roof, end chimney.

## Match decision

Top candidate chosen: exact name, score 60.9, dist 4.1 m. Identity confident. Footprint main rectangle plus small ESE projection (lean-to/porch zone); Mermaid Professional Center candidate rejected by name/use and distance. Stone/frame split placed with stone at the WNW (u+) end per photo; split point inferred from bay counts.

Chosen GERS 8caff83f-a73b-426c-afae-ee589b30a192 v2, score 60.9, dist 4.1 m,
area 226.2 m2, Overture height 3.911740779876709, name 'Mermaid Tavern',
evidence ['dist 4.1m', "name-sim 1.00 'Mermaid Tavern'"]. NRHP point [-75.69443456799996, 39.742890198000055] (never the anchor).
Anchor = footprint ring vertex-mean (-75.6944349857143, 39.74277852857143), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Main u-4.0..13.0 v-6.6..6.2 two-story gable axis u, eave 6.4 ridge 9.2; five front bays (2 stone + 3 frame), gable-end door with hood, lean-to projection u-7.1..-4.0 v3.6..6.2, chimneys at junction and frame end.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands, cornices,
   chimneys/dormers/porches as documented; lettering not modelled.
   Stage-3 saved from the final build, so stage-3 = candidate exactly.

Heights: eave 6.4 m, total 9.2 m. Eave 6.4 m, ridge 9.2 m (two stories) from photo; Overture height 3.91 m is below eave, not used.

## Uncertainties

Unseen elevations follow the documented bay rhythm. Inferred block splits,
porch projections beyond the outline, and any tower/split positions noted in
the match decision are labelled inferences, not surveyed fact. Anchor
unverified. Held pending independent judge.

5. Stage-5 fix (judge HELD 3.20; largest discrepancy: rear lean-to absorbed
   into full-height deep main block): main two-story block narrowed to
   17.0 x 8.0 m (length ~twice gable width, per photo); rear 4.8 m of the
   footprint is now the one-story frame lean-to (trim/siding, 3.0 m eave)
   whose shed roof continues the main rear slope, extending the roofline as
   Section 7 describes. Gable-end door/attic/window positions remapped to the
   8 m end wall, lean-to rear/end windows added, white frame wing
   distinguished from stuccoed stone section, chimneys reseated on the new
   ridge line. Five front bays unchanged. Render checked vs photo: lean-to
   roofline extension reads. `rounds/stage-5.gltf` = candidate
   (byte-identical).

## Judge reviews

# Judge review — 73000529 (Delaware New Castle tranche NJ7, wave 2)

Separate critical judge; did not sculpt this model. Evidence: README.md, sculpt.py,
cached nomination Text/Photos PDFs (cache-NC8), and candidate.gltf rendered with
pipeline/render_gltf_png.py into judge-scratch-NJ7/73000529-render.png.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.0/3.5/3.0/3.0/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Rear frame lean-to is absorbed into a full-height, overly deep main block instead of a one-story roofline extension.
footprintProblem: none

## Justification
Massing/roof 3.0: two-story gabled long block is present, but at 17.0x12.8 m it is too deep/short versus the photo proportions (length about twice gable width) because the rear lean-to zone is modelled full height; the small ESE projection does not substitute for the lean-to. Openings/bays 3.5: five front bays (2 stone + 3 frame) and gable-end door/attic window match, though stone-section fenestration is regularised despite text saying irregular. Features 3.0: door hood, junction/end chimneys and cornice band present, simplified. Materials/color 3.0: uniform stucco tan — the white frame/siding wing vs stuccoed stone section visible in the photo is not distinguished beyond a junction strip. Footprint fit 3.5: exact name 4.1 m away, footprint area filled, but internal depth allocation is wrong as above.

Identity confidence: high — exact Overture name 'Mermaid Tavern', dist 4.1 m; Mermaid Professional Center correctly rejected.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.0/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Lean-to shed-roof/main-roof junction is geometrically messy in render (triangular plane artifacts, chimney piercing slope) and stone/frame distinction barely reads.
footprintProblem: none
Justification: candidate.gltf byte-identical to rounds/stage-5.gltf (md5 verified); rendered to judge-scratch-NR5/73000529.png vs cache-NC8 photo. Stage-5 fix addressed prior largest discrepancy: main block narrowed to 17.0x8.0 m (length ~twice gable width) and rear 4.8 m is now one-story frame lean-to whose shed roof extends the rear roofline per Section 7; white frame wing distinguished in code, five front bays (2 stone + 3 frame) and gable-end door/attic window retained with no opening regression. Held just below bar on features/render quality: door hood and chimneys simplified, lean-to fenestration sparse/invented, roof-plane intersections untidy. Footprint exact name 4.1 m, area filled with correct depth allocation now. Identity: high, exact name 'Mermaid Tavern'; Mermaid Professional Center correctly rejected.
