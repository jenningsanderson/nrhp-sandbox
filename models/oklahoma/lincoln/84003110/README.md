---
nrhp_ref: '84003110'
name: Chandler Bookstore
state: oklahoma
county: lincoln
city: Chandler
address: 713 Manvel Ave.
gers_id: 3e074d4f-3945-40d7-be48-3de97a8ebe14
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point ~500m
  east of Manvel Ave; corrected point in merged east-Manvel block, model is Bookstore
  strip y4..12, identity_held merged/shared GERS'
lon: -96.88125075
lat: 35.70297133
eave_height_m: 7.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003110
sculpt: sculpt.py
anchor:
  lon: -96.88125075
  lat: 35.70297133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f4a44c6a683858c0984d8061f9d941400e4faf94653858c0984d8061f9d941400e4faf94653858c0faf19716f5d94140596abddf683858c0ca6dfb1ef5d94140596abddf683858c0e9ee3a1bf2d9414045460724613858c01973d712f2d9414075caa31b613858c0759483d904da41400e4faf94653858c04510e7e104da4140f60ce198653858c0f451465c00da41404128efe3683858c0c4cda96400da41404128efe3683858c0e48233f8fbd94140f4a44c6a683858c0e48233f8fbd94140f4a44c6a683858c0984d8061f9d94140
  bbox:
  - -96.881402
  - 35.7027
  - -96.880927
  - 35.703274
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: NRHP point
    ~500m east of Manvel Ave; corrected point in merged east-Manvel block, model is
    Bookstore strip y4..12, identity_held merged/shared GERS'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003110 — Chandler Bookstore

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1903 two-story red brick Victorian Chandler Bookstore 25x140ft, two symmetrical display windows flanking entrance, iron columns, four arched second-floor windows with white keystones, four-foot parapet brick-on-end at 45deg (photo).

## Match decision

Chosen GERS `3e074d4f-3945-40d7-be48-3de97a8ebe14` v2. NRHP point ~500m east of Manvel Ave; corrected point in merged east-Manvel block, model is Bookstore strip y4..12, identity_held merged/shared GERS. Overture height 5.162286758422852.
Anchor = footprint ring vertex-mean (-96.88125075, 35.70297133), never the NRHP point
(-96.87546568699997, 35.70334573800005).
Frame u at 0.0deg, model rect u -11.0..29.1 v 4.0..12.0, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 7.6 m / total 8.8 m.
2. Openings/features: 4 front bays, 6 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.56, 0.3, 0.24, 1] ROOF [0.4, 0.38, 0.36, 1] ACCENT [0.88, 0.84, 0.76, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point ~500m east of Manvel Ave; corrected point in merged east-Manvel block, model is Bookstore strip y4..12, identity_held merged/shared GERS") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003110 Chandler Bookstore
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point ~500m east of Manvel Ave; corrected point in merged east-Manvel block, model is Bookstore strip y4..12, identity_held merged/shared GERS
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1903 two-story red brick Victorian Chandler Bookstore 25x140ft, two symmetrical display windows flanking entrance, iron columns, four arched second-floor windows with white keystones, four-foot parapet brick-on-end at 45deg (photo). Model: 1. Massing: footprint-rooted block, flat roof, eave 7.6 m / total 8.8 m. 2. Openings/features: 4 front bays, 6 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.56, 0.3, 0.24, 1] ROOF [0.4, 0.38, 0.36, 1] Match: Chosen GERS `3e074d4f-3945-40d7-be48-3de97a8ebe14` v2. NRHP point ~500m east of Manvel Ave; corrected point in merged east-Manvel block, model is Bookstore strip y4..12, identity_held merged/shared GERS. Overture height 5.162286758422852. Anchor = footprint ring vertex-mean (-96.88125075, 35.7029713 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (39 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point ~500m east of Manvel Ave; corrected point in merged east-Manvel block, model is Bookstore strip y4..12, identity_held merged/shared GERS
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
