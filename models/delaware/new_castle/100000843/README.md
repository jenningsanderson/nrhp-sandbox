---
nrhp_ref: '100000843'
name: Holly Oak
state: delaware
county: new_castle
city: Claymont
address: 1503 Ridge Rd.
gers_id: aaaef97b-a94c-465c-a496-de221881912d
overture_version: 2
status: finished
lon: -75.47796654285715
lat: 39.783100985714285
eave_height_m: 5.7
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000843.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000843.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000843
anchor:
  lon: -75.47796654285715
  lat: 39.783100985714285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000017be199098de52c0458df8043fe443404c89247a99de52c01699caec3de443402aa50cc196de52c0b389dd8838e4434079341f2194de52c082f9d0aa3be4434001d072ea94de52c0ab7246393de44340b315ea9f96de52c07737aa2e3be4434017be199098de52c0458df8043fe44340
  bbox:
  - -75.4781175
  - 39.7829753
  - -75.4777911
  - 39.7831732
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100000843 — Holly Oak

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate, pending judge.
Status held (not yet judged).

## Evidence

NPS Text Sec.7 + photos/photo-key viewed. "Georgian-style, three-bay, two-and-a-half-story, stone and frame dwelling" (1779) with "pedimented entryway, double-hung six-over-six-light sash windows, a belt course, pedimented dormer, gable roof, and a symmetrical façade"; Period IV c.1940 "one-story, one-bay stone sun porch" with eighteen-light awning windows; Period II/III/V frame rear ell in composite siding (brown in photos); "large interior stuccoed chimney pierces the roof at the southwest gable end"; asphalt shingles. Contributing springhouse/garage are separate resources, not modelled.
No Mapillary used; nomination evidence sufficient.

## Match decision

Top candidate accepted (score >= 34 rule): GERS aaaef97b-a94c-465c-a496-de221881912d v2,
score 57.8, dist 7.2 m, area 217.1 m2,
Overture height 4.874372959136963, name "Holly Oak",
evidence ['dist 7.2m', "name-sim 1.00 'Holly Oak'"], sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity confidence: confident — exact Overture name, 7.2 m, L-shaped footprint matches photo-key plan (front stone block, rear ell, sun porch).
NRHP point [-75.47795104999994, 39.78316879300007] (never the anchor). Anchor = footprint ring
vertex-mean (-75.47796654285715, 39.783100985714285), unverified.

## Model / stages / heights

1. Massing: Period I stone block (front strip, SW) 2.5 stories with gable roof, dormers front/rear, belt course, entry pediment, shutters, SW stucco chimney; 1-story stone sun porch NE along front; brown frame rear ell in two stepped gabled sections.
2. Openings/features: doors/windows/bays per Sec.7 and photos above.
3. Materials/refinement: palette/texture, trim bands, cornices,
   chimneys, dormers/porches as documented; lettering not modelled.

Eave 5.7 m, total 9.2 m (see sculpt.py SPEC note).
Unseen elevations follow the documented bay rhythm.

## Uncertainties

Period I/sun-porch split at u=1.8 and ell section split at v=3.0 inferred from photos/footprint, not dimensioned in text; compass labels in text vs footprint orientation reconciled to photo key (facade SE, ell NW). Render checked: stone front, dormer, sun porch and ell massing read.

## Judge reviews

# Judge review — 100000843 (Delaware New Castle tranche NJ2, wave 1)

Separate critical judge; did not sculpt this model. Evidence: README.md + sculpt.py, cached nomination text/photos in cache-NC2, candidate.gltf rendered with pipeline/render_gltf_png.py into judge-scratch-NJ2/ and viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Final scores: 3.5/3.5/3.5/3.5/4.0 = 3.6
Verdict: PASS
Largest discrepancy: SW stuccoed gable chimney is undersized and does not dominate the gable end as in photos; sun-porch hip roof only approximates the gabled stone porch.
footprintProblem: none
Identity confidence: confident

Justification: Massing: 2.5-story Period I stone block, 1-story stone sun porch and stepped brown frame rear ell read clearly against photo key. Openings: 3-bay facade with central door and no 2F centre window, sun-porch awning-window band, regular ell windows; shutters merge into front window slabs in render. Features: pedimented entry porch, pedimented front dormer, belt course, box cornice and ell chimney present. Materials: fieldstone front, brown composite-siding ell (accent), dark asphalt roofs match photos. Footprint: exact name, 7.2 m, L-plan matches photo-key plan; Period I/sun-porch and ell splits inferred. Flat renderer ignores wall texture; palette judged from SPEC.
