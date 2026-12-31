---
nrhp_ref: '88000380'
name: KENI Radio Building
state: alaska
county: Anchorage
city: Anchorage
address: 1777 Forest Park Dr.
gers_id: 0770179c-89d5-4e63-813d-08b1d02fe6a4
status: finished
held_reason: null
lon: -149.92532092000002
lat: 61.20538696
eave_height_m: 7.7
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000380
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-g sculptor
  judge_agent: 97ac642f-5dbd-465b-987a-ed815a9565dc
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -149.92532092000002
  lat: 61.20538696
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000003fe603029dbd62c0de9046054e9a4e40029a081b9ebd62c07442e8a04b9a4e40876aeff89bbd62c0f31318fc479a4e40637d03939bbd62c0056b9c4d479a4e4093a8177c9abd62c09f3d97a9499a4e403fe603029dbd62c0de9046054e9a4e40
  bbox:
  - -149.92555
  - 61.205301
  - -149.925108
  - 61.205506
publishable: true
---

# 88000380 - KENI Radio Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Candidate verified 2026-12-30: deleted and rebuilt no-arg, exit 0, byte-identical. No render.png saved yet; tranche-level render check was by contact sheet/sample. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/4.0), footprintProblem `none`.

## Evidence (nomination Section 7, read; Photos viewed)

- 2-story flat-roof reinforced-concrete Art Deco radio building, beveled corners, groove motifs, frieze and parapet, three bays, angled central bay with marquee, recessed entries, 2/2 windows with sidelights/transoms
- Photos: white streamlined concrete block, tall central fin/tower with KENI letters, horizontal groove bands, marquee canopy

## Match decision

point-in candidate 240m2/22.8x12.5m, h7.87; size and beveled-corner shape converge with KENI building
footprintProblem: `none` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 2-story Art Deco block on footprint with central fin.
2. Openings: three bays, recessed entry under marquee.
3. Materials: white concrete, groove/frieze bands, parapet.

## Palette / heights

Wall [0.88, 0.86, 0.82, 1], roof [0.48, 0.47, 0.45, 1], accent [0.2, 0.23, 0.27, 1], texture stucco. Eave 7.7m, total 11.4m.

## Gaps

- Beveled corners/angled bay simplified; KENI lettering as dark fin slab

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 3.5/3.0/3.5/3.5/4.0), footprintProblem `none`.
