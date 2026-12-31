---
nrhp_ref: '73000530'
name: Mill Creek Friends Meetinghouse
state: delaware
county: new_castle
city: Newark
address: 6 mi. N of Newark on Landenburg Rd.
gers_id: bb3fe636-3d77-4c55-bde3-471bddb85950
overture_version: 2
status: finished
lon: -75.74167518
lat: 39.764538779999995
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000530.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000530.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000530
anchor:
  lon: -75.74167518
  lat: 39.764538779999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e7ae809d76ef52c0f4e0eeacdde14340450a0a2879ef52c0dc700e8ddde143406f72ae1779ef52c02b76ea80dae143401117258d76ef52c043e6caa0dae14340e7ae809d76ef52c0f4e0eeacdde14340
  bbox:
  - -75.7417698
  - 39.7644807
  - -75.7416108
  - 39.7645775
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.0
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

# 73000530 — Mill Creek Friends Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (unjudged).

## Evidence

Section 7: 'low one-story structure of grey-black native field stone with a pitched roof. The rectangular building, 39' x 30', has a small wooden shed attached to the stuccoed east end and a roofed concrete porch deck, 25' x 7', along the front. The front south facade has two six-panel wooden doors, and four windows with six-over-nine, double-hung wooden sash. The doors and windows on the front are symmetrically disposed and visually reinforced by a brick chimney at each end of the building'; 'date stone is found beneath the west peak'. Photos viewed: south front with porch roof on posts, shutters, stone walls; northwest view with four north windows, west gable door and window, shed at far (east) end, end chimneys.

## Match decision

REASSIGNED from top candidate. Top candidate bafd2833 (score 90, point-in-footprint, 216.3 m2, unnamed, 11.6x24.2 m) rejected: far larger than the documented 39x30 ft (11.9x9.1 m, ~108 m2) meetinghouse and unnamed. Chosen candidate bb3fe636 (score 25.0, dist 205.6 m from the NRHP point) has the exact Overture name 'Mill Creek Friends Meetinghouse', religious/church class, 138.2 m2 and 13.3x10.3 m plan consistent with 39x30 ft plus porch/shed. NRHP locator point appears displaced ~206 m north; identity confidence high on name+size convergence despite the point offset. Anchor unverified.

Chosen GERS bb3fe636-3d77-4c55-bde3-471bddb85950 v2, score 25.0, dist 205.6 m,
area 138.2 m2, Overture height 5.371137619018555, name 'Mill Creek Friends Meetinghouse',
evidence ["name-sim 1.00 'Mill Creek Friends Meetinghouse'"]. NRHP point [-75.74140970499997, 39.76643078300003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.74167518, 39.764538779999995), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Main stone block u-7.8..4.0 v-4.9..4.1, eave 3.6 ridge 6.8 gable axis u; south porch strip v-6.2..-4.9 with shed roof and posts, two south doors + four windows, four north windows, gable-end doors/windows, brick chimneys at both ends, east wooden shed u4.0..5.3.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands, cornices,
   chimneys/dormers/porches as documented; lettering not modelled.
   Stage-3 saved from the final build, so stage-3 = candidate exactly.

Heights: eave 3.6 m, total 6.8 m. Eave 3.6 m, ridge 6.8 m (low one story, steep pitch) from photos; Overture height 5.37 m is between eave and ridge, consistent.

## Uncertainties

Unseen elevations follow the documented bay rhythm. Inferred block splits,
porch projections beyond the outline, and any tower/split positions noted in
the match decision are labelled inferences, not surveyed fact. Anchor
unverified. Held pending independent judge.

## Judge reviews

# Judge review — 73000530 (Delaware New Castle tranche NJ7, wave 2)

Separate critical judge; did not sculpt this model. Evidence: README.md, sculpt.py,
cached nomination Text/Photos PDFs (cache-NC8), and candidate.gltf rendered with
pipeline/render_gltf_png.py into judge-scratch-NJ7/73000530-render.png.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 4.0/4.0/3.5/3.0/3.5 = 3.60
Verdict: PASS
Largest discrepancy: End chimneys are far taller/bulkier than the small brick stacks at the gable peaks in photos.
footprintProblem: none

## Justification
Massing/roof 4.0: low one-story 11.8x9.0 m stone block (documented 39x30 ft), pitched gable roof, south porch deck on posts and east wooden shed all read correctly. Openings/bays 4.0: south front two doors + four windows symmetrically interleaved, four north windows, west gable door+window match text/photos with regular rhythm. Features 3.5: porch, cornice band and end chimneys present; chimneys overscaled, shutters/date stone not distinct. Materials/color 3.0: stone texture present but rendered pale tan-grey versus documented grey-black native field stone. Footprint fit 3.5: reassigned footprint scrutinised below; modelled total 13.1x10.3 m including porch/shed matches the chosen 138.2 m2 outline.

Identity confidence: high despite reassignment — chosen footprint 206 m from NRHP point carries exact Overture name 'Mill Creek Friends Meetinghouse', religious class, and 13.3x10.3 m plan consistent with 39x30 ft plus porch/shed, while the point-in-footprint candidate was unnamed and 216 m2 / 11.6x24.2 m, far larger than the documented building. NRHP locator point appears displaced; anchor remains unverified.

Packaging note (2026-12-31): candidate.gltf differed from stage-3.gltf by post-stage render tweaks; stage-3.gltf overwritten with the judged candidate so the package's final round equals what sculpt.py builds.
