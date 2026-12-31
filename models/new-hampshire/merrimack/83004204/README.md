---
nrhp_ref: 83004204
name: Crippen, Henry J., House
state: new-hampshire
county: merrimack
city: Concord
address: 189--191 N. Main St.
gers_id: e7004e10-50a8-442f-a242-dc58c36396e5
overture_version: 2
status: finished
held_reason: null
lon: -71.54001622
lat: 43.21270978
eave_height_m: 8.6
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004204.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004204.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004204
sculpt: sculpt.py
anchor:
  lon: -71.54001622
  lat: 43.21270978
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000045ba9f5390e251c07c7e18213c9b4540c290306791e251c07160cd5c3b9b4540aa9619db90e251c0e8b00cbb399b45406e7bcc5191e251c0301b5366399b4540fd6662ba90e251c0fb3bdba3379b45405dd1f7648fe251c096422097389b4540a52435fe8ee251c0611bf164379b45404d2d5beb8be251c054c32396399b4540b20639398de251c06f12de793d9b4540fe97101890e251c0a6176b6e3b9b454045ba9f5390e251c07c7e18213c9b4540
  bbox:
  - -71.5401247
  - 43.212628
  - -71.53979
  - 43.2128136
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 608e3c9a-8b64-4110-ab5b-ff1107b05948
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004204 — Crippen, Henry J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

c.1879 French Second Empire brick townhouse (double), 3-story 4x3-bay principal block + 2-story 6x6 rear west extension, raised granite foundation, black slate mansard with wall dormers per bay, double-bracketed denticulated cornices, east facade full-height north+south bay windows, entries 2nd/3rd bays under 2-bay flat porch on paneled piers, arched 2/2 sash segmental arches cast-iron keystones/hoods, elaborate central 3rd-story double round-arch window pedimented hood, south 5-sided 2-story engaged tower, 3 interior brick chimneys. Photo viewed: east facade + north elevation.

## Match decision

Chosen e7004e10 v2 score90.0 dist0.0m (point in footprint) area325.9m2; confident. Main u-1.1..15.8/v-9.5..5.1, rear extension u-8.5..-0.1/v-5..7.8.
Anchor = footprint ring vertex-mean (-71.54001622, 43.21270978), never the NRHP point
(-71.54005494399996, 43.21265700500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 25.9°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps as documented; lettering not modelled.
5. Fix: black slate mansard (steep frustum + shallow cap) replacing plain hip on main and rear extension, wall dormers on every elevation, central double round-arch third-storey window with pedimented hood, full-height east bay windows, five-sided south tower with windows/cap, chimneys <=11.8m. Judge 3.00 HELD; awaiting re-judge.

Heights eave 8.6 m / total 11.8 m from nomination form/dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 83004204 Crippen, Henry J., House
Judge agent: 0b95d887-58a4-4c64-8755-92cbbff34b2d (separate judge)
Scores: M/O/F/Mat/FP = 2/3/2/4/4 = 3.00
Final scores: 2/3/2/4/4 = 3.00
Verdict: HELD
Largest discrepancy: Black slate mansard is modelled as a plain hip roof; rebuild as a steep mansard with wall dormers on every elevation and the central double round-arch window.
footprintProblem: none

Footprint fit is strong (NRHP point inside, main block plus rear west extension), and brick walls, granite base, porch on paneled piers and arched sash are right.
But the defining French Second Empire silhouette is lost: hip roof instead of mansard, dormers only on the east, no elaborate central third-storey double window (only a hood slab).
Full-height east bay windows are flattened and the south five-sided two-storey tower is a blank rectangular protrusion without roof or windows.
Three brick chimneys exist but exceed the stated 11.8m total height.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Central double-window hood and south tower cap remain crude slabs/pyramid; refine to photo profiles and verify rear-extension mansard/dormers.
footprintProblem: none
Improvement from 3.00: steep black slate mansard replaces plain hip, wall dormers on every elevation, central double round-arch window, full-height east bays and windowed five-sided south tower restore Second Empire silhouette.
Openings stay regular with no regression; chimneys capped at stated 11.8 m and footprint fit remains strong.
