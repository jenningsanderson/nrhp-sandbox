---
nrhp_ref: '84003107'
name: Boston Store
state: oklahoma
county: lincoln
city: Chandler
address: 917 Manvel Ave.
gers_id: 1ca4abe3-b6c2-4a05-a853-dcafc30343c3
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point ~500m
  east of Manvel Ave (1984 UTM error); corrected point in merged Manvel block footprint,
  model is Boston strip y-26..-18, identity_held merged'
lon: -96.88125461
lat: 35.70101975
eave_height_m: 7.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003107
sculpt: sculpt.py
anchor:
  lon: -96.88125461
  lat: 35.70101975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000cb0e9656683858c0594c6c3eaed941401092054c603858c08fd5f72baed94140c99d8834603858c0b70c384bc9d9414042b85dc3673858c0ecc3d55cc9d941401e55a8c9673858c0d8857a55c2d941401fe516a9663858c01a47f652c2d9414013c42fab663858c00f8b074ac0d9414018daef3f683858c06289624dc0d94140f4763a46683858c0bf34fbf2b8d94140fb534f8b663858c06c36a0efb8d941405a73918c663858c025485b4bb7d94140363b527d673858c04fc7084db7d941401ef98381673858c00a1346b3b2d94140adb0cf52683858c0c851cab5b2d94140cb0e9656683858c0594c6c3eaed94140
  bbox:
  - -96.8813683
  - 35.7006278
  - -96.8808719
  - 35.7014576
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
    ~500m east of Manvel Ave (1984 UTM error); corrected point in merged Manvel block
    footprint, model is Boston strip y-26..-18, identity_held merged'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003107 — Boston Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1900 two-story rusticated sandstone Boston Store, modernized lower facade single entrance right two double windows, four equally spaced upper rectangular windows, sign panel above, originally four ball-topped pinnacles (photo).

## Match decision

Chosen GERS `1ca4abe3-b6c2-4a05-a853-dcafc30343c3` v2. NRHP point ~500m east of Manvel Ave (1984 UTM error); corrected point in merged Manvel block footprint, model is Boston strip y-26..-18, identity_held merged. Overture height 6.186934471130371.
Anchor = footprint ring vertex-mean (-96.88125461, 35.70101975), never the NRHP point
(-96.87553263299998, 35.70082285800004).
Frame u at 0.0deg, model rect u -6.0..34.4 v -26.0..-18.0, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 7.4 m / total 8.2 m.
2. Openings/features: 4 front bays, 5 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.66, 0.56, 0.44, 1] ROOF [0.42, 0.4, 0.38, 1] ACCENT [0.24, 0.28, 0.32, 1] texture ashlar.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point ~500m east of Manvel Ave (1984 UTM error); corrected point in merged Manvel block footprint, model is Boston strip y-26..-18, identity_held merg") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003107 Boston Store
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point ~500m east of Manvel Ave (1984 UTM error); corrected point in merged Manvel block footprint, model is Boston strip y-26..-18, identity_held merged
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: c.1900 two-story rusticated sandstone Boston Store, modernized lower facade single entrance right two double windows, four equally spaced upper rectangular windows, sign panel above, originally four ball-topped pinnacles (photo). Model: 1. Massing: footprint-rooted block, flat roof, eave 7.4 m / total 8.2 m. 2. Openings/features: 4 front bays, 5 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.66, 0.56, 0.44, 1] ROOF [0.42, 0.4, 0.38, 1 Match: Chosen GERS `1ca4abe3-b6c2-4a05-a853-dcafc30343c3` v2. NRHP point ~500m east of Manvel Ave (1984 UTM error); corrected point in merged Manvel block footprint, model is Boston strip y-26..-18, identity_held merged. Overture height 6.186934471130371. Anchor = footprint ring vertex-mean (-96.88125461,  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (33 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/4/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point ~500m east of Manvel Ave (1984 UTM error); corrected point in merged Manvel block footprint, model is Boston strip y-26..-18, identity_held merged
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
