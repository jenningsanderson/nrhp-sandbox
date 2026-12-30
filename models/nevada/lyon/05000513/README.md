---
nrhp_ref: 1311051
name: Fernley and Lassen Railway Depot
state: nevada
county: Lyon
city: Fernley
address: 675 E. Main St.
gers_id: 3312dc24-9e8d-4588-9b6b-217de504a5cd
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.23764291666667
lat: 39.6055196
eave_height_m: 4.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000513.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000513.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000513
sculpt: sculpt.py
anchor:
  lon: -119.23764291666667
  lat: 39.6055196
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d3aef83c35cf5dc0ed7195dd82cd434035a7dc8e3acf5dc0c3f2e7db82cd43406b47718e3acf5dc0d17eff417fcd4340221395b231cf5dc0b93c31467fcd4340b7d26bb331cf5dc016f142df82cd43401b4d897f33cf5dc082316cde82cd4340d3aef83c35cf5dc0ed7195dd82cd4340
  bbox:
  - -119.2379491
  - 39.6054461
  - -119.2374083
  - 39.6055564
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 142ff414-a065-4cab-9206-e12418447d98
  judge_agent: 4bdb5fc5-7ae3-437c-8d40-57edfab80816
  fix_agent: d15f8d65-91e0-4461-9faf-9f93106bc7d1
  rejudge_agent: 4c070f52-d1c6-4065-aa40-a82b9e03dbfe
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000513 — Fernley and Lassen Railway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement; candidate, judged stage).
Status held awaiting independent judge; no quality score claimed.

## Evidence (Section 7 read; nomination photos viewed unless noted)

1914 SP Common Standard #22 combination depot, 187x26 ft, wood drop siding, colonial yellow/brown trim, east open porch on 3 square posts, central 2nd-story stationmaster quarters piercing 1st roof with pyramidal hip roof + 3 chimneys, low hip 1st roof wide overhang, north rectangular bay window (5 tall windows), freight doors 2+2 N/S west + baggage doors, loading dock wrap west ~3 ft high, tall 4/1 windows. Photo 1: bay, porch, 2nd story pairs.

Heights: Eave 4.0/2nd ridge 8.6 m: 2-story centre + 1-story wings, Photo 1 proportions.

## Match decision

cand0 score 44.9, name exact, 20.1 m, 566 m2, 46.4x12.2 m incl dock south/porch east; model length to footprint (nomination 57 m incl dock), main depth 8 m, dock south-west, porch east (+u).
Chosen candidate index 0: score 44.9, dist 20.1 m, area 566.3 m2,
name 'Fernley and Lassen Railway Depot', evidence ['dist 20.1m', "name-sim 1.00 'Fernley and Lassen Railway Depot'"]. Anchor = footprint ring vertex-mean
(-119.23764291666667, 39.6055196), never the NRHP point [-119.23768328099999, 39.60573741400003].

## Stages

1. Massing: footprint-rooted volumes/roof forms per evidence.
2. Openings/features: doors/windows/bays per Section 7 + photos.
3. Refinement: bands/cornice/signage/steps/chimneys and palette; rendered
   check against nomination photo viewpoint where available.
5. Fix round (HELD 3.10, largest: 46 m model vs 187 ft nomination, bay/freight rhythm, flat dark roofs): extended to nomination 57 m centred on anchor (footprint too-small, still flagged), projecting north bay with 5 tall windows, 2+2 freight/baggage doors per side as plain panels, colonial yellow/brown palette, raised hip/pyramidal pitches. Regression: regular window/door rhythm retained, no X-braced panels added. Awaiting independent re-judge.

## Judge reviews

# Judge — 05000513 Fernley and Lassen Railway Depot

Independent judge (did not sculpt), Nevada tranche 1-1, 2026-12-30. Evidence: README, Section 7, nomination photos, candidate renders from two opposite corners.

Scores (massing/openings/features/materials/footprint, 0-5): 3.5/3/3/3/3
Final scores: 3.5/3/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: Model/footprint 46 m vs nomination 187 ft (57 m); north bay window and freight-door rhythm not legible, roofs too flat/dark
footprintProblem: too-small

Regression/detail: No earlier judged round to regress against; stage-3 candidate checked for opening regularity/bay rhythm and silhouette details (belfry/cupola/pediment/marquee/signage/chimneys/dormers as applicable). X-muntin/X-braced panels where present are a detail defect, not evidence-based complexity. Detail findings are in Largest discrepancy and Fixes.

Fixes: Extend/model to nomination length or document dock-inclusive extent; add projecting north bay with 5 tall windows, 2+2 freight+baggage doors, colonial yellow/brown palette, raise hip/pyramidal roof pitches.

## Re-Judge (independent, did not sculpt/judge/fix) — 2026-12-30
Evidence: Section 7, nomination photos, candidate (stage-5) renders from two opposite corners (z-buffer, texture-average wall colour), stage-3 renders for regression.
Re-Judge scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Roofs still too flat/low-pitched vs nomination photos and model extended beyond too-small footprint to 57 m nomination length; north bay small, dock oversized
footprintProblem: too-small
Regression vs stage-3: length, projecting bay, freight/baggage rhythm and yellow/brown palette improved; no X-braced panels, regular rhythm retained. Roof pitch remains main regression-resistant defect.
