---
nrhp_ref: 00000179
name: El Reno High School
state: oklahoma
county: canadian
city: El Reno
address: 405 S. Choctaw
gers_id: ed57561c-1d5f-4771-861b-c03f1bcacd4f
overture_version: 2
status: finished
held_reason: null
lon: -97.95441625
lat: 35.52989797
eave_height_m: 11.5
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000179.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000179.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000179
sculpt: sculpt.py
anchor:
  lon: -97.95441625
  lat: 35.52989797
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e12e562f1a7d58c01adaa5b2cdc3414069ef4229107d58c0bba35a9fcdc34140ce137420107d58c0255d8eb2d9c34140465387261a7d58c0f0d302c5d9c34140e12e562f1a7d58c01adaa5b2cdc34140
  bbox:
  - -97.9547232
  - 35.5297126
  - -97.9541093
  - 35.5300833
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00000179 — El Reno High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Section 7 materials + Photos viewed. 1911-12/1926 Late Gothic Revival El Reno High School: 3-storey brick + stone trim, flat roof parapet, central projecting entry bay with twin pinnacled towers + arched entry + broad stairs, grouped tall windows with stone quoins/mullions, side stairs. Cache: cache-ok5-4 (Text/Photos PDFs + photo sheet; not-digitized labelled where applicable).

## Match decision

Chosen GERS `ed57561c-1d5f-4771-861b-c03f1bcacd4f` v2, rescued Overture candidate (matches file had none/wrong point), area 2257.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'].
matches: no candidates (fetch hole). Rescued: point-in-footprint area2257, margin large; identity confident, complex footprint. Anchor = footprint ring vertex-mean (-97.95441625, 35.52989797), never the NRHP point [-97.95425758499994, 35.530010075000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted 55.4×40.7 m block on footprint PCA axes (u at -0.2°), flat roof, 3 storey(s).
2. Openings: 9 front bays, 7 side bays per floor, rect openings per evidence/photo rhythm.
3. Features/materials: towers_twin, arched_entry, steps, band; wall/roof/accent palette from evidence; lettering not modelled.

Heights eave 11.5 m / total 13.5 m from documented storeys and photo proportion.
Gaps/inference flagged in held_reason and evidence above; unseen elevations follow the documented
rhythm. Mapillary not used.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex: rescued candidate, complex footprint") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 00000179 El Reno High School
Independent judge (separate from sculptor, Oklahoma wave5). Evidence: cache-ok5-4 nomination Section 7 + photos where digitized as summarised in README; sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex: rescued candidate, complex footprint
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 materials + Photos viewed. 1911-12/1926 Late Gothic Revival El Reno High School: 3-storey brick + stone trim, flat roof parapet, central projecting entry bay with twin pinnacled towers + arched entry + broad stairs, grouped tall windows with stone quoins/mullions, side stairs. Model: 1. Massing: footprint-rooted 55.4×40.7 m block on footprint PCA axes (u at -0.2°), flat roof, 3 storey(s). 2. Openings: 9 front bays, 7 side bays per floor, rect openings per evidence/photo rhythm. 3. Features/materials: towers_twin, arched_entry, steps, band; wall/roof/accent palette from evidence; lettering not model Match: rescued Overture candidate (matches file had none/wrong point), area 2257.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. matches: no candidates (fetch hole). Rescued: point-in-footprint area2257, margin large; identity confident, complex footprint. Anchor = footprint ring vertex-mean (-9 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (7 win calls, 6 feature boxes/bands/steps), no irregular overlap or complexity without evidence noted; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: footprint complex: rescued candidate, complex footprint
footprintProblem: complex
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; tower/belfry arched opening and pyramidal cap centred on front; vertical reveal strips and string course separating merged/addition masses on the front. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
