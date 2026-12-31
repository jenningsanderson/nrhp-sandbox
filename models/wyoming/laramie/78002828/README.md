---
nrhp_ref: '78002828'
name: City and County Building
state: wyoming
county: Laramie
city: Cheyenne
address: 19th St. and Carey Ave.
gers_id: f75458e8-3f0d-44d4-b140-864897c24437
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: top candidate f75458e8-3f0d-44d4-b140-864897c24437 v1 named Historic
  County Courthouse (OpenStreetMap, 957.7 m2, score 90, point-in-footprint); outline
  38.8x24.9 m vs documented 127x81 ft (38.7x24.7 m), exact
lon: -104.8187846
lat: 41.1350712
eave_height_m: 14.6
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002828
sculpt: sculpt.py
anchor:
  lon: -104.8187846
  lat: 41.1350712
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 01030000000100000005000000f6e16aae64345ac025ad9dcd4f914440f986c2676b345ac0b6eff6c54a9144408f94884b69345ac0ef343e3844914440a41af67b62345ac05ef2e43f49914440f6e16aae64345ac025ad9dcd4f914440
  bbox:
  - -104.8190555
  - 41.1348944
  - -104.818511
  - 41.1352479
publishable: true
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002828 - City and County Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (render.png, SE/south+east; render-ne.png, NE/east+north) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31; Section 7 read, photos viewed (south/front facade looking NE, east and north facades looking SW; courtroom/door interiors not modelled). Three-story rectangular Classic Revival building 1917-19, 81x127 ft, composite construction: rusticated limestone base with arched first-floor windows in relief, brick veneer from top of base to roofline, pediments at the entrances, twelve Ionic columns -- eight on the south facade, four on the east -- with distinct bases, large-volute capitals, slender slightly tapered smooth shafts, flat reinforced-concrete slab roof. The single-story 1957 annex at the southwest corner is explicitly not part of the historic building.

## Match decision / footprintProblem evidence

Identity firm by point-in-footprint, courthouse name and exact documented dimensions (38.8x24.9 m outline vs 38.7x24.7 m documented). footprintProblem: none. The 1957 annex is excluded deliberately per the nomination, not a footprint gap. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: three-story rectangular block to the outline, flat slab roof, south and east entrance bays. 2 Openings/features: arched ground-floor windows, tall paired upper windows and frieze lights on all faces (9 south bays, 5 east bays), eight Ionic columns south and four east with bases/capitals, entrance doors/steps, circular seal on the north parapet. 3 Materials: rusticated limestone base with joints, string courses, bracketed cornice/entablature, entrance pediments, corner pilasters. Renders viewed: columned south/east fronts, arched base and flat parapet read against both exterior photos.

## Palette / heights

Red-brown brick veneer (brick texture), pale limestone base/trim/columns, dark flat roof, dark glazing accent. No documented height; eave/parapet 14.6-15.6 m estimated from photos and floor heights.

## Gaps / unmodelled complex members

1957 SW annex deliberately unmodelled (non-historic per nomination). Ionic volutes abstracted as capital blocks; seal lettering abstracted as a disc. No Mapillary needed; NPS photos sufficient.

## Judge reviews

# Judge review — 78002828 City and County Building

Independent stage-3 judge: a separate agent who did not sculpt this model, judging very critically per repo SKILL.md against nomination Section 7 + photos (shared NPS cache) and render.png/render-ne.png. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Verified candidate.gltf is byte-identical to rounds/stage-3.gltf (md5 e9d0cfd8b8f2e8914aaeeed3c31ebd25).

## Scores (0-5)
- Massing/roof: 4.0
- Openings/bays: 3.5
- Features: 3.5
- Materials/color: 3.5
- Footprint fit: 4.5
- **Mean: 3.80**
- **Verdict: PASS**
- **footprintProblem: none**

## Identity / footprint
Identity firm: named Historic County Courthouse footprint, point-in-footprint, outline 38.8x24.9 m vs documented 127x81 ft (38.7x24.7 m) — essentially exact. The single-story 1957 SW annex is explicitly not part of the historic building and is correctly excluded; that is not a footprint gap. Anchor unverified, hence not 5.0.

## Evidence checked
Section 7: three-story rectangular Classic Revival building, rusticated limestone base with arched first-floor windows in relief, brick veneer from top of base to roofline, entrance pediments, twelve Ionic columns (eight south, four east) with distinct bases, large-volute capitals, slender slightly tapered smooth shafts, flat reinforced-concrete slab roof. Photos: south/front facade looking NE, east and north facades looking SW; interiors not modelled.

Render credits: correct rectangular three-story massing and flat roof, eight south and four east columns, nine south / five east bays, arched rusticated base, paired tall upper windows with frieze lights, entrance pediments, red-brown brick over pale limestone.

## Largest discrepancy
The roof slab reads in both renders as a dark, slightly sloped overhanging cap rather than a flat slab behind a bracketed cornice/entablature and parapet, and the entrance pediments are small/red where the photos show pale stone pediments over recessed entrances. Ionic volutes are abstracted to capital blocks and the north-parapet circular seal is not legible in render-ne.png. These are refinement defects, not identity/massing failures, and do not pull any category below 3.

## Stage-5 fixes
None required to pass. Optional polish only: flatten/thicken parapet-cornice relationship, pale stone entrance pediments with recessed doors, more legible north seal, column taper/volute suggestion. Do not add the 1957 annex.

Judge wrote JUDGE.md only; sculpt.py/README/index untouched.
