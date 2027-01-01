---
nrhp_ref: '79002570'
name: Old Sutton High School
state: west-virginia
county: braxton
city: Sutton
address: N. Hill Rd
gers_id: 7774bb9c-07b8-4a3b-ac51-8e4d23b47acb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.70736946428572
lat: 38.66740394285715
eave_height_m: 10.5
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002570
anchor:
  lon: -80.70736946428572
  lat: 38.66740394285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000e2d9d42f472d54c0006773e6685543405f40d422472d54c0b1169f0260554340c6fd47a6432d54c06a50340f605543400df2c4bd432d54c044858f2d705543404f9fd3e2422d54c002c41330705543408a5b60ea422d54c0ac996b8775554340608ec305452d54c071ddde7f75554340006f8104452d54c0ee467aac745543403b6af1ce462d54c0dc099ba674554340292d12c9462d54c0ded38b907055434082d19b40472d54c0b554de8e70554340e7f5cc37472d54c017d11b936a5543408333f8fb452d54c0ff8e4d976a554340c4f473f9452d54c0e824a5ea68554340e2d9d42f472d54c0006773e668554340
  bbox:
  - -80.7074739
  - 38.6669925
  - -80.7072074
  - 38.6676492
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002570 — Old Sutton High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, re-judge pending).

## Evidence

Victorian red brick school 68 ft front x 64 ft sides, tall paired narrow openings between rock-face sandstone raised basement and truncated hip roof, steeply pitched wall dormers with quarterlight/semicircular lights + pressed-tin shingles, 3-story truncated entrance tower round-headed openings, corbelled brick/stone cornices, rock-face beltcourse/water table, 8 classrooms + 3rd-floor auditorium. Photo viewed: brick block, dormers, tower, covered front steps.

## Match decision

FLAGGED MERGED: top score 36.9 dist 18.3 m, 1321.3 m2 named 'Sutton Elementary School', 72 m long vs documented 20.7x19.5 m historic block; NRHP point 16 m south of polygon. Modelled historic block only at southern end of footprint (y -45..-25), later elementary mass north not modelled. Anchor is merged vertex-mean.
Anchor = footprint ring vertex-mean (-80.70736946428572, 38.66740394285715),
never the NRHP point [-80.70717112799997, 38.666850553000074]. Footprint 1321.3 m2,
dist 18.3 m, score 36.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Sutton Elementary School'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.5 m, total 14.5 m. Eave 10.5/total 14.5 (tower/dormers) from raised basement+2 floors+auditorium roof; Overture height 5.07 not used.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

Stage-5 fix (HELD 3.30, re-judge pending, status held): tall openings paired explicitly on front/sides/basement, dormer quarterlight discs, covered entrance steps on columns, rock-face sandstone basement as stone walls (accent) not cream wedge, roof lightened/panelized. Merged footprint: historic block kept at documented size at southern end only (centre v=-35.25, ~35 m south of merged vertex-mean anchor), later elementary mass omitted — footprint fit may honestly stay <3.
