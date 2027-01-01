---
nrhp_ref: '96000492'
name: Sumner School
state: oklahoma
county: noble
city: Morrison
address: Co. Rd. N3300, 2 mi. N of US 64
gers_id: 6303cb7e-68d3-461d-a7ac-1ab5516a2e94
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.1229744
lat: 36.31844983
eave_height_m: 5.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000492.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000492.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000492
sculpt: sculpt.py
anchor:
  lon: -97.1229744
  lat: 36.31844983
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a8380ebcda4758c014b8d0f0c1284240fa72b048dd4758c067b62bf4c128424047551344dd4758c051830e5fcb284240bce6fae3e24758c0f77fc465cb2842404485eae6e24758c089aeb085c528424099165003e14758c0cb6f2c83c5284240c295fd04e14758c01aebd10ac22842408813f307de4758c0c6ec7607c228424053735e08de4758c09d595c2dc128424023032fe9de4758c0c7d8092fc1284240e141b3ebde4758c0c4d155babb28424031d7fdbeda4758c047544db5bb284240a8380ebcda4758c014b8d0f0c1284240
  bbox:
  - -97.123224
  - 36.3182284
  - -97.1227255
  - 36.3187072
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000492 — Sumner School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Sumner School L-shaped one-story partial basement, four sections: 1920-21 red-brick Commercial classroom/auditorium approx 75x75 ft north-facing gable centre flanked flat-roof parapet sections, Mission pediment, large windows, chimney; 1940-41 WPA buff sandstone gym 93x72 ft hipped barrel roof SE at right angle; 1945 brick connector, 1954 concrete-block shed addition. Photos N/W viewed.

## Match decision

Chosen GERS `6303cb7e-68d3-461d-a7ac-1ab5516a2e94` v4, score 90.0, dist 0.0 m,
area 1318.7 m², sources Microsoft ML Buildings. score90 point-in area1319m2 L footprint 52.8x44.8 fits complex; model brick north + stone gym SE + connector within footprint, complex flagged.
Anchor = footprint ring vertex-mean (-97.1229744, 36.31844983), never the NRHP point
(-97.12287682899995, 36.318273282000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted 44×52 m block on footprint axes
   (u at 0°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): differentiated sections (deep red brick, buff WPA stone gym with band, accent concrete connector/shed), enlarged Mission pediment and large windows; complex footprint remains flagged.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 5.4 m / total 8.2 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 96000492 Sumner School
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/3/2/3 = 2.6
Verdict: HELD
Largest discrepancy: four-section L complex (brick classroom/auditorium, WPA stone gym, connector, shed addition) renders as undifferentiated pale masses; Mission pediment and large windows barely read
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): L footprint fits complex (score 90) and north block/gym/connector massing with chimney is present, but red brick vs buff sandstone vs concrete block materials are not differentiated and openings sparse.
Regression/detail check: Windows regular sparse, chimney present, no spurious dormers/spire; pediment detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3/3 = 3.00
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: four-section L complex (brick classroom/auditorium, WPA stone gym, connector, shed addition) renders as undifferentiated pale masses; Mission pediment and large windows barely read
footprintProblem: complex
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (differentiated sections (deep red brick, buff WPA stone gym with band, accent concrete connector/shed), enlarged Mission pediment and large windows; complex footprint remains flagged). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
