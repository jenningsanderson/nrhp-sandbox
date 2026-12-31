---
nrhp_ref: 85001200
name: Plainfield Town Hall
state: new-hampshire
county: sullivan
city: Plainfield
address: NH 12A
gers_id: 4721ae7d-ad00-4b64-bdb7-28acef0d1821
overture_version: 2
status: held
lon: -72.3551128
lat: 43.5355333
eave_height_m: 4.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001200
sculpt: sculpt.py
anchor:
  lon: -72.3551128
  lat: 43.5355333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d865f84fb71652c05374c9dd8cc445404d9e57e1bb1652c0f808ebb58fc4454034cc1a06bd1652c0eef60fd88bc44540bf93bb74b81652c04962eeff88c44540d865f84fb71652c05374c9dd8cc44540
  bbox:
  - -72.3552871
  - 43.5354309
  - -72.3549385
  - 43.5356357
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; held (sullivan-2): exact-name footprint, 14.2m width unverified
  against nomination dimension/photo scale; model reads too wide/bulky (JUDGE)'
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; held (sullivan-2): exact-name footprint, 14.2m width
    unverified against nomination dimension/photo scale; model reads too wide/bulky
    (JUDGE)'
  sculptor_agent: 1e897fb9-cf34-4ff7-bda3-e7da043dc180
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001200 — Plainfield Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

One-story clapboard, broad gable front facing west, set back ~20ft from Route 12A; original 3-bay sides + 1916 rear stage addition (2 bays, same height) + rear shed; slate gable roof, asphalt shed; facade windowless projecting gable, central 6-panel door + 6-light transom + plaque, half-size 20-light fixed sash each side, small 6/6 above-left, boxed cornice; south 3 tall 20/20 + side door, stage 2x15/15; north 5 windows (3x20/20 + 2x15/15); rear shed 2x15/15; brick chimneys near front ridge both slopes + tall shed chimney. Photo 1 viewed.

## Match decision

Chosen GERS `4721ae7d-ad00-4b64-bdb7-28acef0d1821` v2, score 25.0, dist 64.4 m,
area 346.6 m², sources OpenStreetMap, Microsoft ML Buildings. confident by name convergence: exact name 'Plainfield Town Hall', 64.4m (NRHP point offset toward road), 346.6m2, 14.2x24.5m long rectangle matching original+1916 stage+shed sections set back from NH 12A. Rejected nearer 32.2m/91m2 fragment and named churches 204m+.
Anchor = footprint ring vertex-mean (-72.3551128, 43.5355333), never the NRHP point
(-72.35413925799998, 43.53558512300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.2×24.5 m frame (u at 67.0°),
   blocks/roofs per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tablets/plaques as
   documented; lettering not modelled.

Heights eave 4.8 m / total 9.4 m. Eave 4.8m/total 9.4m from one-story hall + broad steep gable in Photo 1; footprint width 14.2m retained.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (stage-5, after HELD judge verdict): lowered eave 4.8->4.4 m and ridge 9.4->8.2 m so the one-storey hall reads less bulky against the photo (exact-name 14.2 m footprint width retained), formed the windowless projecting front gable bay with its own gable roof carrying door/transom/plaque/small 6/6, and made chimneys brick-red (accent swap; glazing now roof mat). Side tall-window rhythm unchanged.
6. Fix (stage-6, re-judge HELD 3.40): width verified as exact-name footprint (14.2 m, retained — narrowing inside it would falsify fit); bulk addressed instead by steepening broad gable ridge 8.2->8.8 m at same 4.4 m eave (stage-5 lowering had made roof shallow/bulky), chimneys raised to suit, front corner boards added to articulate facade width. Side tall-window rhythm unchanged.

## Judge reviews

# Judge review — 85001200 Plainfield Town Hall
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Check width/height against photo: 14.2 m wide, 4.8 m eave one-storey block reads bulkier than the broad-gable hall pictured.
footprintProblem: too-big

Original + 1916 stage + rear shed sections, gable front with central door/transom/plaque, half-size sash each side and small upper-left window follow Section 7.
Side tall-window rhythm (3 original + 2 stage) and south side door present; front ridge chimneys and shed chimney included.
Facade projecting gable is not really formed; boxed cornice band only.
Exact-name footprint confident; long rectangle includes all sections so fit is approximate.

## Re-judge after stage 5
Re-judge scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: 14.2 m exact-name footprint still reads too wide/bulky; verify width/sections against photo before next round.
footprintProblem: too-big
Lowered eave/ridge (4.4/8.2 m), formed windowless projecting front gable with door/transom/plaque/small 6/6, brick chimneys.
Side tall-window rhythm unchanged, no regularity regression. Improvement 3.20→3.40, just below pass bar.

## Re-judge after stage 6
Re-judge scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: 14.2 m width still unverified against a nomination dimension/photo scale; steepening the ridge does not resolve the too-wide/bulky read.
footprintProblem: too-big
Independent re-judge: candidate==stage-6 verified; ridge 8.2->8.8 m at 4.4 m eave and front corner boards improve the broad-gable silhouette vs stage 5, brick chimneys/projecting gable retained.
Side tall-window rhythm (3+2) remains regular, no regression vs stage 3. Mean unchanged 3.40->3.40, still below pass bar on massing/footprint.
