---
nrhp_ref: '73001565'
name: Foreman, Grant, House
state: oklahoma
county: muskogee
city: Muskogee
address: 1419 W. Okmulgee St.
gers_id: df79333f-7dcf-4470-a5af-9cb5c6b760b9
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: nearest 64m2 is
  outbuilding-sized; chose 332m2 house footprint 20.7m south, assumptive'
lon: -95.38663195
lat: 35.75320453
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001565.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001565.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001565
sculpt: sculpt.py
anchor:
  lon: -95.38663195
  lat: 35.75320453
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b77c2425bdd857c024850daa68e04140f899c46abdd857c0a13028d368e0414046f2f0f9bcd857c0f9b770c56ae04140e03d5123bed857c03a5f47776be04140519a722abed857c08e2f90566be04140986e1283c0d857c0cebcc1bc6ce041405cc6f253c1d857c01e0a552069e04140039bcea9bfd857c0f448282268e041401b50caffbfd857c02b06fea666e04140b6ecb545bed857c031c96da065e041404c2256dabdd857c0425c397b67e04140e773ee76bdd857c090f9804067e04140b77c2425bdd857c024850daa68e04140
  bbox:
  - -95.3867998
  - 35.7531014
  - -95.3865342
  - 35.7533184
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
    noted, iteration continues; awaiting independent judge; identity_held: nearest
    64m2 is outbuilding-sized; chose 332m2 house footprint 20.7m south, assumptive'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001565 — Foreman, Grant, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1898 comfortable frame house, later fireplace/attic finished, minor exterior changes; photo shows one-story white frame cottage, cross-gable/hipped roof forms, front porch, tall narrow windows, trellis. Photos viewed.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `df79333f-7dcf-4470-a5af-9cb5c6b760b9` v4, score 19.3, dist 20.7 m,
area 332 m², name None, sources Microsoft ML Buildings.
identity_held: nearest 64m2 is outbuilding-sized; chose 332m2 house footprint 20.7m south, assumptive
Anchor = footprint ring vertex-mean (-95.38663195, 35.75320453), never the NRHP point
(-95.38677779599999, 35.75350426800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.9×23.2 m block on footprint axes (u at 63.7°, front +v),
   gable_u roof, eave 3.4 m / total 5.6 m.
2. Openings/features: 5 front / 4 side bays over 1 floor band(s); porch_full,chimney1.
3. Refinement: wood wall palette [0.88, 0.85, 0.76, 1], roof [0.4, 0.36, 0.33, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: nearest 64m2 is outbuilding-sized; chose 332m2 house footprint 20.7m south, assumptive") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 73001565 Foreman, Grant, House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 64m2 is outbuilding-sized; chose 332m2 house footprint 20.7m south, assumptive
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1898 comfortable frame house, later fireplace/attic finished, minor exterior changes; photo shows one-story white frame cottage, cross-gable/hipped roof forms, front porch, tall narrow windows, trellis. Photos viewed. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out under shared Model: 1. Massing: footprint-rooted 19.9×23.2 m block on footprint axes (u at 63.7°, front +v), gable_u roof, eave 3.4 m / total 5.6 m. 2. Openings/features: 5 front / 4 side bays over 1 floor band(s); porch_full,chimney1. 3. Refinement: wood wall palette [0.88, 0.85, 0.76, 1], roof [0.4, 0.36, 0.33, 1], water table, bands; l Match: score 19.3, dist 20.7 m, area 332 m², name None, sources Microsoft ML Buildings. identity_held: nearest 64m2 is outbuilding-sized; chose 332m2 house footprint 20.7m south, assumptive Anchor = footprint ring vertex-mean (-95.38663195, 35.75320453), never the NRHP point (-95.38677779599999, 35.7535042 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 64m2 is outbuilding-sized; chose 332m2 house footprint 20.7m south, assumptive
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1898 comfortable frame house, later fireplace/attic finished, minor exterior changes; photo shows one-story white frame cottage, cross-gable/hipped roof forms, front porch, tall narrow windows, trellis. Photos viewed. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets Stage-5 fix components: porch_gable (evidence-supported: porch_gable; unsupported/generic: none); triangles 804->810, bbox [32.7, 6.2, 30.2]->[32.7, 6.2, 30.2] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
