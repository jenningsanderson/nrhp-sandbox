---
nrhp_ref: '100004177'
name: Hotel Muskogee
state: oklahoma
county: muskogee
city: Muskogee
address: 26 W. Broadway St.
gers_id: 6ff54e4d-ed29-40a9-b7b0-413549ed0dd4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.3682961
lat: 35.74883706
eave_height_m: 13
total_height_m: 14
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004177
sculpt: sculpt.py
anchor:
  lon: -95.3682961
  lat: 35.74883706
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c9456bfb8dd757c022cfe451e0df4140f535261f96d757c0f623eaaae5df4140dbcd42f199d757c0f8883d59d6df41406243dc4191d757c030e2f1a3d0df41407b8be2b08fd757c0b67f0aecd6df4140c7c3318191d757c0c1278c1cd8df41406e1fa80991d757c0ba7889fbd9df41406f8104c58fd757c00e637726d9df4140c9456bfb8dd757c022cfe451e0df4140
  bbox:
  - -95.3687709
  - 35.7485547
  - -95.3680409
  - 35.7491964
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004177 — Hotel Muskogee

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1923 four-story red-brick Classical Revival hotel, rectangular first story/U-plan above, flat parapet roof, stone/brick entablature, water table, central Classical balcony with balusters/scrolled brackets, triangular pediment, star cartouche M, steel multi-light upper windows, 1950s marquee at SW corner.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `6ff54e4d-ed29-40a9-b7b0-413549ed0dd4` v1, score 90.0, dist 0.0 m,
area 2723 m², name None, sources Microsoft ML Buildings.
merged/oversize footprint 2723m2; modelled capped massing on anchor
Anchor = footprint ring vertex-mean (-95.36829610, 35.74883706), never the NRHP point
(-95.36848299999997, 35.74873000000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 46×56 m block on footprint axes (u at -50.4°, front +v),
   flat roof, eave 13 m / total 14 m.
2. Openings/features: 9 front / 7 side bays over 4 floor band(s); balcony,sign,band,steps.
3. Refinement: brick wall palette [0.55, 0.3, 0.24, 1], roof [0.4, 0.38, 0.36, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; balcony/veranda/screen railing rhythm with head band; cornice/parapet cap band and raised front parapet; cornice/parapet cap band with dentil/bracket course. Addresses judge's largest discrepancy ("footprint too-big: merged/oversize footprint 2723m2") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004177 Hotel Muskogee
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big: merged/oversize footprint 2723m2
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1923 four-story red-brick Classical Revival hotel, rectangular first story/U-plan above, flat parapet roof, stone/brick entablature, water table, central Classical balcony with balusters/scrolled brackets, triangular pediment, star cartouche M, steel multi-light upper windows, 1950s marquee at SW corner. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for Model: 1. Massing: footprint-rooted 46×56 m block on footprint axes (u at -50.4°, front +v), flat roof, eave 13 m / total 14 m. 2. Openings/features: 9 front / 7 side bays over 4 floor band(s); balcony,sign,band,steps. 3. Refinement: brick wall palette [0.55, 0.3, 0.24, 1], roof [0.4, 0.38, 0.36, 1], water table, bands; lette Match: score 90.0, dist 0.0 m, area 2723 m², name None, sources Microsoft ML Buildings. merged/oversize footprint 2723m2; modelled capped massing on anchor Anchor = footprint ring vertex-mean (-95.36829610, 35.74883706), never the NRHP point (-95.36848299999997, 35.74873000000008). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/4/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big: merged/oversize footprint 2723m2
footprintProblem: too-big
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1923 four-story red-brick Classical Revival hotel, rectangular first story/U-plan above, flat parapet roof, stone/brick entablature, water table, central Classical balcony with balusters/scrolled brackets, triangular pediment, star cartouche M, steel multi-light upper windows, 1950s marquee at SW corner. Evidence Stage-5 fix components: canopy, balcony, parapet, cornice_dentil (evidence-supported: canopy, balcony, parapet, cornice_dentil; unsupported/generic: none); triangles 2588->3574, bbox [72.8, 13.4, 72.5]->[72.8, 13.4, 72.5] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
