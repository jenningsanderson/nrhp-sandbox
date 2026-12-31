---
nrhp_ref: 80000314
name: Michael Reade House
state: new-hampshire
county: strafford
city: Dover
address: 43 Main St.
gers_id: b8f66163-f269-45ea-a1c7-6fa747b1c898
overture_version: 2
status: finished
lon: -70.8722082
lat: 43.196684
eave_height_m: 6.2
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000314.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000314.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000314
sculpt: sculpt.py
anchor:
  lon: -70.8722082
  lat: 43.196684
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000402a6ad5d3b751c048403b962d994540945c0f70d2b751c067c17a922a994540545cb0afd0b751c03765b84b2c994540002a0b15d2b751c017e4784f2f994540402a6ad5d3b751c048403b962d994540
  bbox:
  - -70.8723043
  - 43.1966117
  - -70.8721122
  - 43.1967563
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 0b6cf77a-5eef-429e-bbf1-8d9450ebb49a
  judge_agent: 7e20d308-a741-48b8-8184-2bb9ed34e52b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000314 — Michael Reade House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

c.1780 central-chimney frame dwelling 2.5 stories, five-bay facade central doorway with late-19th-c. hood, 2/2 sash, side-gable roof, clapboard; rear shed wing removed. Photo viewed: white clapboard, 5-bay front, flat hood on brackets, raised entry steps, gable side with 2 windows.

## Match decision

REJECTED tranche top d7141912 'Chapel + Main' 434.8 m2/84 m and nearer f3f0910d/d873fbc8 (no address convergence, oversize). Reassigned to b8f66163 (in Sawyer tranche candidates) named 'In Motion Chiropractic', whose published address is 43 Main St = Reade House address; plan 12.3x10.4 m house scale. identity_held: reassignment beyond this ref's candidate list, address-verified.
Anchor = footprint ring vertex-mean (-70.8722082, 43.1966840), never the NRHP point.
Mapillary not used — NPS text/photos were sufficient.

## Model / stages / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -55.9°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps/dormers as documented; lettering not modelled.

Heights eave 6.2 m / total 8.9 m from nomination form, stated dimensions and photo proportion.

## Judge reviews

# Judge review — 80000314 Michael Reade House
Judge agent: separate judge
Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Address-verified reassignment still needs index confirmation; entry hood is flat slab and attic/gable windows are missing.
footprintProblem: unsure-match
2.5-storey white clapboard, side gable, central chimney and five-bay facade match nomination/photo.
Central door, raised steps and regular 2/2 sash rhythm are correct.
Bracketed hood is present in simplified form.
Identity scrutiny: 43 Main St address convergence is strong, but footprint came from another ref's candidate list.
