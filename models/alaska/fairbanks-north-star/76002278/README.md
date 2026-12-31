---
nrhp_ref: '76002278'
name: Immaculate Conception Church
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: 115 N. Cushman St.
gers_id: 79a4a822-e08d-46ae-9395-edb796981b7d
status: finished
held_reason: null
lon: -147.7216706909091
lat: 64.84534741818182
eave_height_m: 6.4
total_height_m: 17.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76002278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76002278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76002278
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  footprint_problem: too-big
  held_reason: null
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.7216706909091
  lat: 64.84534741818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c00000029852f02197762c092e7fa3e1c3650401393dc061a7762c02d7eae111c36504005dd5ed2187762c071dea40e17365040d33659fe177762c006cc8d33173650408f537424177762c030794d5917365040e80e07ae177762c0b1db6795193650400a3ce6f2157762c02eb594e2193650408c48145a167762c0451f3d8f1b365040d9c81a9a177762c0e6badf571b365040af777fbc177762c0f2930fe61b365040e795a1e0187762c0454d4fb31b36504029852f02197762c092e7fa3e1c365040
  bbox:
  - -147.7219271
  - 64.8451573
  - -147.7214293
  - 64.845474
publishable: true
---

# 76002278 - Immaculate Conception Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 3 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/3.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Log church moved across Chena River on ice 1911; major addition 1914; 115 N Cushman St
- Photos: steep gable nave, tall square tower with open belfry and steep spire + cross at front corner, 2-3 story side/rear addition with regular windows, one-story annex

## Match decision

named Immaculate Conception Parish 460.4m2/34.9x21.6m h~6.5 at 12m; church + 1914 addition modeled inside oversized parish footprint
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: steep-gable nave + spire tower + rear addition + annex.
2. Openings: nave windows two levels, tower door/gothic window.
3. Materials: light siding over log, dark roof/spire, cross.

## Palette / heights

Wall [0.78, 0.75, 0.68, 1], roof [0.38, 0.38, 0.37, 1], accent [0.2, 0.2, 0.2, 1], texture clapboard. Eave 6.4m, total 17.6m.

## Gaps

- Footprint too-big (parish complex); tower/addition arrangement from photos, orientation provisional

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 3.5 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/3.0), footprintProblem `too-big`.
