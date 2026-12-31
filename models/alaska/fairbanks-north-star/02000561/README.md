---
nrhp_ref: '02000561'
name: City Hall, Old
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: 410 Cushman St.
gers_id: f618c751-efbb-48a3-802f-1b40bf3138e3
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -147.72119873333335
lat: 64.84187481666667
eave_height_m: 8.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000561.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000561.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000561
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.72119873333335
  lat: 64.84187481666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000dfa9db34117762c09c20a0b1e5355040d8f0f44a197762c0f06316ebe535504026bc4e34197762c0235f5331df355040cf3ddaee147762c04cb0ee0edf3550409032e202107762c0f98381e7de355040c26856b60f7762c03b45fde4de355040dfa9db34117762c09c20a0b1e5355040
  bbox:
  - -147.7218375
  - 64.8417294
  - -147.720668
  - 64.8421581
publishable: false
---

# 02000561 - City Hall, Old

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Concrete two-story Art Deco; original 48x50ft, 50ft east elevation on Cushman principal; ~24x30ft addition; stepped-back elements
- Photos: flat-roofed 2-story block, horizontal banding, 5-bay principal facade with central entry and canopy, taller rear/side addition mass

## Match decision

point-in-footprint 2333m2/72.7x62.7m h~13.0 merged downtown block; documented concrete two-story Art Deco city hall original 48x50ft + ~24x30ft addition modeled inside merged footprint
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: 48x50ft two-story block + addition, flat roofs.
2. Openings: 5-bay facade windows, central entry.
3. Materials: concrete, Art Deco banding, entry canopy/steps.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.82, 0.8, 0.75, 1], roof [0.45, 0.45, 0.44, 1], accent [0.2, 0.22, 0.25, 1], texture concrete. Eave 8.2m, total 8.6m.

## Gaps

- Merged footprint: model position within block provisional; addition placement provisional

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Infilled apparatus-bay doors added on front (3) and west side (2) with panel lines; stepped-back piers, parapet medallions and central roof flagpole with shield added. Model anchored as documented 48×50 ft hall + addition, Cushman frontage.

Not addressed / residual: Merged 2,333 m² downtown-block footprint: placement within block remains provisional; rematch/split needed for footprint fit.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/2.0), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 4/3.5/3/4/2 = 3.30, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 4.0/3.5/3.5/4.0/2.0), footprintProblem `too-big`.
