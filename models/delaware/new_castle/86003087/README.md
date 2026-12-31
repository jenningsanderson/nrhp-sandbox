---
nrhp_ref: '86003087'
name: Eastburn, Davis, Farm
state: delaware
county: new_castle
city: Newark
address: Corner Ketch Rd. SE of Wilmington-Landenberg Rd.
gers_id: 230fadde-941a-4856-9331-963d6676f9ed
overture_version: 2
status: finished
lon: -75.73650568461538
lat: 39.746998576923076
eave_height_m: 9.2
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003087
anchor:
  lon: -75.73650568461538
  lat: 39.746998576923076
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000009a01d30e24ef52c03e9e4c929ddf43407ca070d124ef52c0579e9b919cdf4340dcf0603024ef52c051fb08579bdf4340657be35a23ef52c0574277499cdf43400cee62f522ef52c09318a99c9bdf4340b39190ed21ef52c0df5394a69cdf434036cf6cb221ef52c039cda7339cdf4340ba579c2020ef52c0fd6607019edf434054a3fc4921ef52c09cc827bfa0df43403082c64c22ef52c0cc3857de9fdf4340d6daa09b22ef52c0bab3c068a0df4340acb1df6e24ef52c08bd9379c9edf43409a01d30e24ef52c03e9e4c929ddf4340
  bbox:
  - -75.7366222
  - 39.7469281
  - -75.7363359
  - 39.7470931
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003087 — Eastburn, Davis, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7 + Photos 27 (dwelling from west),28 (barn, not modelled),29 (tenant house, not modelled) viewed. Farm: c.1825 barn, c.1850 dwelling, stone tenant house, five outbuildings, eight contributing; modelled building is the main house: 'three story, double pile, stuccoed stone building with a pyramidal roof that is crowned by a flat-roofed belvedere. The facade has a symmetrical, four bay arrangement with two center doors... Six-over-six sash windows light the first and second floors, while the upper story has three-over-three sash eyebrow windows. A two bay, shed-roofed porch with four square columns shelters the two facade entrances. A two story, hip-roofed service wing extends from the rear.' Photo 27: pale stucco, shallow pyramidal roof, square belvedere, centre porch, chimneys at side.

Match decision: REASSIGNED from top candidate: top 85541ea1 (score 53.3, 16.7 m, 105.4 m2, unnamed) rejected by size/name as tenant house/outbuilding, not the principal dwelling. Chosen named house candidate 'David Eastburn Farm', class house, 253.6 m2, over equally-scored named barn candidate 00f68dd7 (243.5 m2, class barn) as the principal dwelling; barn/tenant house/outbuildings not modelled (complex rule). Identity confident for house; footprint merges main block, porch bulge and rear service wing.
Chosen GERS 230fadde-941a-4856-9331-963d6676f9ed v2, score 47.1, dist 100.6 m,
area 253.6 m2, Overture height 5.227991580963135, name 'David Eastburn Farm', class 'house',
evidence ['polygon-overlap 1.00 of footprint', "name-sim 0.68 'David Eastburn Farm'"]. NRHP point [-75.73525323683505, 39.747340444982] (never the anchor).
Anchor = footprint ring vertex-mean (-75.73650568461538, 39.746998576923076), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: Three-story stuccoed-stone double-pile house, four-bay SW facade with two centre doors and columned shed porch, eyebrow third story, shallow pyramidal roof with flat-roofed belvedere, two-story hip-roofed rear service wing.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   battens/quoins/cupolas/porch as documented; lettering not modelled.

Heights: eave 9.2 m, total 13.9 m. Eave 9.2 m, pyramidal roof to 12.0 m belvedere base, belvedere to 13.9 m total from Photo 27 proportions (three stories+eyebrow); Overture height 5.23 m is far below eave, not used.
Uncertainties: Porch depth in footprint bulge (~5 m) is over-deep vs Photo 27; modelled at 2.2 m. Rear-wing fenestration and side bays inferred; barn/tenant house excluded.

## Judge reviews

# Judge — 86003087

Final scores: 3.5/4.0/3.5/4.0/3.5 = 3.7
Verdict: PASS
Largest discrepancy: Belvedere is oversized (about 4 m square) and chimneys pierce the pyramidal roof slope instead of sitting at the side walls.
footprintProblem: none

Massing/roof 3.5: three-story double-pile block, shallow pyramidal roof, flat-roofed belvedere, two-story hip-roofed rear service wing and centre shed porch all present; belvedere too wide versus Photo 27. Openings/bays 4.0: symmetrical four-bay facade, two centre doors, six-over-six rhythm and eyebrow third-story windows match text/photo; side/rear bays inferred but regular. Features 3.5: four square porch columns, cornice/plinth bands; chimney placement is the main silhouette error. Materials/color 4.0: pale stucco palette (0.88,0.85,0.78, stucco texture), dark roof and cream trim match Photo 27. Footprint fit 3.5: merged footprint (main+porch bulge+rear wing) is filled in plan, porch modelled shallower than the over-deep bulge.

Identity: confident for main dwelling — Overture-named 'David Eastburn Farm', class house, chosen over named barn candidate; barn/tenant house excluded per complex rule. Separate critical judge, did not sculpt; candidate rendered and compared with cache-NC29 Photos 27-29 and Section 7.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
