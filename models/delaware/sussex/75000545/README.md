---
nrhp_ref: '75000545'
name: Maston House
state: delaware
county: sussex
city: Seaford
address: 3 mi. N of Seaford on Seaford-Atlanta Rd.
gers_id: 5b6a46dc-c3fb-45e9-8e56-0099ae8ee70c
overture_version: 4
status: finished
lon: -75.648993375
lat: 38.689049600000004
eave_height_m: 3.1
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000545
anchor:
  lon: -75.648993375
  lat: 38.689049600000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000249ddc4a8ae952c052ae3abc31584340a2aa532f89e952c00b783ea830584340022cf2eb87e952c015a4bed1335843404f7ee60789e952c05cdabae534584340249ddc4a8ae952c052ae3abc31584340
  bbox:
  - -75.6490657
  - 38.6889849
  - -75.648921
  - 38.6891143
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
  sculptor_agent: dedf70cf-7812-4779-938c-641418cf9a50
  judge_agent: 0dbc3e2c-25a4-4f63-a2ee-4541524a8433
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75000545 — Maston House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Section 7: "story-and-one-half brick dwelling with shed-roof dormers... only one room-deep and has interior end chimneys... Flemish-bond pattern with glazed headers... stepped water table... Each gable end features a heavy belt course, above which are narrow attic windows and diapered brickwork... A small contemporary frame addition abuts the structure on the northern end." Photos pp.1-12 viewed: p.1 facade (1727 right/1733 left, two shed dormers, two tall windows), p.3 opposite facade with door, p.5 gable end with white frame addition. No Mapillary used.

## Match decision

Chosen top candidate 5b6a46dc-c3fb-45e9-8e56-0099ae8ee70c: score 36.7, dist 3.3 m, area 86.8 m2, 12.6x6.9 m rectangle fitting the one-room-deep brick block. Identity **assumptive**: no name/address in footprint data, but isolation (next candidates >220 m), size and orientation converge. Frame addition is not in the footprint and is modelled beyond the NE end, flagged.
Anchor = footprint ring vertex-mean (-75.648993375, 38.689049600000004), never the NRHP point [-75.64909892999998, 38.68900291700004].

## Model / stages / heights

Form: Story-and-a-half Flemish-bond brick house, very steep gable roof, shed dormers both slopes, interior end chimneys, diapered gables with narrow attic windows, water table/belt course, white frame shed addition at north end.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/dormers/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, shutters/brackets/chimneys as documented.

Heights: eave 3.1 m, total 6.6 m. Eave 3.1/ridge 6.6 m from story-and-a-half form + steep roof in Photos pp.1,3,5; Overture height 3.69 m is below ridge, not used as total.
Uncertainties are labelled in the match decision and sculpt.py docstring; unseen elevations follow the documented bay rhythm.

## Judge reviews

# Judge — 75000545 Maston House (independent, did not sculpt)

Final scores: 4.0/4.0/3.5/3.0/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Northern frame addition is brick-textured (mat='wall') — it should be white frame siding as in Photos p.5.
footprintProblem: none

Identity: ASSUMPTIVE but convergent — isolated rural site, next candidates >220 m, 12.6x6.9 m one-room-deep rectangle and orientation fit the text; no name/address in footprint data, so not proven, but no competing candidate.

- Massing/roof 4.0: Story-and-a-half block, low eave (3.1 m) and very steep gable to 6.6 m match Photos pp.1,3,5; shed dormers on both slopes, small north addition present.
- Openings/bays 4.0: Door flanked by two tall windows on one facade (p.3), two windows on the other (p.1), two narrow attic windows per gable end (p.5) — rhythm regular and correct.
- Features 3.5: Interior end chimneys, water-table/belt bands and diapered-gable accent squares present; diapering is crude dark patches, chimney caps are pale/oversized vs the plain brick stacks in photos, dated bricks absent.
- Materials/color 3.0: Flemish-bond brick texture and dark shingle roof correct for the main block; frame addition wrongly brick, water table/belt course cream trim instead of stepped brick.
- Footprint fit 3.5: Main block sits on the 86.8 m2 footprint; frame addition modelled beyond the NE end (not in footprint), flagged.
