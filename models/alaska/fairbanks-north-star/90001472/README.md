---
nrhp_ref: '90001472'
name: Main School
state: alaska
county: Fairbanks North Star
city: Fairbanks
address: Jct. of Seventh Ave. and Cushman St.
gers_id: 9c71ee80-fa9f-4378-af30-571821612b3a
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -147.72119248947368
lat: 64.83972485263158
eave_height_m: 12.4
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001472.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001472.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001472
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-h sculptor
  judge_agent: 186a4403-bf93-4b7c-a35d-27b9f7734e81
  fix_agent: 0e8b06e9
  rejudge_agent: 3ce678a7-b133-4b50-b2c9-e302124a650b
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -147.72119248947368
  lat: 64.83972485263158
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000cb129d65167762c0142bfe4ac2355040def5e340197762c0551a8c6cc2355040d2191879197762c0abe2d759be3550400b838d46197762c0f96e4e80bc3550401dda1198187762c029b407b5ba35504083740c23187762c0b252f7b7ba355040475c5bd3177762c078cab447b9355040d48e2caa0f7762c035a7dc8eba3550407edef9ea0f7762c0c4d155babb35504060dc572f107762c035176eafbb3550409e020583107762c0a5564e31bd355040fb44f9dd0f7762c0ab894f4bbd355040957cec2e107762c02def05c1be3550408f7461ff107762c081bf4ea0be3550407a9cb34f117762c044e68013c0355040987043e7107762c01b7edc23c03550403ca41820117762c014bb6c2ac1355040ad6fbb2b167762c0f75f4260c03550409e85f35f167762c05c81d71dc1355040cb129d65167762c0142bfe4ac2355040
  bbox:
  - -147.7218595
  - 64.8394336
  - -147.7206622
  - 64.8399917
publishable: false
---

# 90001472 - Main School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- Three-story reinforced concrete Art Deco 1934, lower floor partly below grade; 4,000sqft gymnasium extending 51ft west centred on rear facade; modelled after Federal Building

## Match decision

named Fairbanks City Hall footprint 2551m2/61.3x59.5m at 0.1m (Main School converted to city hall, identity convergence); three-story school + gym modeled inside merged/too-big footprint
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: three-story school block + west gym.
2. Openings: classroom windows 3 floors, entry doors, gym windows.
3. Materials: concrete Art Deco, cornice band, flat roofs.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: see Stage 5 fix / Judge reviews. Candidate = stage 5.

## Palette / heights

Wall [0.82, 0.8, 0.75, 1], roof [0.45, 0.45, 0.44, 1], accent [0.2, 0.22, 0.25, 1], texture concrete. Eave 12.4m, total 12.9m.

## Gaps

- Merged/too-big footprint (city hall additions); gym direction mapped -u provisionally

## Stage 5 fix (2026-12-30, judge 186a4403 largest discrepancy)

Vertical piers between bays and spandrel bands each floor on both long facades; stepped entry surround; flagpole over entry; gym windows/door both sides. 1934 block+gym anchored to historic frontage.

Not addressed / residual: 2,551 m² footprint includes later additions (named Fairbanks City Hall): placement provisional, gym side provisional.

Candidate = stage 5 (`rounds/stage-5.gltf`); render verified (`render.png`). Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `too-big`.

## Judge reviews

Independent judge 186a4403 scored stage 3 3.5/3.5/3/3.5/2 = 3.10, HELD (see JUDGE.md). Stage-5 fix applied by fixer 0e8b06e9 (did not judge).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.2 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/2.0), footprintProblem `too-big`.
