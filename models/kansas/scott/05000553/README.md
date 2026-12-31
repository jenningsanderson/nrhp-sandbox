---
nrhp_ref: '05000553'
name: Shallow Water School
state: kansas
county: scott
city: Shallow Water
address: 180 Barclay Ave.
gers_id: 3cd88b18-2f0e-4b77-a259-3d540bc3edde
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; named footprint 153m from point, merged additions
lon: -100.91222151666666
lat: 38.37527466666666
eave_height_m: 4.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000553.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000553.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000553
sculpt: sculpt.py
anchor:
  lon: -100.91222151666666
  lat: 38.37527466666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dc114e0b5e3a59c09f1caace0f3043409f1b3ff9603a59c08ddfcac80f304340ecfda1f4603a59c0e9b23d1f0a3043406694788a663a59c0c5387f130a304340f5375783663a59c01db74e1201304340ee3724ff5d3a59c0536eec2301304340dc114e0b5e3a59c09f1caace0f304340
  bbox:
  - -100.9125086
  - 38.3750327
  - -100.9119871
  - 38.3754824
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; named footprint 153m from point, merged additions
  sculptor_agent: aafbf1bd-dfc5-4b64-93aa-00ec25b45383
  judge_agent: 8e371bab-1940-432c-9ce6-809441cb9e01
  fix_agent: e848a3b1-cd2c-4b5b-b193-53d2331f43e5
  rejudge_agent: 9c9cc10d-7b99-4eea-9c02-7da7dd4c0550
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000553 — Shallow Water School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1939-42 WPA one-story adobe (stucco-coated) Mission/Spanish Colonial Revival school, L-shaped plan, classrooms around central gymnasium, projecting wood posts and beveled/tapered piers dividing facades into bays, multi-paned steel windows. Main roof flat with parapet, gym gable roof (now composition shingles) with clerestory windows on east/west gable ends, large round stucco chimney at northeast corner, scuppers/downspouts between windows. South front symmetrical five bays, centre entrance with raised scalloped parapet, heavy timber brackets + wood canopy on timber poles, recessed entry (now enclosed, metal/glass doors), flanking bays each four windows (two smaller flanking two larger) between tapered piers with projecting timbers. East/west asymmetrical; 1962 stucco NW addition and 1964 tan-brick west addition, shop/garage NE modified. 11-ft ceilings. B/W Photos PDF viewed: white stucco, long south front, central gym gable, round chimney east.

## Match decision

REASSIGNED by name/size/plan convergence, identity_held: chosen named 'Shallow Water Elementary School' GERS score 19.6, dist 153.1 m from NRHP point, area 1685.0 m2. NRHP point appears offset north of the school site (no candidate within 55 m; nearest unnamed 72.7 m2 at 55.9 m is house-scale and rejected). L-shaped 45.5x49.7 m footprint matches nomination L-plan around central gym and continuing school use; likely merged with 1962/1964 additions, so footprint is complex/oversize vs original adobe core. Flagged complex + identity_held for judge/coordinator.
Chosen GERS `3cd88b18-2f0e-4b77-a259-3d540bc3edde` v1, score 19.6, dist 153.1 m, area 1685.0 m².
Anchor = footprint ring vertex-mean (-100.91222151666666, 38.37527466666666), never the NRHP point (-100.91269026099997, 38.37679829600006).

## Model / stages / palette / heights

1 Massing: L footprint as two flat-parapet stucco bars (south bar u -25..20.5, v -26.6..3.7; east bar u 4.6..20.5, v 3.7..23) 4.4 m, central raised gym gable (ridge E-W) to 8.2 m. 2 Openings: south five-bay rhythm (centre door, four-window bays), east/west classroom window rows, gym clerestories. 3 Refinement: parapet bands, tapered-pier/timber-post suggestion on south front, entry canopy on poles + raised scalloped parapet block, round NE chimney. Palette white stucco / grey-brown shingle gym roof / dark steel windows.

Heights eave 4.4 m / total 8.2 m. Eave 4.4m from 11-ft ceilings + parapet; total 8.2m gym ridge from photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (round 2, `rounds/stage-5.gltf` = candidate): flat roofs lightened and recessed behind raised white parapets with trim coping; central gym raised (walls to 6.3 m, ridge 8.6 m) with taller clerestories; south front regularised to symmetrical five bays (piers at bay boundaries, four larger windows per flanking bay), entry scalloped parapet raised/widened, canopy widened on timber poles. Regression vs stage-3: L massing/round chimney unchanged; footprint complex/identity flag retained.

## Judge reviews

# Judge — 05000553 Shallow Water School (independent judge, 2026-12-31)

Scores: 2/2/3/3/2 = 2.4
Verdict: HELD
Largest discrepancy: Central gymnasium gable and flat-parapet classroom roofs do not read as in NPS photo #1 — dark flat roof slabs cover the whole L and submerge the raised gym gable, so the white Mission Revival south front with symmetrical five bays is not legible.
footprintProblem: complex

Evidence: nomination Section 7 + B/W photos in cache-ks1-2 (shallow-ph-01..05, render-05000553.png) compared. One-story adobe/stucco, L plan around central gym, flat main roof with parapet, gym gable with clerestories, round NE chimney, south centre entrance with scalloped parapet/canopy on timber poles, flanking four-window bays between tapered piers.
Critique: L massing, low eave, canopy poles and round chimney present, and code palette is white stucco. But render shows a dominant dark roof plane, gym ridge/clerestories barely distinguishable, south window rhythm sparse/irregular rather than regular four-window bays, tapered piers/timbers weak. Footprint is named school 153.1 m from NRHP point, 1685 m2, likely merged original + 1962/1964 additions — identity_held/complex, oversize vs original core.
Regression/detail check: window regularity fails on south front; silhouette detail wrong emphasis (flat dark slab vs parapet + gym gable + scalloped entry parapet); chimney correctly round, no spurious spire/statue/signage. Fix: lighten/recess flat roofs behind parapets, raise/clarify gym gable and clerestories, regularise south bays.

## Re-judge stage-5 (independent re-judge, 2026-12-31)

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Central gymnasium gable still reads as a low wedge submerged in the large flat-roof planes, with east/west clerestories not legible, versus the raised gable gym behind the parapet in NPS photo #1; footprint remains the merged original + 1962/1964 additions complex.
footprintProblem: complex

Critique: Stage-5 fix is real — flat roofs lightened and recessed behind raised parapets with coping, south front regularised into symmetrical bays with regular four-window groups, entry scalloped parapet/canopy widened, round NE chimney retained. But massing is still dominated by broad tan roof slabs, the gym ridge (8.6 m) and clerestories do not read at map scale, and tapered piers/timber posts remain weak. Named footprint 153.1 m from NRHP point, 1685 m2, identity_held/complex, oversize vs original adobe core — footprint fit below pass bar.
Regression/detail check vs stage-3: no regression; window regularity improved, no irregular overlapping openings added, chimney correctly round, no spurious spire/statue/signage/dormers. Complexity added (parapet coping, regular bays) is evidence-based.
