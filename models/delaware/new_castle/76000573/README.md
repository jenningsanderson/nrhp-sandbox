---
nrhp_ref: '76000573'
name: Academy of Newark
state: delaware
county: new_castle
city: Newark
address: Main and Academy Sts.
gers_id: dea38ec9-80f3-45c4-ae3b-99e055ef67e3
overture_version: 2
status: finished
lon: -75.74909936666667
lat: 39.68289624444444
eave_height_m: 11.6
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000573.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000573.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000573
anchor:
  lon: -75.74909936666667
  lat: 39.68289624444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004881aa76f2ef52c0bd5708066bd743408f13cbd2f3ef52c07c968c086bd743404e524fd5f3ef52c01fb4684b67d7434084544090f2ef52c0f534bb4967d74340a348ade6efef52c00d77894567d74340d9e841e6efef52c04242942f68d743401b6bda20eeef52c08303102d68d74340278cc11eeeef52c0ab1a29006bd743404881aa76f2ef52c0bd5708066bd74340
  bbox:
  - -75.7492574
  - 39.6828391
  - -75.7489087
  - 39.6829539
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000573 — Academy of Newark

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (unjudged).

## Evidence

Section 7: 'original portions ... are now the east and west wings. A later connection created the present facade'; western building 1841, eastern 1842, middle 1872; 'principal structure, on the west, is three stories high over an English basement. It is four bays wide, with four interior end chimneys. The low-pitched roof supports a square two-level enclosed cupola'; 'portico in the western portion is two bays wide, supported by fluted columns'; 'central three-bay, three-story section features segmental-arched windows'; eastern building 'three stories high over an English basement, three bays wide', no portico. Photo p.1 viewed: raised portico with broad steps, white square cupola, chimneys, segmental-arched centre/east windows. Academy Square park itself not modelled.

## Match decision

Top candidate chosen: Overture name 'Academy Building', score 50.4, dist 3.2 m, area 351.2 m2. Identity confident. Footprint is one merged outline for the three joined sections (west+centre deeper south, east shallower); decomposed west/centre/east by the documented 4+3+3 bays. Photo suggests centre/east front slightly recessed, footprint north front is straight - footprint followed, flagged.

Chosen GERS dea38ec9-80f3-45c4-ae3b-99e055ef67e3 v2, score 50.4, dist 3.2 m,
area 351.2 m2, Overture height 7.956836700439453, name 'Academy Building',
evidence ['dist 3.2m', "name-sim 0.55 'Academy Building'"]. NRHP point [-75.74922421599996, 39.68281077300003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.74909936666667, 39.68289624444444), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: West block u-13.5..-3.5, centre u-3.5..6, east u6..16.3 (v-3.3..6.3), all three stories over basement with low hip roofs, west two-bay portico with steps, square two-level white cupola on west roof, four west chimneys, corbelled cornice bands.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/porticos as documented; lettering not modelled.

Heights: eave 11.0 m, total 15.6 m. Three stories over English basement, eave 11.0 m, low roof 12.6 m, square two-level cupola to 15.6 m from Photo p.1; Overture height 7.96 m is below the three-story eave in the photo, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring and match decision above.

5. Fix round (stage-5, judge HELD 3.3, largest discrepancy: cupola one squat
   level swallowed by hip roofs; west block not dominant): rebuilt the square
   cupola as two true levels per Section 7/Photo p.1 -- large lower white level
   (4.4 m square, one tall centred window per face), wide cornice, low pyramid
   skirt, smaller set-back upper level (2.4 m square, one window per face)
   under a flat cornice cap, total still 15.6 m. West block raised to eave
   11.6 m with a lower-pitched roof (ridge 12.5 m); centre/east lowered to
   eave 10.2 m (ridges 11.3/11.2 m) with top window rows and cornice bands
   following, so the principal west structure dominates. East windows made
   segmental-arched like the centre; undocumented centre/east chimneys removed
   (four documented west chimneys kept, raised with the roof); east cornice
   band split to follow its shallower south wall. Render checked both
   isometric sides: two cupola levels read clearly above the west roof, bay
   rhythm regular, no added complexity without evidence.

## Judge reviews

# Judge review — 76000573 Academy of Newark (tranche NJ10, separate critical judge)

Final scores: 3.0/3.5/3.0/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: The signature square two-level white cupola is modelled as one squat window level under a pyramid cap, largely swallowed by the overlapping hip roofs.
footprintProblem: merged

Identity confidence: high — Overture 'Academy Building' 3.2 m away; the single outline merges the west/centre/east sections, decomposed by the documented 4+3+3 bays.

Justification: Massing/roof 3.0 — three joined three-story-over-basement sections are present but at near-equal heights with three overlapping hip roofs, flattening the west block's principal-structure dominance in Photo p.1. Openings/bays 3.5 — 4/3/3 bay rhythm is regular, centre segmental-arched, basement openings included; west first floor is sparse beside the door and east windows are plain rectangular. Features 3.0 — two-bay west portico with columns/steps and four west chimneys present, but cupola is one level not two, corbelled cornice is only a plain band, and extra centre/east chimneys are undocumented. Materials/color 3.5 — brick palette, pale cupola/portico trim, dark low roofs. Footprint fit 3.5 — merged outline followed including the straight front (photo suggests slight centre/east recess, flagged in README).

## Re-judge — stage-5 fix (NR8, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Cupola upper level is squat and tray-capped with an over-wide pyramid skirt, less tall/pilastered than Photo p.1, though now clearly two levels.
footprintProblem: merged

Identity confidence: high — unchanged; Overture 'Academy Building' 3.2 m away, merged west/centre/east outline decomposed by documented 4+3+3 bays.

Justification: Massing/roof 3.5 (was 3.0) — west block raised to 11.6 m eave over 10.2 m centre/east with lower-pitched roof, so the principal structure now dominates as in Photo p.1; three overlapping hips remain simplified. Openings/bays 3.5 — regular 4/3/3 rhythm, centre and now east segmental-arched, basement openings kept; no regularity regression. Features 3.5 (was 3.0) — square cupola rebuilt as two true white levels (large lower, set-back upper, one window per face) standing clear of the roof, two-bay portico/steps kept, four documented west chimneys only (undocumented centre/east chimneys removed); corbelled cornice still a plain band. Materials/color 3.5 — scored from sculpt.py palette (flat renderer ignores wall texture): brick WALL [0.5,0.28,0.22] with brick texture, pale trim cupola/portico, dark low roofs. Footprint fit 3.5 — merged outline followed, straight front retained per footprint. Passes at threshold: mean 3.5, none below 3, footprint 3.5.
