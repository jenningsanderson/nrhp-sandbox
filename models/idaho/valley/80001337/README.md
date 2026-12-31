---
nrhp_ref: '80001337'
name: Rice Meetinghouse
state: idaho
county: valley
city: McCall
address: NE of McCall
gers_id: 05b00353-b4c3-4ea5-8d9f-654102d77770
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.0647336
lat: 44.9293468
eave_height_m: 2.35
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001337
sculpt: sculpt.py
anchor:
  lon: -116.0647336
  lat: 44.9293468
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a04e797423045dc07cb60e0ef67646406f62484e26045dc07cb60e0ef67646406f62484e26045dc0cbbbea01f3764640a04e797423045dc0cbbbea01f3764640a04e797423045dc07cb60e0ef6764640
  bbox:
  - -116.064838
  - 44.929291
  - -116.064664
  - 44.929384
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001337 — Rice Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, Stage-5 fix).
Status held: Stage-5 fix applied, awaiting independent re-judge. JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed)

Modest hand-hewn log meeting house, approx. 60x35 ft, gabled roof, saddle-notched squared log ends, long horizontal log-framed windows (no glass, interior shutters) on north and east, door centre of south side, one open interior with log trusses, no additions. Photos (SW and NW views, 1979): low log walls, steep corrugated-metal gable roof, boarded long openings.

## Match decision

Chosen top candidate score 36.5, dist 3.5 m, area 141 m2, 13.7x10.3 m; margin over next (11.7). Footprint is somewhat smaller than the nominal 18.3x10.7 m text dimensions (approx. in text); model rooted at footprint scale, flagged. Rejected 28 m shed-sized candidate and distant blocks.
Anchor = footprint ring vertex-mean (-116.0647336, 44.9293468), never the NRHP point
(-116.06487994199995, 44.92927993700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.7x10.3 m form on footprint axes
   (u at 0°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/features
   as documented; lettering not modelled.

Heights eave 2.6 m / total 5.0 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.36, 0.27, 0.19, 1], roof [0.55, 0.56, 0.55, 1], accent [0.25, 0.19, 0.13, 1], texture log.
Gaps: Text dimensions approximate and larger than footprint; window count on north/east from text only. Mapillary not used — NPS/SHPO text and photos were sufficient.

## Stage-5 fix (2026-12-30)

Stage-5 fix: Depth inset to 9.4 m inside the too-small 13.7x10.3 m outline with low 2.35 m eave and steep 5.9 m ridge for documented 60x35 ft proportions; south boarded long openings added flanking centre door; log-course bands seated on walls; plain dark sash/boarded panels. FOOTPRINTS/anchor unchanged. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-5.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Independent judge — 80001337 — Rice Meetinghouse

Independent critical judge (did not sculpt this model). Rendered stage-3
(`rounds/stage-3.gltf`) from four rotations (azimuth 45/135/225/315) and
compared against Section 7 text and nomination photos in
`cache-tranche2-4` (Idaho SHPO form/photos for 100007007, whose NPS PDFs are
not digitized), plus the match record in README/sculpt.py. Painter ordering
and untextured wall base colour in the render obscure some openings/materials,
so opening counts and WALL/ROOF/ACCENT/TEXTURE were also read from sculpt.py
geometry. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3;
merged/assumptive footprints capped at footprint<=2.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Footprint-rooted 13.7x10.3m form is much squarer/shorter than the approx. 60x35ft (18.3x10.7m) meetinghouse, and the 2.6m eave/5.0m ridge gives a shallower roof than the steep corrugated gable in the 1979 SW/NW photos.
footprintProblem: too-small — 141m2 outline vs ~195m2 documented, length -25% (score 36.5, 3.5m; identity plausible, extent short)

Long horizontal windows north (x2) and east (x1) and centre south door follow Section 7, corner boxes suggest saddle-notched ends, log-brown/metal-grey palette is right; but log courses/corrugation are plain texture, south boarded openings in photo are absent, and proportions read as a squat shed.

## Final (stage-5 independent re-judge, 2026-12-30)

Independent re-judge (did not sculpt): rendered `rounds/stage-5.gltf` from
four rotations (azimuth 45/135/225/315) and compared against Section 7 /
SHPO text and nomination photos in `cache-tranche2-4`, plus README/sculpt.py
match record; painter ordering/untextured wall colour obscure some
openings, so counts/materials also read from sculpt.py geometry.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. PASS = mean>=3.5, none<3, footprint>=3;
merged/unsure/too-small footprints capped at footprint<=2.

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Stage-5 steepens the corrugated gable (2.35 m eave / 5.9 m ridge) and adds south boarded openings, but the 13.7x9.4 m form is still much shorter/squarer than the documented approx. 60x35 ft (18.3x10.7 m) meetinghouse; log courses/corrugation remain plain bands/colour.
footprintProblem: too-small — 141 m2 outline vs ~195 m2 documented, length -25% (score 36.5, 3.5 m); too-small cap footprint<=2
Regression: No regression vs stage-3 (3/3/3/3/2): openings improved, footprint cap unchanged.
