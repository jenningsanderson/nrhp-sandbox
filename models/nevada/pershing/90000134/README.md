---
nrhp_ref: 90000134
name: US Post Office--Lovelock Main
state: nevada
county: pershing
city: Lovelock
address: 390 Main St.
gers_id: 9af5637e-0438-4f54-a96a-bfbda28a03de
overture_version: 2
status: finished
held_reason: null
lon: -118.475306175
lat: 40.1805794
eave_height_m: 6.0
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000134.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000134.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000134
anchor:
  lon: -118.475306175
  lat: 40.1805794
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002afd29fa689e5dc0eb40310d1e174440feb627486c9e5dc0dda0acce20174440da4d3adb6d9e5dc0e61368661c1744403b34d18c6a9e5dc0f3b3eca4191744402afd29fa689e5dc0eb40310d1e174440
  bbox:
  - -118.4754551
  - 40.1804701
  - -118.4751573
  - 40.1806887
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 1bb13eab-f84f-4a83-a59f-444a8412e250
  judge_agent: 5f5da2fd-9eb2-4a0a-80d8-1c8511e0adf9
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000134 — US Post Office--Lovelock Main

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

US Post Office--Lovelock Main (1938), 390 Main St, Lovelock.
Evidence: NPS Text Section 7 + Photos pp.1-3 viewed (p.4 interior mural).
One-story buff brick on raised concrete basement platform, symmetrically
arranged Starved Classical, flat five-bay front facing south on Main St,
entry + flanking window bays recessed with inward-stepping brick courses,
smaller end bays with soldier-course arches only, flat built-up tar roof,
metal coping, double-hung wood sash (3/3 interior bays, 1/1 exterior),
double entry doors + transom, broad entry stair, side windows in Photo 3.
Match: 9af5637e point-in-footprint, 332.9 m2, 19.5x17.0 m, score 90.
Frame u=ESE along front, v=NNE; front -v.

## Match decision

9af5637e score 90.0, point-in-footprint, 332.9 m2 — clear margin. Overture height 7.03 m roughly consistent with parapet. Anchor = footprint ring vertex-mean (-118.475306175, 40.1805794),
never the NRHP point. Footprint 332.9 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.0 m, total 6.4 m. Eave/parapet 6.0 m one-story on raised basement from Photos 1-3; total 6.4 m coping.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 90000134 US Post Office--Lovelock Main

Independent judge (did not sculpt), Nevada tranche 1-0, stage-3 candidate.
Evidence: README, nomination Section 7 text in tranche cache, nomination
photos, pipeline render, plus depth-buffer re-render to separate model
geometry from the pipeline renderer's painter-sort diagonal occlusion
(not scored as a model defect).

Section 7/photos: one-story buff brick on raised concrete platform, symmetrical five-bay Starved Classical front, recessed centre three bays, smaller end bays, flat tar roof/metal coping, broad stair, side windows. Render matches massing, platform, stair, flat roof and regular side windows. Point-in-footprint 332.9 m2, score 90.

Scores (massing/openings/features/materials/footprint, 0-5):
massing 4, openings 4, features 3, materials 4, footprint 5.
Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

Final scores: 4/4/3/4/5 = 4.00
Verdict: PASS
Largest discrepancy: Recessed entry/flanking bays read as dark slabs; inward-stepping brick courses and soldier-course arches are simplified, sign lettering absent.
footprintProblem: none

Regression/detail check: stage-3 is first judged round (no prior judged
version to regress against); window/bay regularity checked — no irregular
overlapping opening shapes introduced. Silhouette details checked against
photos/text (chimneys, dormers/belfry, signage, portico/dome/porch as
applicable) — discrepancies are in Largest discrepancy / fix below, not
renderer occlusion diagonals.

Fix instructions: Optional: model stepped brick reveals as concentric frames rather than dark panels, add soldier-course arch detail and coping contrast. No footprint change.
