---
nrhp_ref: '100004079'
name: Taylor's Bridge School
state: delaware
county: new_castle
city: Townsend
address: 121 Flemings Landing Rd.
gers_id: 22c8c358-1b70-4412-8c56-9e53acabb0dc
overture_version: 2
status: finished
lon: -75.58828630000001
lat: 39.40540108571429
eave_height_m: 4.3
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004079
anchor:
  lon: -75.58828630000001
  lat: 39.40540108571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d5415e0fa6e552c0bcfd03f6e2b3434052ed7838a6e552c07ac6be64e3b34340ffdab05ca5e552c032e6ae25e4b34340639d8598a6e552c060baff7ee7b34340aa8bca3ca8e552c0fbb20f0de6b34340c81ddbd7a6e552c00f160445e2b34340d5415e0fa6e552c0bcfd03f6e2b34340
  bbox:
  - -75.5883934
  - 39.4053427
  - -75.5882179
  - 39.4055022
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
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

# 100004079 — Taylor's Bridge School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate, pending judge.
Status held (not yet judged).

## Evidence

NPS Text Sec.7 + photo log/interior photos viewed (rear austral band confirmed). 1925 one-room school: "one-and-a-half story, five-bay, brick veneered, frame schoolhouse, with a side-gable roof", Flemish bond, wood-shingle roof, boxed cornices; front one-story shed-roof section and "one-story, front-gable portico" with columns at NW bay; "main side-gabled roof is surmounted by a four-sided cupola at the northwest gable end" with "brightly colored red domed roof"; NW gable clapboard with paired austral windows + fan vent; rear "single band of six nine-over-nine wood austral windows"; SE exterior brick chimney at gable ridge; classroom 39x23 ft.
No Mapillary used; nomination evidence sufficient.

## Match decision

Top candidate accepted (score >= 34 rule): GERS 22c8c358-1b70-4412-8c56-9e53acabb0dc v2,
score 42.8, dist 22.2 m, area 137.8 m2,
Overture height None, name "Taylor's Bridge School",
evidence ['dist 22.2m', "name-sim 1.00 'Taylor's Bridge School'"], sources ['OpenStreetMap'].
Identity confidence: confident — exact Overture name, 22.2 m (NRHP point offset), rectangular school plan + SE projection matches Sec.7.
NRHP point [-75.58804799999996, 39.405571000000066] (never the anchor). Anchor = footprint ring
vertex-mean (-75.58828630000001, 39.40540108571429), unverified.

## Model / stages / heights

1. Massing: Classroom block with side-gable roof, front shed-roof strip, columned front-gable portico, red-domed cupola with weathervane rod near NW gable, clapboard NW gable, six-window rear band, SE chimney and projection.
2. Openings/features: doors/windows/bays per Sec.7 and photos above.
3. Materials/refinement: palette/texture, trim bands, cornices,
   chimneys, dormers/porches as documented; lettering not modelled.

Eave 4.3 m, total 8.9 m (see sculpt.py SPEC note).
Unseen elevations follow the documented bay rhythm.

## Uncertainties

Portico/cupola positions from text (NW end) within footprint; exterior photo pages not separately rendered — Sec.7 is elevation-by-elevation complete. Stage-3 re-saved = candidate after cupola dome material tweak to brick-red (noted here per brief). SPEC total 8.9 m is dome top; vane rod reaches 9.35 m. Render checked: cupola, portico, chimney, rear windows read.

## Judge reviews

# Judge review — 100004079 (Delaware New Castle tranche NJ2, wave 1)

Separate critical judge; did not sculpt this model. Evidence: README.md + sculpt.py, cached nomination text/photos in cache-NC2, candidate.gltf rendered with pipeline/render_gltf_png.py into judge-scratch-NJ2/ and viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Final scores: 3.5/4.0/3.5/3.5/3.5 = 3.6
Verdict: PASS
Largest discrepancy: SE gable-end two irregular bays and half-fan attic vents are displaced onto the projection side; cupola roof is a brick-textured pyramid, not a bright-red dome.
footprintProblem: none
Identity confidence: confident

Justification: Massing: 1.5-story side-gable classroom block, front 1-story shed-roof section, front-gable portico at NW bay, SE projection and cupola near NW gable end; main roof steep and portico cross-gable simplifies the flat-roof-in-cross-gable described. Openings: five-bay front (paired doors + four evenly spaced windows), rear band of six austral windows, NW paired austral windows with fan vent — all regular and correct. Features: four-sided cupola with weathervane rod, portico columns/balustrade/steps, boxed cornice, water table, exterior SE chimney at ridge; NW stove pipe missing. Materials: Flemish-bond brick, wood-shingle roof, pale clapboard NW gable. Footprint: exact name, 22.2 m locator offset, rectangular school plan plus SE projection. Exterior judged from Sec.7 elevation-by-elevation text; cached photo pages are interiors.
