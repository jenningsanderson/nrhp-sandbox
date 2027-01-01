---
nrhp_ref: '83002094'
name: Escoe Building
state: oklahoma
county: muskogee
city: Muskogee
address: 228-230 N. 2nd St.
gers_id: 00b841b3-3a21-4573-ba5e-595418ad6535
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held/merged: Haskell-named
  footprint rejected as different building; chose 524m2 SW footprint, modelled nomination
  size on anchor'
lon: -95.36958355
lat: 35.74954338
eave_height_m: 7
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002094
sculpt: sculpt.py
anchor:
  lon: -95.36958355
  lat: 35.74954338
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007f1a52a0aad757c055ede41df1df41402e1a321ea5d757c06393a1cfecdf41405f1734e3a3d757c0d841caf4f0df4140af175465a9d757c05f5be443f5df41407f1a52a0aad757c055ede41df1df4140
  bbox:
  - -95.3697892
  - 35.7494144
  - -95.3693779
  - 35.7496724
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
    noted, iteration continues; awaiting independent judge; identity_held/merged:
    Haskell-named footprint rejected as different building; chose 524m2 SW footprint,
    modelled nomination size on anchor'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002094 — Escoe Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1908 two-story red-brick (painted light gray) commercial 50x60ft, flat roof 2ft parapet, large fixed first-floor windows front/Court St, six 1/1 second front/nine side, cutaway NW corner entry, six brick pilasters Court side, tumbling brick frieze, ESCOE 1908 relief, crenellation, four interior chimneys.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `00b841b3-3a21-4573-ba5e-595418ad6535` v2, score 14.4, dist 25.6 m,
area 524 m², name None, sources OpenStreetMap, Microsoft ML Buildings.
identity_held/merged: Haskell-named footprint rejected as different building; chose 524m2 SW footprint, modelled nomination size on anchor
Anchor = footprint ring vertex-mean (-95.36958355, 35.74954338), never the NRHP point
(-95.36913639599999, 35.74966150300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16×19 m block on footprint axes (u at 64.2°, front +v),
   flat roof, eave 7 m / total 7.8 m.
2. Openings/features: 6 front / 9 side bays over 2 floor band(s); band,steps.
3. Refinement: brick wall palette [0.78, 0.76, 0.72, 1], roof [0.42, 0.4, 0.38, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: merged: Haskell-named footprint rejected as different building; chose 524m2 SW footprint, modelled nomination size on anchor") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002094 Escoe Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: merged: Haskell-named footprint rejected as different building; chose 524m2 SW footprint, modelled nomination size on anchor
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1908 two-story red-brick (painted light gray) commercial 50x60ft, flat roof 2ft parapet, large fixed first-floor windows front/Court St, six 1/1 second front/nine side, cutaway NW corner entry, six brick pilasters Court side, tumbling brick frieze, ESCOE 1908 relief, crenellation, four interior chimneys. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for Model: 1. Massing: footprint-rooted 16×19 m block on footprint axes (u at 64.2°, front +v), flat roof, eave 7 m / total 7.8 m. 2. Openings/features: 6 front / 9 side bays over 2 floor band(s); band,steps. 3. Refinement: brick wall palette [0.78, 0.76, 0.72, 1], roof [0.42, 0.4, 0.38, 1], water table, bands; lettering/signage  Match: score 14.4, dist 25.6 m, area 524 m², name None, sources OpenStreetMap, Microsoft ML Buildings. identity_held/merged: Haskell-named footprint rejected as different building; chose 524m2 SW footprint, modelled nomination size on anchor Anchor = footprint ring vertex-mean (-95.36958355, 35.74954338),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: merged: Haskell-named footprint rejected as different building; chose 524m2 SW footprint, modelled nomination size on anchor
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1908 two-story red-brick (painted light gray) commercial 50x60ft, flat roof 2ft parapet, large fixed first-floor windows front/Court St, six 1/1 second front/nine side, cutaway NW corner entry, six brick pilasters Court side, tumbling brick frieze, ESCOE 1908 relief, crenellation, four interior chimneys. Evidence Stage-5 fix components: parapet, pilaster, reveals (evidence-supported: parapet, pilaster, reveals; unsupported/generic: none); triangles 1128->1144, bbox [24.4, 7.4, 23.0]->[24.4, 7.4, 23.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
