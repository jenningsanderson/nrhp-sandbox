---
nrhp_ref: 09000686
name: Jewel Theater
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 904 NE 4th St.
gers_id: 0a0cc9f6-c2a7-47a1-912b-1873870ac8c8
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: NRHP point about
  211 m north; named footprint used'
lon: -97.49702785
lat: 35.47123777
eave_height_m: 8.5
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000686.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000686.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000686
sculpt: sculpt.py
anchor:
  lon: -97.49702785
  lat: 35.47123777
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f06e6589ce5f58c0202ae8514cbc4140baced089ce5f58c0747973b856bc4140d10a6712d05f58c0e0b99cb756bc414007abfb11d05f58c0202ae8514cbc4140f06e6589ce5f58c0202ae8514cbc4140
  bbox:
  - -97.4970747
  - 35.4710791
  - -97.496981
  - 35.4713965
publishable: false
footprint_problem: none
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
    about 211 m north; named footprint used'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000686 — Jewel Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed)

Two-story brick Art Deco theatre at least 28 ft wide by 115 ft long, barrel-arch metal roof concealed by full-width arched parapet, central entrance, decorative tile, stone name plaque, keystone, brick header rows and Deco stone corner details; vertical sign documented in substitute location evidence. Mapillary not used.

## Match decision

Chosen GERS `0a0cc9f6-c2a7-47a1-912b-1873870ac8c8` v2, corrected-coordinate match, dist 3.8 m, area 297.7 m2, Overture name
"Jewel Theatre", sources ["OpenStreetMap", "Microsoft ML Buildings"]. NRHP point is about 211 m north; named Jewel Theatre footprint matches the corrected 904 NE 4th location and 28x115 ft theatre plan.
Anchor = footprint ring vertex-mean (-97.49702785, 35.47123777), never the NRHP point
([-97.49749590199997, 35.47327766800004]). Identity/evidence flags: identity_held: NRHP point about 211 m north; named footprint used.

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.4 x 8.3 m frame at 90.0 degrees
   (footprint fill 1.00), roof/massing form `jewel` from the evidence above.
2. Openings/features: 3-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.55, 0.3, 0.24, 1], roof [0.45, 0.45, 0.46, 1], accent [0.82, 0.78, 0.68, 1], texture `brick`.
Heights eave 8.5 m / total 10.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face; sign/frieze band (lettering not modelled). Addresses judge's largest discrepancy ("identity/footprint held: NRHP point about 211 m north; named footprint used") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 09000686 Jewel Theater
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-4 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point about 211 m north; named footprint used
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story brick Art Deco theatre at least 28 ft wide by 115 ft long, barrel-arch metal roof concealed by full-width arched parapet, central entrance, decorative tile, stone name plaque, keystone, brick header rows and Deco stone corner details; vertical sign documented in substitute location evidence. Model: 1. Massing: footprint-rooted 34.4 x 8.3 m frame at 90.0 degrees (footprint fill 1.00), roof/massing form `jewel` from the evidence above. 2. Openings/features: 3-bay principal rhythm and 2-floor/opening organization as documented or explicitly inferred in the evidence note. 3. Refinement: bands/cornices, porch/tower/ch Match: corrected-coordinate match, dist 3.8 m, area 297.7 m2, Overture name "Jewel Theatre", sources ["OpenStreetMap", "Microsoft ML Buildings"]. NRHP point is about 211 m north; named Jewel Theatre footprint matches the corrected 904 NE 4th location and 28x115 ft theatre plan. Anchor = footprint ring vert Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: NRHP point about 211 m north; named footprint used
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Two-story brick Art Deco theatre at least 28 ft wide by 115 ft long, barrel-arch metal roof concealed by full-width arched parapet, central entrance, decorative tile, stone name plaque, keystone, brick header rows and Deco stone corner details; vertical sign documented in substitute location Stage-5 fix components: parapet, arch, sign (evidence-supported: parapet, arch, sign; unsupported/generic: none); triangles 454->498, bbox [8.8, 10.8, 35.4]->[8.8, 10.8, 35.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
