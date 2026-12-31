---
nrhp_ref: '84000851'
name: St. Anthony's Roman Catholic Church
state: delaware
county: new_castle
city: Wilmington
address: W. Ninth and N. DuPont Sts.
gers_id: b9bf7ca3-8e1d-4342-ba0e-9c0fa8d851e2
overture_version: 1
status: finished
lon: -75.56676386666668
lat: 39.75264069166666
eave_height_m: 11.0
total_height_m: 33.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000851.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000851.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000851
anchor:
  lon: -75.56676386666668
  lat: 39.75264069166666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000649e4b2748e452c07a64bd6257e0434012610d6146e452c0ea807fa54ee043401470198142e452c01228075850e043409c8136de42e452c0ffca4a9352e04340a82ff08142e452c02f7df9ae52e04340cc05d3d542e452c0f9ed354e54e04340eabfbd2143e452c0e17d552e54e0434018df612445e452c09359187d60e043405d7c1bac49e452c09a081b9e5ee04340e1eaa5ce48e452c0ea4141295ae04340103e946849e452c031ac87d459e04340f33e8ee648e452c07403aa2457e04340649e4b2748e452c07a64bd6257e04340
  bbox:
  - -75.5669966
  - 39.7524001
  - -75.5665591
  - 39.7529446
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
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

# 84000851 — St. Anthony's Roman Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1926 Italian Romanesque, uncoursed rusticated ashlar light-brown stone, set diagonally; single-story shrine/chapel bays full length of east/west walls with circular windows, five arched clerestory stained windows above; rose windows north+south; ornate south entrance portico (St Zeno model) on two columns, bronze doors, terra-cotta reliefs; medium-pitch brick-red tile gable roof, bracketed cornice, stone cross; west bell tower over baptistry, pilaster corners, double-arched belfry, three vertically arranged windows on N/S/W, red tile tent roof, metal cross (Photos 1-2).

## Match decision

REASSIGNED: top candidate cb4df6d5 is 'Saint Anthony of Padua School' (2306 m2, point-in-footprint) - wrong building; chosen 2nd candidate b9bf7ca3 'Saint Anthony of Padua Roman Catholic Church', score 49.9, dist 11.3 m, 1344 m2, matching name/use/dimensions. Chosen GERS b9bf7ca3-8e1d-4342-ba0e-9c0fa8d851e2 v1, score 49.9,
dist 11.3 m, area 1344.1 m2, Overture name "Saint Anthony of Padua Roman Catholic Church",
height None, evidence ['dist 11.3m', "name-sim 0.85 'Saint Anthony of Padua Roman Catholic Church'"]. NRHP point [-75.56671189299993, 39.75304639600006]
(never the anchor). Anchor = footprint ring vertex-mean (-75.56676386666668, 39.75264069166666), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands and
   documented features; lettering/relief not modelled.

Heights: eave 11.0 m, total 33.5 m. Nomination: church ~187 ft long x 75 ft wide x 45 ft tall (57x22.9x13.7 m), bell tower 110 ft = 33.5 m total; nave eave 11.0 m.
Uncertainties: Tower placed on SW flank near entrance per Photo 1/footprint bulge; portico relief/statue not modelled in detail; aisle widths regularised.

5. Stage-5 fix (judge largest discrepancy): narrowed to documented 75 ft / 22.9 m total width — nave 20→16 m, aisles to ±11.45 m, entrance facade 22→18 m, tower flank flush within 22.9 m (was ~30.5 m extent). Tower walls raised to 31.3 m with low tile cap to documented 33.5 m (was 5.5 m pointed tent); belfry raised accordingly, south rose raised clear of portico, arched portico relief field added, columns/portico narrowed. Render checked: facade taller/less squat, red roof no longer dominates, low tower cap as Photo 1. candidate.gltf = rounds/stage-5.gltf.

## Judge reviews

# Judge — 84000851 St. Anthony's Roman Catholic Church (separate critical judge NJ25, did not sculpt)

Final scores: 3.0/3.5/3.0/4.0/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Model is too wide (nave plus aisles ~27 m, tower flank to ~30.5 m) versus documented 75 ft / 22.9 m width, so the red roof dominates and the facade reads squat.
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Materials judged on sculpt WALL palette/texture (renderer ignores wall texture and shows beige).

Justification: Massing/roof: nave, single-story side aisles, entrance block and west tower present, but excess width and a too-pointed 5.5 m tower tent (photo: low tile cap) distort proportions. Openings/bays: rose windows, five clerestory arches, circular aisle windows, double-arched belfry and three tower windows all present; south rose sits too low behind the portico hood. Features: portico columns and crosses present, but the signature arched portico/terra-cotta relief is only a small hood. Materials/color: light-brown ashlar palette/texture and brick-red tile roof correct. Footprint fit: reassigned church footprint is right, but modelled extent exceeds it and the documented plan.

Identity: Correct building; sculptor's reassignment away from Saint Anthony of Padua School to the named church is right.

## Re-judge NR21 (separate judge, did not sculpt/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge scores: 3.5/3.5/3.0/4.0/3.5 = 3.50
Verdict: PASS
Largest discrepancy: South portico is still only a small hood on two columns — the arched terra-cotta relief field and centre doors do not read in render, far from the ornate St Zeno portico in Photos 1-3.
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Materials judged on sculpt palette/texture (WALL light-brown ashlar [0.58,0.47,0.36], TEXTURE=ashlar, brick-red tile roof; renderer shows beige walls). Stage-5 fix verified vs stage-3 render and Photos 1-2: total width now documented 75 ft/22.9 m (nave 16 m, aisles to +/-11.45 m, tower flank flush), facade taller/less squat, tower walls raised to 31.3 m with low tile cap to 33.5 m replacing the pointed tent, south rose raised clear of the portico hood; rose windows, five clerestory arches, circular aisle windows and double-arched belfry retained with no regression. Footprint problem resolved from too-big to none; identity correct (reassigned church, not Saint Anthony of Padua School).
