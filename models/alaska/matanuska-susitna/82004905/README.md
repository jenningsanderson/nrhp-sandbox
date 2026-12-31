---
nrhp_ref: '82004905'
name: Fairview Inn
state: alaska
county: Matanuska-Susitna
city: Talkeetna
address: Main St.
gers_id: 3db2fa7b-55e9-42eb-bdd8-56eb3b3c8624
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -150.1133432888889
lat: 62.32336442222223
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004905.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004905.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004905
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-f sculptor
  judge_agent: null
  fix_agent: ba8df94a-da35-4289-a3af-9b282f7c436c
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -150.1133432888889
  lat: 62.32336442222223
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0106000000020000000103000000010000000a000000ef642607a2c362c0491fa97466294f40d4145c07a2c362c0f6b0bc5065294f40576cdd17a1c362c061f1e54f65294f40d1dbe918a1c362c0340f60915f294f40cf7701409fc362c09f4f89905f294f402068603f9fc362c00f9d9e7763294f40bdc458a69fc362c00f9d9e7763294f40f364eda59fc362c01fa0fb7266294f4022140088a0c362c01fa0fb7266294f40ef642607a2c362c0491fa97466294f4001030000000100000005000000584403679fc362c0701c1dfc69294f40feb04a8ea0c362c0356090f469294f4081334289a0c362c0137c783b67294f40f616c5619fc362c04e38054367294f40584403679fc362c0701c1dfc69294f40
  bbox:
  - -150.1135289
  - 62.3232289
  - -150.1131894
  - 62.3234392
publishable: false
---

# 82004905 - Fairview Inn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/2.0), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- 'two-story frame roadhouse-inn originally square, measuring 36 by 36 feet. A 12 by 20 foot addition... added to the north side'; 'medium-hipped pyramid roof with flat center, single center chimney'
- 'north and south facades each have four double-hung sash windows on second story; east/west three; ground floor paired windows with door between on south/east'
- Photo p.1: white siding two-story block, hip roof, FAIRVIEW INN sign band, lower annex at right, entry hood

## Match decision

named The Fairview Inn at 1.5m, 338m2/28.5x18.2m vs documented 36x36ft + 12x20ft addition (~143m2): footprint too-big/merged with bar annex, documented inn modeled inside it
footprintProblem: `too-big` (judge-confirmed 2026-12-30).

## Stages

1. Massing: documented square two-story inn + north addition, hip pyramid roof.
2. Openings: four-bay upper facades, paired ground windows, center door.
3. Materials: white siding, gray hip roof, sign band, entry hood, chimney.
4. Independent judge review (JUDGE.md), HELD 3.5/3.0/3.5/3.5/2.0 = 3.10.
5. Stage 5 fix: paired ground-floor windows flanking centre door (overlap removed), flat-centre hip roof; footprint too-big kept, annex orientation unverified. Candidate = stage 5.

## Palette / heights

Wall [0.87, 0.85, 0.8, 1], roof [0.48, 0.47, 0.45, 1], accent [0.16, 0.18, 0.2, 1], texture clapboard. Eave 6.4m, total 9.2m.

## Gaps

- Footprint too-big/merged; annex simplified, sign lettering not modeled

## Judge reviews

Independent judge (JUDGE.md): HELD, 3.5/3.0/3.5/3.5/2.0 = 3.10; footprintProblem `too-big`. Fix: Paired ground windows flanking door on south/east, flat-centre hip, verify annex side; keep too-big.

Stage-5 fix applied 2026-12-30 by fix agent: paired ground-floor windows flanking centre door (overlap removed), flat-centre hip roof; footprint too-big kept, annex orientation unverified. Openings are proud boxes and materials carry baseColorFactor from stage 5 (proud/baseColor).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.3 (massing/openings/features/materials/footprint 4.0/3.5/3.5/3.5/2.0), footprintProblem `too-big`.
