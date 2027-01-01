---
nrhp_ref: '82003691'
name: Severs Hotel
state: oklahoma
county: muskogee
city: Muskogee
address: 200 N. State St.
gers_id: 6a455142-07ae-4416-95c7-4fa04d112662
overture_version: 3
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point 324m
  SE; named Severs Building 1046m2 matches 100x100ft+wing; near-point footprints are
  theatre/merged block'
lon: -95.3731267
lat: 35.75098874
eave_height_m: 32
total_height_m: 33.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003691.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003691.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003691
sculpt: sculpt.py
anchor:
  lon: -95.3731267
  lat: 35.75098874
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000012000000995b6b39e1d757c0ac9ad65c24e041400998af81e3d757c04082870e26e041403259dc7fe4d757c0cb8ba77922e04140aa1fe571e2d757c084cb74f920e041407a3f2432e2d757c0669824e021e0414069bd29f6e1d757c02aae85b421e041407a281b20e2d757c0ef39b01c21e04140e038df3ee1d757c0fb8b457820e04140b2bd16f4ded757c0c7dadfd91ee0414023a46e67dfd757c0801aad591de04140517b5bfae1d757c0a3ea573a1fe04140d4e649e3e1d757c03101648d1fe041409e150786e2d757c0c045820420e04140f16cea97e3d757c0e0b254281ce041402950d54eded757c0ff1f274c18e04140c5347804dcd757c04380c28f20e041407be9375de0d757c00bebc6bb23e04140995b6b39e1d757c0ac9ad65c24e04140
  bbox:
  - -95.3733215
  - 35.7507415
  - -95.3728038
  - 35.7511614
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: NRHP point
    324m SE; named Severs Building 1046m2 matches 100x100ft+wing; near-point footprints
    are theatre/merged block'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003691 — Severs Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1912 ten-story red-brick hotel ~100x100ft plus two-story 46x49ft NW wing, flat roof, two-story base large fixed windows/multi-pane transoms, terra-cotta cornice above base, six vertical bands 1/1 windows, dentil cornice above ninth, bold projecting Sullivanesque top cornice 32 brackets/side, entry canopy east.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `6a455142-07ae-4416-95c7-4fa04d112662` v3, score 14.8, dist 324.3 m,
area 1046 m², name Severs Building, sources OpenStreetMap.
identity_held: NRHP point 324m SE; named Severs Building 1046m2 matches 100x100ft+wing; near-point footprints are theatre/merged block
Anchor = footprint ring vertex-mean (-95.37312670, 35.75098874), never the NRHP point
(-95.37043317599995, 35.748644400000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 34×34 m block on footprint axes (u at 50.6°, front +v),
   flat roof, eave 32 m / total 33.5 m.
2. Openings/features: 6 front / 6 side bays over 10 floor band(s); band,canopy,steps.
3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.4, 0.38, 0.36, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: NRHP point 324m SE; named Severs Building 1046m2 matches 100x100ft+wing; near-point footprints are theatre/merged block") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003691 Severs Hotel
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point 324m SE; named Severs Building 1046m2 matches 100x100ft+wing; near-point footprints are theatre/merged block
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1912 ten-story red-brick hotel ~100x100ft plus two-story 46x49ft NW wing, flat roof, two-story base large fixed windows/multi-pane transoms, terra-cotta cornice above base, six vertical bands 1/1 windows, dentil cornice above ninth, bold projecting Sullivanesque top cornice 32 brackets/side, entry canopy east. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewe Model: 1. Massing: footprint-rooted 34×34 m block on footprint axes (u at 50.6°, front +v), flat roof, eave 32 m / total 33.5 m. 2. Openings/features: 6 front / 6 side bays over 10 floor band(s); band,canopy,steps. 3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.4, 0.38, 0.36, 1], water table, bands; lettering Match: score 14.8, dist 324.3 m, area 1046 m², name Severs Building, sources OpenStreetMap. identity_held: NRHP point 324m SE; named Severs Building 1046m2 matches 100x100ft+wing; near-point footprints are theatre/merged block Anchor = footprint ring vertex-mean (-95.37312670, 35.75098874), never the NRHP  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point 324m SE; named Severs Building 1046m2 matches 100x100ft+wing; near-point footprints are theatre/merged block
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1912 ten-story red-brick hotel ~100x100ft plus two-story 46x49ft NW wing, flat roof, two-story base large fixed windows/multi-pane transoms, terra-cotta cornice above base, six vertical bands 1/1 windows, dentil cornice above ninth, bold projecting Sullivanesque top cornice 32 brackets/side, entry canopy east. Stage-5 fix components: canopy, reveals (evidence-supported: canopy, reveals; unsupported/generic: none); triangles 4036->4308, bbox [48.2, 32.4, 48.2]->[48.2, 32.4, 48.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
