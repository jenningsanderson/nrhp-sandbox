---
nrhp_ref: 83004086
name: Weldwood
state: new-hampshire
county: cheshire
city: Dublin
address: Old Troy Rd.
gers_id: 14207bde-c356-4cc5-b731-347c24ed35ae
overture_version: 4
status: finished
held_reason: null
lon: -72.10659446
lat: 42.88843138
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004086
sculpt: sculpt.py
anchor:
  lon: -72.10659446
  lat: 42.88843138
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000001de15927d30652c0d8de5d1db6714540592ab9d4d20652c0800f5ebbb47145408a75aa7ccf0652c02c39dd68b67145402a6ad553d00652c089edee01ba7145409bf16c45d10652c0d1292389b9714540be0c6bcfd10652c01d03b2d7bb714540b22a6794d30652c08e345df4ba7145406a95aafed20652c060747973b87145402e1801bad40652c04f232d95b771454076543541d40652c02c257090b57145401de15927d30652c0d8de5d1db6714540
  bbox:
  - -72.1067338
  - 42.888328
  - -72.106414
  - 42.888545
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004086 — Weldwood

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: identity_held, awaiting independent judge. No judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

L-shaped 1.5-story frame farmhouse 1902-03, Greek Revival proportions: corner pilasters, deep cornice, 6/6 fenestration; early-20th-c. front porch-verandah with 3 large dormers above; large semi-octagonal bay window on east; 2 large brick central chimneys. Photo 1 viewed: long front verandah on slender posts, three gabled dormers, two chimneys, shutters.

## Match decision

ASSUMPTIVE identity_held: top candidate 14207bde 337.2m2 dist9.7m score30.3, L-shaped footprint matching L-plan text; next candidate 88m away. No name/address convergence in Overture, so identity_held flagged despite nearest<=25m.
Chosen GERS `14207bde-c356-4cc5-b731-347c24ed35ae` v4, score 30.3, dist 9.7 m, area 337.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.10659446, 42.88843138), never the NRHP point (-72.10646514799998, 42.88827360100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 19°).
2. Openings/features: doors/windows/dormers/bays per text/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/railings/buttresses as documented.

Heights eave 4.6 m / total 8.2 m from nomination description and photo
proportion. Unseen elevations follow documented rhythm; inference flagged above.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Judge HELD largest discrepancy addressed: Main bar depth slimmed 12.8 m to 8.0 m and north wing narrowed, west arm removed, restoring shallow L-plan farmhouse; corner pilasters with capitals added; verandah/dormers/bay/chimneys re-seated on slimmed massing, window spacing spread. Regression/detail check: window regularity and silhouette re-checked against nomination description; no invented dormers/ornament added. Saved as `rounds/stage-5.gltf`; awaiting independent re-judge (JUDGE.md untouched).

## Judge reviews

# Judge review — 83004086 Weldwood
Judge agent: 142285f1-c20b-4da0-971b-9b9e618877e2 (separate judge)
Final scores: 3/3/4/4/2 = 3.2
Verdict: HELD
Largest discrepancy: Main bar is far too deep (about 17.5 x 12.8 m); slim the L-plan massing to the shallow farmhouse in the photo.
footprintProblem: too-big
Long verandah on slender posts, three large dormers, semi-octagonal east bay, deep cornice and two brick chimneys are strong identity features.
Footprint-driven depth plus added north/west arms make a sprawling deep block unlike the shallow L-shaped 1.5-story farmhouse photographed.
Corner pilasters are missing and front door/window spacing crowds behind the verandah.
Identity at 9.7 m with L outline is plausible, but outline area/depth overstates the house, hence footprint 2.

## Re-judge after stage 5
Re-judge scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Front fenestration is sparse behind the verandah and shutters are missing; add shuttered 6/6 rhythm and brick-red chimney material if iterating further.
footprintProblem: too-big
Main bar slimmed 12.8 m to 8.0 m depth, north wing narrowed and west arm removed, restoring the shallow L-plan farmhouse; corner pilasters added and verandah/dormers/bay re-seated without regularity regression. Improvement vs prior mean 3.2. Outline remains too-big for the house (model now honestly underfills it), identity assumptive at 9.7 m.
