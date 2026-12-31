---
nrhp_ref: '93001004'
name: Wells Village School
state: vermont
county: Rutland
city: Wells
address: N side of Main St. (VT Rt. 30)
gers_id: e69093fe-0bfa-4857-9896-5c0a132d741d
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Central pavilion
  with Syrian-arch entry, Palladian gable window and open bell tower, plus the 1987 rear addition partitioned
  as a lower mass, fix the stage-3 mega-block with no window-bank regression; still held because the addition
  is a long blank low block, pavilion detail reads small, and the c.1899 school remains oversize within
  the named footprint.
lon: -73.20664347499999
lat: 43.417848975
eave_height_m: 8.4
total_height_m: 16.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001004.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001004.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001004
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Central pavilion
    with Syrian-arch entry, Palladian gable window and open bell tower, plus the 1987 rear addition partitioned
    as a lower mass, fix the stage-3 mega-block with no window-bank regression; still held because the
    addition is a long blank low block, pavilion detail reads small, and the c.1899 school remains oversize
    within the named footprint.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: named footprint includes long 1987 rear addition; modelled as main block + rear ell
  mass
sculpt: sculpt.py
anchor:
  lon: -73.20664347499999
  lat: 43.417848975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007e79b768374d52c0b5c2f4bd86b54540a68a98c83b4d52c097056e3887b5454017fec2e13b4d52c0da6dbce078b5454065cf543e3a4d52c057ebc4e578b5454071f03b3c3a4d52c0e1d4079277b54540c567fc0c394d52c0f3e3d47377b54540b946150f394d52c0aae91fe978b5454084acb882374d52c0276728ee78b545407e79b768374d52c0b5c2f4bd86b54540
  bbox:
  - -73.2067799
  - 43.4177079
  - -73.2065069
  - 43.4181891
publishable: false
---

# 93001004 — Wells Village School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- Wells Village School c.1899: symmetrical wood-frame clapboard 2 stories, 7x2 bays, raised rusticated marble basement, slate hip roof, central projecting pavilion with Syrian-arch recessed entry, Palladian gable window, open bell tower atop pavilion, window banks; 1987 rear addition.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen e69093fe score 63.9, dist 1.1m, area 1059m2, named 'Wells Village School'; evidence ['dist 1.1m', "name-sim 1.00 'Wells Village School'"]. Rejected neighbours: 256e9f43 (18, 292m), d229f7e6 (0, 213m). Anchor = footprint ring vertex-mean (-73.20664347499999, 43.417848975), never
the NRHP point ([-73.20649536499997, 43.41806616400004]). Identity: confident.
Footprint problem: named footprint includes long 1987 rear addition; modelled as main block + rear ell mass.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 89°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   7 front bays, 4 side bays, window bands [(2.2, 4.6), (5.8, 7.8)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 8.4 m, roof ridge 12.0 m, overall 15.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-b.json`): **HELD, mean 2.7/5**
(massing_roof 2.5, openings_bays 2.5,
features 2.5, materials_color 3.5,
footprint_fit 2.5). Identity: confident (named, score 63.9, 1.1m).
Footprint problem: named footprint includes long 1987 rear addition; modelled as main block + rear ell mass.
Largest discrepancy: Named footprint including the long 1987 rear addition filled as one 52.9x21.9 m hip-roofed mega-block: central projecting pavilion with Syrian-arch recessed entry and Palladian gable window absent, open bell tower reduced to a small solid tower, and window banks are oversize arch slabs; rear addition not partitioned from the c.1899 7x2-bay school.

Stage-5 changes, addressing that discrepancy first: Central projecting pavilion built on the front of the c.1899 school block with Syrian-arch recessed entry, Palladian gable window and an open bell tower (corner columns, arch openings, pyramid cap) atop the pavilion, replacing the solid rear tower; the long 1987 rear addition partitioned as a lower secondary mass with its own roof and partition strip, front seven-bay window banks confined to the school block with paired narrow arch sash, and a raised rusticated marble basement band in trim.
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
