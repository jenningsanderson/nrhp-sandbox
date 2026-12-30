---
nrhp_ref: 524739
name: Hawthorne USO Building
state: nevada
county: mineral
city: Hawthorne
address: 950 E St.
gers_id: e86cae06-1e50-457d-aa2d-cdeb9324e3a5
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -118.6241762125
lat: 38.531324825
eave_height_m: 3.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000703.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000703.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000703
anchor:
  lon: -118.6241762125
  lat: 38.531324825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000036b7f8caf2a75dc06e895c7006444340292e7d9ef5a75dc056478e7406444340a6ab85a3f5a75dc09669ea2bfe434340bf27d6a9f2a75dc0aeabb827fe4343402b68ffa8f2a75dc0a1f7c610004443405624cbeeeea75dc08fbae70a00444340cd85dbebeea75dc074f0a72105444340cb76cfcbf2a75dc0862d87270544434036b7f8caf2a75dc06e895c7006444340
  bbox:
  - -118.6243676
  - 38.5311937
  - -118.6239576
  - 38.531447
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1bb13eab-f84f-4a83-a59f-444a8412e250
  judge_agent: 5f5da2fd-9eb2-4a0a-80d8-1c8511e0adf9
  fix_agent: 2ef486dc-d918-4bbf-886d-27f1dee7cb58
  rejudge_agent: 49ca8180-eeb6-420e-8b70-31c6d226e2e4
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000703 — Hawthorne USO Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Hawthorne USO Building (1941, opened Jan 1942), 950 E St.
Evidence: NPS Text Section 7 + Photos pp.1-3 viewed. 90x160 ft standard USO
Type D Federal Recreation Building, modified I plan: central rectangular
gable-roofed social hall/stage, shallow back-stage wings at rear (east, no
windows), front (west) entry/lobby with half-hipped roof, bilaterally
symmetrical hipped-roof front wings (N restrooms, S offices/kitchen), row of
metal windows each side of double doors on front, two windows in each front
wing, three small windows S hall wall + two S front wing, two brick chimneys
(one at hall gable peak, one rear of N front wing), composition shingle roof,
green synthetic masonry veneer (1950s/60s) over originally white clapboard
(remains in gables), no ornament.
MATCH FLAG (reassigned): top candidates near NRHP point are 46-162 m2
fragments/houses, far too small for a 90x160 ft hall; chosen e86cae06
(782.4 m2, extent 35.7x28.0 m, 85.0 m SW of NRHP point) by size/address
convergence (950 E St; footprint width 28 m = 90 ft, length short of 160 ft
so footprint fit provisional). Anchor = footprint ring vertex-mean.
Frame u=east (hall axis), v=north; front bar at -u, hall extends +u.

## Match decision

Reassigned by size/address: rejected 9e29d0e9 (56.2 m2, 3.2 m), 881d2f72 (162.1 m2), a9355cfd (46.0 m2), 88c43331 (135.7 m2) near NRHP point as far too small for the documented 90x160 ft Type D hall; chosen e86cae06 (782.4 m2, 85.0 m SW, score 25.0) whose 28.0 m width matches 90 ft and which sits at 950 E St. Length 35.7 m vs stated 160 ft (48.8 m) — footprintProblem candidate, anchor unverified. Anchor = footprint ring vertex-mean (-118.6241762125, 38.531324825),
never the NRHP point. Footprint 782.4 m2, dist 85.0 m,
score 25.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.8 m, total 8.2 m. Eave 3.8 m front wings / hall ridge 8.2 m from Photos 1-3 proportion (door/person scale, tall hall gable); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round, HELD judge)

Largest first: hall lengthened/narrowed within the trace (27x13.6 m vs 28x17 m) and front bar shallowed for Type D I-plan proportions; explicitly NOT stretched to documented 48.8 m -- footprint remains too-small/truncated (782 m2, 85 m from NRHP point) and flagged. White clapboard gable ends (trim), rear gable vent per Photo 3, rear stage doors (back-stage wings otherwise windowless as documented), brick chimneys clear of ridge. Regression check vs stage 3 (render): regular front window rows and three small south hall windows retained.

## Judge reviews

# Judge review — 02000703 Hawthorne USO Building

Independent judge (did not sculpt), Nevada tranche 1-0, stage-3 candidate.
Evidence: README, nomination Section 7 text in tranche cache, nomination
photos, pipeline render, plus depth-buffer re-render to separate model
geometry from the pipeline renderer's painter-sort diagonal occlusion
(not scored as a model defect).

Section 7/photos: modified I-plan, central gable hall, hipped front wings, half-hip entry, front window rows, 3 small S hall windows, 2 brick chimneys, green veneer/white gables. Render shows those elements and regular front rows, but hall too short/wide in proportion, entry sign band is a plain slab, gable white clapboard not distinguished, rear elevation blank beyond documented no-window wings.

Scores (massing/openings/features/materials/footprint, 0-5):
massing 3, openings 3, features 3, materials 3, footprint 2.
Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Model is 36 m long (u -17..19) vs documented 90x160 ft (27.4x48.8 m) Type D plan; chosen footprint 782.4 m2/extent 35.7x28.0 m truncates the hall, so I-plan proportions are compressed and rear back-stage wings read as a blank slab.
footprintProblem: too-small

Regression/detail check: stage-3 is first judged round (no prior judged
version to regress against); window/bay regularity checked — no irregular
overlapping opening shapes introduced. Silhouette details checked against
photos/text (chimneys, dormers/belfry, signage, portico/dome/porch as
applicable) — discrepancies are in Largest discrepancy / fix below, not
renderer occlusion diagonals.

Fix instructions: Do not stretch silently to 48.8 m off-footprint: first verify identity/extent of e86cae06 against address/aerial (85 m from NRHP point); if footprint is truncated, record too-small and either rematch/merge trace or sculpt documented length with anchor/footprint mismatch flagged. Then lengthen hall, narrow it relative to 28 m front bar, add white gable ends, keep regular window rows.

## Independent re-judge — stage-5 candidate (HELD fix round)

Independent re-judge (did not sculpt, judge stage 3, or fix), Nevada
tranche 1-0. Evidence: nomination Section 7 (90x160 ft Type D,
modified I plan, hipped front wings, half-hip entry, three small south
hall windows, two brick chimneys, green veneer with white clapboard
gables) + Photos 1-3 in tranche cache, README match record,
depth-buffer renders of candidate vs stage-3. Fix verified: hall
lengthened/narrowed and front bar shallowed within the trace for
better I-plan proportions, white gable ends and rear gable vent added,
brick chimneys clear of the ridge, rear stage doors added with
back-stage wings otherwise windowless. Regression check vs stage 3:
regular front window rows and three south hall windows retained, no
irregular openings introduced. Remaining: overall length still
compressed to the 35.7 m trace vs documented 48.8 m, entry sign band
plain, and the documented green synthetic masonry veneer is absent
(walls read cream/tan like the gables).
Re-Judge scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Footprint too small/truncated: 782.4 m2 trace, 35.7x28.0 m extent, 85 m from NRHP point vs documented 90x160 ft (27.4x48.8 m) Type D plan, so hall proportions stay compressed; green veneer also missing.
footprintProblem: too-small
