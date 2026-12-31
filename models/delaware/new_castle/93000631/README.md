---
nrhp_ref: '93000631'
name: Tatnall, Joseph, House
state: delaware
county: new_castle
city: Newport
address: S. James St., W side, near Christiana Cr., Christiana Hundred
gers_id: f093898d-4fff-49ed-9182-947ae3bcca42
overture_version: 2
status: finished
lon: -75.60955985833333
lat: 39.71090218333333
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000631.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000631.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000631
anchor:
  lon: -75.60955985833333
  lat: 39.71090218333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c93f8e4102e752c0055bdbca01db43404028397103e752c00b7a6f0c01db434058e0d00003e752c053a236bbffda434087eb072b04e752c0548ec9e2feda4340daa447f803e752c001d8254ffeda43402d44e27904e752c04e475bf0fdda43407b9c0e0904e752c0209be447fcda43403a3a538d03e752c03767e9affcda4340f84ac56b03e752c085d61e51fcda4340acfe08c300e752c0315cc246feda4340e184f87601e752c0ee7a698a00db4340cfba46cb01e752c01299034e00db4340c93f8e4102e752c0055bdbca01db4340
  bbox:
  - -75.6096482
  - 39.710824
  - -75.6094215
  - 39.7109922
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000631 — Tatnall, Joseph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

'five bays wide, two rooms deep, 2-1/2 stories in height with a gambrel roof', principal facade south to Christiana Creek; ca.1750 east two bays + later-18th-c. west three bays; ca.1915 1-1/2-story gambrel ell on north, one-story hip-roofed brick sunporch east end, vault with false hipped roof west end. Brick partially stuccoed (stucco south/east, exposed brick north/west), slate gambrel, pent roof spans south facade, central 8-panel door + 4-pane transom, 9/9 east + 12/12 west first floor, 6/9 second floor all five bays, east end four small second-story windows + attic window, west attic two 6/3. Photo p.1 south/east viewed.

MATCH: Top candidate chosen: exact name 'Joseph Tatnall House', dist 0.3 m; footprint main rectangle + north ell + west vault projection matches text. East sunporch taken as east strip of footprint (inferred split).

Identity confidence: confident — exact name + 0.3 m + ell/vault plan. Chosen GERS f093898d-4fff-49ed-9182-947ae3bcca42 v2,
score 55.9, dist 0.3 m, area 193.7 m2,
Overture height 4.9159159660339355, name 'Joseph Tatnall House', evidence ['dist 0.3m', "name-sim 0.65 'Joseph Tatnall House'"].
NRHP point [-75.60953192199997, 39.710840860000076] (never the anchor).
Anchor = footprint ring vertex-mean (-75.60955985833333, 39.71090218333333), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.6 m. Eave 5.6/gambrel ridge 8.6, ell ridge 7.4 m from 2.5 stories + photo; Overture height 4.92 m below eave.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled above and in the sculpt.py docstring.

## Judge reviews

# Judge NJ35 — 93000631

Final scores: 4.0/4.0/3.5/3.0/4.0 = 3.70
Verdict: PASS
Largest discrepancy: Stucco palette/texture applied everywhere, losing exposed brick on north/west and brick ell/sunporch/vault.
footprintProblem: none

Massing/roof 4.0: 2.5-story gambrel main block, east hip sunporch, west false-hip vault and north ell match photo/text; ell roof is a plain gable not gambrel. Openings/bays 4.0: five-bay south facade (four first-floor windows plus central door, five second-floor), east four small second-story plus attic, west two attic and sunporch glazing correct. Features 3.5: south pent roof, boxed cornice and water-table bands, steps and two ridge chimneys present; pent is a flat slab without brackets and chimneys rise above stated total height. Materials/color 3.0: WALL pale stucco [0.80,0.76,0.68] stucco texture and slate-grey ROOF [0.36,0.38,0.42] correct for south/east and roof, but no brick differentiation for north/west or the ca.1915 brick additions (palette scored, not render). Footprint fit 4.0: exact name at 0.3 m, main/ell/vault plan matches, sunporch split inferred and labelled. Identity confidence: confident - 'Joseph Tatnall House' plus plan convergence.
Identity: confident
