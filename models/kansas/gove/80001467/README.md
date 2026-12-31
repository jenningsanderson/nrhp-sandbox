---
nrhp_ref: '80001467'
name: Grainfield Opera House
state: kansas
county: gove
city: Grainfield
address: Main and 3rd Sts.
gers_id: 4e1f6cc5-83c3-48dc-8c7f-3900fbf48e03
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -100.4657399
lat: 39.1133571
eave_height_m: 8.6
total_height_m: 11.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001467.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001467.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001467
sculpt: sculpt.py
anchor:
  lon: -100.4657399
  lat: 39.1133571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dfb023c4cb1d59c036a094ff7f8e4340561234c1cb1d59c0f22895f0848e4340bec74f99d11d59c0c2a4f8f8848e434047663f9cd11d59c0061cf807808e4340dfb023c4cb1d59c036a094ff7f8e4340
  bbox:
  - -100.4659186
  - 39.1132812
  - -100.4655612
  - 39.113433
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001467 — Grainfield Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD 3/3/2/3/4 = 3.0 (footprintProblem none); stage-5 fix awaiting re-judge.

## Evidence

1887 two-story brick opera house, SW corner Main/3rd facing east, 50x100ft, stone foundation/water table, ornate Mesker Bros cast/galvanized-iron front: double storefront (double doors, display windows, cast-iron columns), five-bay upper front with fleur-de-lis motif and arched heads, central pedimented parapet tablet 'OPERA'; nearly-flat metal roof behind parapet, pitched on three sides; south enclosed exterior stair to auditorium, small upper windows stone lintels/sills, 2 chimneys S wall; rear cellar/ground entrances, open stair, hoist beam, brick-arch windows; north paired openings stone lintels/keystones, full-size upper windows, 3 chimneys N wall. Photos PDF viewed (east front).

## Match decision

Chosen GERS `4e1f6cc5-83c3-48dc-8c7f-3900fbf48e03` v2, score 90.0, dist 0.0 m,
area 516.3 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, dist 0, area 516.3m2, margin 61.9 over 1150m2 merged southern neighbour (rejected); 16.7x30.8m vs documented 15.2x30.5m.
Anchor = footprint ring vertex-mean (-100.4657399, 39.1133571), never the NRHP point [-100.46587396999996, 39.11331815500006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.7×30.8 m frame (u at -90°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, dormers/porch/steps/signage masses as documented; lettering not modelled.
5. Fix (judge largest discrepancy: Mesker iron front illegible as flat plane): five upper bays rebuilt as paired arched sash with iron pilasters between bays and fleur-de-lis motif medallions on the frieze; storefront entablature and cornice made proud boxes; 'OPERA' tablet enlarged with pediment cap and blank inscription panel (lettering still not modelled); roof flattened behind parapet (hip ridge 9.7→8.95 m); south enclosed exterior stair built as a walled, shed-roofed mass with door/window (was landing only) and rear open stair added. Regression check vs stage-3: bay rhythm regular, chimney count unchanged, no undocumented ornament beyond documented motif/entablature.

Eave 8.6m/parapet 9.5m/total 11.15m pediment (stage5) from two-story form + photo proportion vs 16.7m front; Overture height 5.98m rejected as too low for two stories+parapet. Gaps/inference flagged in held_reason, match decision and
evidence above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos (or text-only, where noted) were the evidence base.

## Judge reviews

# Judge — 80001467 Grainfield Opera House

Independent judge (ks2), not the sculptor. Evidence: nomination Section 7 and Photos
(cache-ks2-2) vs render of candidate.gltf. 1887 two-story brick opera house facing east,
50x100 ft, stone foundation/water table, ornate Mesker Bros cast/galvanized-iron front
with double storefront, cast-iron columns, five-bay upper front with fleur-de-lis motif
and arched heads, central pedimented parapet tablet 'OPERA', nearly flat metal roof
behind the parapet pitched on three sides, south enclosed exterior stair, small upper
south windows, two south and three north chimneys, rear entrances/stair/hoist beam.

Scores: 3/3/2/3/4 = 3.0
Verdict: HELD
Largest discrepancy: the ornate Mesker iron front reads only as a flat accent plane with tall arched openings; the five-bay upper front with paired sash under arches, storefront entablature and pedimented 'OPERA' tablet are not legible as the building's defining facade.
footprintProblem: none

Critique: massing/roof 3 — long two-story block and parapet are correct, but the grey
hipped roof is too prominent for a nearly flat roof behind the parapet. Openings/bays 3 —
five upper bays, double storefront doors/display windows and side/rear openings are
placed, though upper bays should read as paired windows under arched heads and side
windows are sparse. Features 2 — storefront columns, cornice bands, parapet tablet,
hoist beam and five chimneys are present, but fleur-de-lis ironwork, the enclosed south
stair (only a landing mass) and rear open stair are missing/simplified. Materials/color
3 — brick walls, pale iron front and grey metal roof are plausible from evidence.
Footprint fit 4 — point-in-footprint match, 16.7x30.8 m vs documented 15.2x30.5 m.

Regression/detail check: front bays are evenly spaced with no overlapping-window
regression; chimneys are correct in count/silhouette, no dormers/statue/spire expected;
'OPERA' signage is a blank tablet only. Fix round should rebuild the east iron front
reading and flatten the roof behind the parapet.

## Re-judge stage-5 (independent, not sculptor/fixer)
Evidence: Section 7 + Photos (cache-ks2-2) vs stage-5 render, compared with stage-3.
Final scores: 3/3.5/3/3/4 = 3.3
Verdict: HELD
Largest discrepancy: Mesker front improved (paired arched sash, pilasters, proud entablature/cornice, enlarged OPERA tablet) but still cramped/illegible at building scale, and grey roof still reads as a prominent pitched hip rather than nearly flat behind the parapet.
footprintProblem: none
Critique: massing/roof 3, openings/bays 3.5 (five paired upper bays, double storefront, side/rear openings regular), features 3 (fleur-de-lis medallions, enclosed south stair and rear stair now built, five chimneys; ironwork simplified, OPERA lettering blank), materials/color 3 (brick/pale iron/grey metal plausible), footprint fit 4 (point-in, dimensions close to 50x100 ft).
Regression/detail check: bays evenly spaced, no overlap regression vs stage-3; chimney count/silhouette correct, no dormers/statue/spire expected.
