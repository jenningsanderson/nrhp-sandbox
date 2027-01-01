---
nrhp_ref: 97001665
name: Brighton High School
state: colorado
county: adams
city: Brighton
address: 830 E. Bridge St.
gers_id: dc2ad746-5c67-4b20-bb39-7110d579dd13
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.81191502142858
lat: 39.98622366428572
eave_height_m: 8.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001665.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001665.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001665
sculpt: sculpt.py
anchor:
  lon: -104.81191502142858
  lat: 39.98622366428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000005d0a5927f8335ac0aea70cd242fe4340383c73c5fb335ac00db045c142fe4340af867ab0fb335ac04f965aef37fe4340c816388ff9335ac049916bf937fe4340f195e590f9335ac0cb55e2f038fe4340a11ffc7af4335ac07e8a880739fe4340ad40e378f4335ac0d81d41e037fe4340bef0efd8f4335ac0ae9e93de37fe4340d016c6ccf4335ac0ab83729131fe434096c5692df1335ac0b7bb62a131fe43400d558c4ef1335ac0c6e9dacd42fe434059ccbee1f4335ac0bab1eabd42fe434053c7cfebf4335ac0b7859d1848fe434057056a31f8335ac0400d840948fe43405d0a5927f8335ac0aea70cd242fe4340
  bbox:
  - -104.8122419
  - 39.9858877
  - -104.8115953
  - 39.9865752
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001665 — Brighton High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos viewed (north elevation + entry wing))

Irregular two-story flat-roofed red-brick high school, blonde brick base to first-floor sills, terra-cotta belt course/parapet cap/dog-tooth course, Byzantine Revival terra-cotta north entrances. Classroom wings north-south along east/west, gymnasium centre, auditorium projecting north from centre with side-gabled red-tile entry vestibule, owl-motif capitals, semicircular archivolt. Windows grouped bays of four (original) / five (additions), heavy square NE chimney.

## Match decision

Point-in score 90.0; 2,618 m² outline merges wings/gym/auditorium/additions. Main 54×42 m block + north auditorium projection modelled inside footprint, flagged merged.
Chosen GERS `dc2ad746-5c67-4b20-bb39-7110d579dd13` v2, score 90.0, dist 0.0 m,
area 2618 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 7.537327289581299.
Anchor = footprint ring vertex-mean (-104.81191502142858, 39.98622366428572), never the NRHP point [-104.81172385899998, 39.98589005400004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 54.0×42.0 m block (u at 0.0°, front N), 2-story flat-roof block + north auditorium vestibule.
2. Openings/features: grouped classroom window bays both floors, arched north entries.
3. Refinement: blonde base/belt bands, parapet, NE chimney.

Heights eave 8.6 m / total 9.6 m — Eave 8.6m/total 9.6m parapet; Overture 7.54m low for 2-story school.
Gaps/inference: Wing/gym internal plan and south shop building not modelled. Mapillary not used.

## Judge reviews

# Independent judge — adams/97001665

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Flat-roofed irregular wings/gym/auditorium rendered as one huge hip-roof block; Byzantine entrances/owl capitals lost.
footprintProblem: merged school complex; main block modelled within
Pass bar: mean>=3.5, no category<3, footprint>=3.
