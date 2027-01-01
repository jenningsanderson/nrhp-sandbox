---
nrhp_ref: '96000400'
name: Masonic Temple Building
state: iowa
county: Guthrie
city: Stuart
address: 1311 N. 2nd St.
gers_id: 0996536d-9cdb-426d-befa-0aaf75cfe0c2
status: held
held_reason: "independent re-judge mean 3.20 below bar / footprint too-big; see JUDGE.md Re-Judge"
footprint_problem: too-big
lon: -94.31875813
lat: 41.50517819
eave_height_m: 13.6
total_height_m: 21.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000400.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000400.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000400
quality:
  verdict: HELD
  score: 3.20
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-7 stage-5 HELD; see JUDGE.md Re-Judge"
  footprint_problem: too-big
  held_reason: "independent re-judge mean 3.20 below bar / footprint too-big; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.31875813
  lat: 41.50517819
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12.json (geometry supplied for wave)
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000001100000029cc7b9c699457c0f6d4eaababc04440dbfae93f6b9457c0f6d4eaababc04440c3b81b446b9457c0dcf3fc69a3c04440b0ae0ad4629457c03bfc3559a3c04440c7f0d8cf629457c062f3716da8c044403e079623649457c062f3716da8c044405649641f649457c0732a1900aac044400fb743c3629457c002b7eee6a9c044400fb743c3629457c0fcc56cc9aac0444037fc6eba659457c0cc41d0d1aac0444037fc6eba659457c04963b48eaac044400c01c0b1679457c04963b48eaac044400c01c0b1679457c0bb0a293fa9c04440cbf78c44689457c0bb0a293fa9c04440e2395b40689457c048fb1f60adc0444029cc7b9c699457c018778368adc0444029cc7b9c699457c0f6d4eaababc04440
  bbox: [-94.31906127929688, 41.50497817993164, -94.31852722167969, 41.50529861450195]
publishable: false
---

# 96000400 - Masonic Temple Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement, judged HELD), `stage-5.gltf` (fix round =
candidate, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. Regular strip-built windows throughout (no bowtie/X openings); wall
material carries `baseColorFactor`. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status: **held, independent-judged HELD at stage 3; stage-5 fix done, held pending re-judge**. Nomination fetched cache-first (not in iowa nps-cache;
sequential paced fetch, no 429) and Section 7 read, photos viewed as noted
below; Mapillary not needed.

## Evidence (nomination description read; photos viewed)

1894, Merrill and Smith, wall-bearing brick, 48 ft wide x 90 ft deep (14.6x27.4 m), three floors and basement, small fourth floor leading to clock tower. Fronts south on North 2nd Street at west end of original half-block of brick structures, party wall to adjacent east building. Shops first floor, professional offices second, Masonic lodge third (18-ft ceilings), library fourth north of tower. Layered south front capped by gable supporting clock tower; detailed late-Victorian windows aligned floor over floor; tower lines up over first-floor entrance, second-floor windows and third-floor balcony/entrance. Stone cornice over shop windows/below second windows, stone lintels/transoms, metal balcony bay and cap cornice, wood/decorative-metal clock tower (1894 date, clock faces, louvered belfry, weathervane), arched leaded-glass entrance transom with Masonic emblems. Dark-green exterior trim/sash, light warm-grey brick molding, green roof tiles. 450-sq-ft stage addition north of east half. Photos: front, front+east, west side, tower detail, rear.

## Match decision / footprintProblem

Index candidate kept for identity (point in footprint) but 43.3x33.9 m/1,103 m2 outline merges the temple with the east party-wall commercial block: footprintProblem too-big. Temple modelled as documented western 14.6x27.4 m portion (x -24.0..-9.4, front south y=-21.2 to y=6.2 in anchor-local coords), stage addition north of east half. No reassignment (smaller candidates are across-street/north neighbours, not 48x90 south-fronting block). Anchor vertex-mean of merged ring, unverified.

## Stages

1. Massing: footprint-locked volumes/roofs/towers/porches as evidenced.
2. Openings/features: regular rectangular/arched openings at documented bay counts.
3. Materials/refinement: bands/cornice/coursing/trim, palette below. Judged HELD (see JUDGE.md).
5. Fix round addressing judge's largest discrepancy (regular windows kept, wall `baseColorFactor` kept): roof lowered/flattened behind parapet (flat slab + shallow hip, no large gable), tower rebuilt with gabled belfry cap, louvered belfry arches S/W/E, enlarged clock faces S/W/E and 1894 date ticks, west-side windows enlarged floor-over-floor (5 regular arched bays x 3 floors); NB long wall visible in SE render is east party wall, blank by evidence - west windows are opposite elevation; merged footprint kept too-big. Candidate = stage 5 (`rounds/stage-5.gltf`), held pending independent re-judge; scores above are stage-3 judge scores, not re-judged.

## Palette / heights

Red brick, light warm-grey stone/brick molding (trim), dark-green sash/trim and roof tiles, pale clock faces. Eave 13.6 m, total 21.5 m to tower cap (photo proportion). Wall [0.52, 0.32, 0.26, 1] (baseColorFactor set, texture brick), roof [0.3, 0.34, 0.3, 1], accent [0.22, 0.28, 0.34, 1].

## Gaps

- East party-wall neighbours in merged footprint not modelled; clock numerals/emblems simplified to pale discs/ticks; interior lodge/theatre not modelled.
- Independent judge complete 2026-12-31 (see JUDGE.md); footprint verdict confirmed by judge.

## Independent judge (2026-12-31, did not sculpt)

**HELD** mean 3.00 — massing/roof 3.0, openings/bays 3.0, features 3.5, materials/color 3.5, footprint fit 2.0; footprint_problem `too-big`. Largest discrepancy: Long side wall is blank brick vs photographed west-side windows, and a large green gable roof replaces the low/flat roof behind the front parapet/gable; clock tower cap is a plain pyramid vs ornate gabled louvered belfry. Merged footprint also covers east party-wall block. Full review in `JUDGE.md`.

## Stage-5 fix (2026-12-31, held pending re-judge)

Roof lowered/flattened behind parapet (flat slab + shallow hip, no large gable), tower rebuilt with gabled belfry cap, louvered belfry arches S/W/E, enlarged clock faces S/W/E and 1894 date ticks, west-side windows enlarged floor-over-floor (5 regular arched bays x 3 floors); NB long wall visible in SE render is east party wall, blank by evidence - west windows are opposite elevation; merged footprint kept too-big. Regular strip-built windows throughout (no bowtie/X/irregular-overlap regression); wall material carries `baseColorFactor`. Render `render.png` regenerated from stage-5 candidate. Not re-judged yet; verdict/scores remain stage-3 HELD.

## Independent re-judge — stage 5 (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.20 (massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.0); status `held`, publishable: false, footprint_problem: too-big. Prior stage-3 mean 3.00. See JUDGE.md Re-Judge for critique/fixes. No sculpt edits made by re-judge.
