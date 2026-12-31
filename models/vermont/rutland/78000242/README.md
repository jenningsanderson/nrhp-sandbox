---
nrhp_ref: '78000242'
name: Hydeville School
state: vermont
county: Rutland
city: Castleton
address: W of Castleton on VT 4A
gers_id: ffa57e7f-7123-4f9c-8401-0f7451202c79
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Tower moved to the
  front and rebuilt in documented levels (round-arch entrance/sign, slate third level, open belfry/balustrade,
  bellcast roof/finial) with 5x3 fenestration and pilasters fixes stage 3; still held because bounds 21.3x15.7
  m are much deeper than the documented 64x32 ft (19.5x9.8 m), side windows are sparse, and the footprint
  is assumptive-nearest.
lon: -73.22982111627907
lat: 43.60538999534884
eave_height_m: 7.2
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000242
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Tower moved to
    the front and rebuilt in documented levels (round-arch entrance/sign, slate third level, open belfry/balustrade,
    bellcast roof/finial) with 5x3 fenestration and pilasters fixes stage 3; still held because bounds
    21.3x15.7 m are much deeper than the documented 64x32 ft (19.5x9.8 m), side windows are sparse, and
    the footprint is assumptive-nearest.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
footprint_problem: assumptive nearest (6.5m); tower projection inside footprint
sculpt: sculpt.py
anchor:
  lon: -73.22982111627907
  lat: 43.60538999534884
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002c000000dfe98486b44e52c0a8bdd2437ecd4540d3c89d88b44e52c07839364c7ecd45403804d891b44e52c0786748707ecd4540508bc1c3b44e52c0308738317fcd454062c8a0c9b44e52c0e3bbde477fcd45408be88d49b54e52c0f59c99057fcd4540911b8f63b54e52c012e456f77ecd45407ad9c067b54e52c0e964a9f57ecd4540df2b0483b54e52c007ac66e77ecd45401ae8908ab54e52c01eee34e37ecd454014cc9882b54e52c09b3d2bc47ecd45401ad18778b54e52c01e92109b7ecd4540fd5bb862b54e52c0a8bdd2437ecd4540b5673b4bb54e52c08aecdee57dcd4540e5ebd742b54e52c049fd50c47dcd4540dfcfdf3ab54e52c0318d70a47dcd45409d3c7661b54e52c03d974e907dcd45403818456ab54e52c0c019468b7dcd4540a39d899fb54e52c0fba7c06e7dcd4540e48c17c1b54e52c0c6f0225d7dcd4540f60e12fdb54e52c019c16b3c7dcd4540c7a17e17b64e52c03708292e7dcd45407f202f5ab64e52c0cc99ed0a7dcd4540d87f9d9bb64e52c0612bb2e77ccd4540d8c4b8d1b64e52c008fa55ca7ccd4540ba4fe9bbb64e52c079e349777ccd4540737275b6b64e52c0f02d51627ccd45403dbbd7a4b64e52c0af10b11c7ccd45405b029596b64e52c0e46b2ae67bcd45409dac0782b64e52c01494a2957bcd45404392b476b64e52c0d9a9036a7bcd4540323ecc5eb64e52c0e557bd0d7bcd45402c22d456b64e52c062a7b3ee7acd4540b5a9ba47b64e52c01b8524b37acd4540c6cf903bb64e52c0215c01857acd4540676b3304b64e52c0b6076bad79cd45404cee66fcb14e52c03e6f74df7bcd4540758181d6b24e52c07248b42e7fcd4540ec83d151b34e52c0ef6998eb7ecd45400f88c6c9b34e52c02aca00ab7ecd45407af601edb34e52c0cb93b5977ecd4540bc13a232b44e52c0a2e6f5717ecd454003081f4ab44e52c054ed89647ecd4540dfe98486b44e52c0a8bdd2437ecd4540
  bbox:
  - -73.2299084
  - 43.6052758
  - -73.2296134
  - 43.6054468
publishable: false
---

# 78000242 — Hydeville School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1898 Hydeville School: wood-frame clapboard 2-story, hipped roof, 64x32 ft 5x3 bays, central projecting tower two levels above roofline: round-arch entrance, sign, slate-clad third level, open belfry with balustrade, bellcast pyramidal slate roof + finial; 6/6 windows, fluted corner pilasters.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen ffa57e7f score 33.5, dist 6.5m, area 263m2; evidence ['dist 6.5m']. Rejected neighbours: d12d2519 (9, 31m), 303c26f0 (0, 293m). Anchor = footprint ring vertex-mean (-73.22982111627907, 43.60538999534884), never
the NRHP point ([-73.22969144199999, 43.60525882300004]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest (6.5m); tower projection inside footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 20°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.2, 3.4), (4.6, 6.6)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 7.2 m, roof ridge 10.5 m, overall 15.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.3/5**
(massing_roof 2.5, openings_bays 2,
features 2, materials_color 2.5,
footprint_fit 2.5). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged) (score 33.5, 6.5m, area 262.8m2).
Footprint problem: assumptive nearest (6.5m); tower projection inside footprint.
Largest discrepancy: Hip roof and central tower mass read, but tower is solid with pyramidal cap instead of round-arch entrance/sign, slate third level and open belfry with balustrade/bellcast roof/finial; 5x3-bay fenestration sparse, pilasters absent, beige clapboard.

Stage-5 changes, addressing that discrepancy first: Central tower moved from the rear to the front (it was modelled on the back elevation, sign band included) and rebuilt in its documented levels: round-arch entrance and sign band at the base, slate-clad third level, open belfry with arched openings and balustrade, bellcast pyramidal slate roof with finial; regular 5x3 fenestration restored on front and sides with fluted corner pilasters, white clapboard against slate.
Generic fenestration regression also fixed where present: documented
front/side bay counts restored (they were swapped on E/W fronts), a single
centre door instead of twin generic doors on even-bay fronts, and regular
narrower sash. Clean final `sculpt.py` (no stage parameter, no superseded
geometry); `candidate.gltf` == `rounds/stage-5.gltf`, package rebuilt with
`build-sculpting-package`. Regression/detail pass vs stage 3: rendered
stage-5 candidate compared with the stage-3 render and nomination
text/photos; overlay roofs that produced a jumbled silhouette were removed
where they appeared, no unevidenced signature detail added, regular
window/bay rhythm retained. **Verdict pending independent re-judge;
stage-3 scores above kept, no new score claimed, status remains held.**
Full judge record in `JUDGE.md`.
