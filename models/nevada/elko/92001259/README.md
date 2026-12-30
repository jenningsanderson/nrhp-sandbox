---
nrhp_ref: 92001259
name: Elko County Courthouse
state: nevada
county: elko
city: Elko
address: 571 Idaho St.
gers_id: 7e455314-1a51-4436-bc04-1116ce7a48a2
overture_version: 1
status: finished
held_reason: null
lon: -115.762854575
lat: 40.8333867
eave_height_m: 9.6
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001259
anchor:
  lon: -115.762854575
  lat: 40.8333867
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000089c8fa17d2f05cc0b642fdd3b26a4440e5d594bfd6f05cc08b8054d4aa6a4440e124cd1fd3f05cc02829b000a66a44404f779e78cef05cc054eb5800ae6a444089c8fa17d2f05cc0b642fdd3b26a4440
  bbox:
  - -115.7631072
  - 40.833191
  - -115.762602
  - 40.8335824
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 1bb13eab-f84f-4a83-a59f-444a8412e250
  judge_agent: 5f5da2fd-9eb2-4a0a-80d8-1c8511e0adf9
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001259 — Elko County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Elko County Courthouse (1911, William H. Weeks), 571 Idaho St, Elko.
Evidence: NPS Text Section 7 + Photo 1 viewed (looking west). Two-story
Neo-Classical, faces southeast on Idaho St, nine-bay symmetrical, raised
masonry foundation, brick walls (yellow, painted) to flat roof with shallow
central dome, cornice/full entablature with ornate balustrade, monumental
pedimented portico on four Tuscan columns with stylized Doric capitals,
coursed terra-cotta quoins, windows with terra-cotta surrounds + key blocks,
centre-hall plan. Three-story brick jail addition at rear joined by enclosed
walkway — separate mass, not in chosen footprint, not modelled.
Match: 7e455314 'Elko County Courthouse' point-in, 897.1 m2, 36.1x24.7 m,
score 115. Frame u=NE along front, v=NW; front/portico -v.

## Match decision

7e455314 'Elko County Courthouse' score 115.0, point-in-footprint, name-sim 1.00, 897.1 m2 — clear. Rear jail addition excluded (not in footprint). Anchor = footprint ring vertex-mean (-115.762854575, 40.8333867),
never the NRHP point. Footprint 897.1 m2, dist 0.0 m,
score 115.0, sources ['OpenStreetMap'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 9.6 m, total 11.8 m. Eave/entablature 9.6 m, dome top 11.8 m from Photo 1 proportion two-story courthouse; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 92001259 Elko County Courthouse

Independent judge (did not sculpt), Nevada tranche 1-0, stage-3 candidate.
Evidence: README, nomination Section 7 text in tranche cache, nomination
photos, pipeline render, plus depth-buffer re-render to separate model
geometry from the pipeline renderer's painter-sort diagonal occlusion
(not scored as a model defect).

Section 7/Photo 1: two-story Neo-Classical nine-bay front, raised foundation, brick/stone walls, flat roof with shallow dome, cornice/entablature with balustrade, pedimented portico on four Tuscan columns, quoins/key blocks. Render captures nine bays, portico, columns, stairs, balustrade and dome location. Named point-in-footprint 897.1 m2, score 115; jail addition not in footprint, correctly excluded/flagged.

Scores (massing/openings/features/materials/footprint, 0-5):
massing 4, openings 4, features 3, materials 3, footprint 5.
Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

Final scores: 4/4/3/3/5 = 3.80
Verdict: PASS
Largest discrepancy: Shallow central dome is a flat dark cone/saucer on a dark flat roof, not a light shallow dome; balustrade/entablature detail simplified, rear jail addition excluded.
footprintProblem: none

Regression/detail check: stage-3 is first judged round (no prior judged
version to regress against); window/bay regularity checked — no irregular
overlapping opening shapes introduced. Silhouette details checked against
photos/text (chimneys, dormers/belfry, signage, portico/dome/porch as
applicable) — discrepancies are in Largest discrepancy / fix below, not
renderer occlusion diagonals.

Fix instructions: Optional: raise dome as light shallow spherical cap on drum, lighten roof, add key blocks/quoins contrast. No footprint change.
