---
nrhp_ref: '78000239'
name: Baxter, H. H., Memorial Library
state: vermont
county: Rutland
city: Rutland
address: 96 Grove St.
gers_id: a4a48ecb-6162-47cd-9c68-f470da445dd7
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Semicircular wing
  with conical red-slate roof, cross-gable transept, arched portico, open arched tower level and grey
  ashlar/red-slate colours fix the long-rectangle stage-3 reading; still held because cruciform plan is
  approximated by overlays inside 26.8x12.6 m bounds including the 1956 rear addition, and arched windows
  remain sparse.
lon: -72.98105585666667
lat: 43.61227804333334
eave_height_m: 5.4
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000239.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000239.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000239
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Semicircular wing
    with conical red-slate roof, cross-gable transept, arched portico, open arched tower level and grey
    ashlar/red-slate colours fix the long-rectangle stage-3 reading; still held because cruciform plan
    is approximated by overlays inside 26.8x12.6 m bounds including the 1956 rear addition, and arched
    windows remain sparse.
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: cruciform + semicircular wing approximated within footprint; rear addition included
  in outline
sculpt: sculpt.py
anchor:
  lon: -72.98105585666667
  lat: 43.61227804333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f00000052d1fd41c93e52c0e066f16261ce45407bd74576ca3e52c08d3a843b61ce45401bcc704dcb3e52c0f247ac2061ce45408c118942cb3e52c00aa41f6860ce45404a928c41cc3e52c05e74684760ce4540d91e6228cc3e52c02fc8f19e5ece4540f1603024cc3e52c0826a285a5ece45404a647a1dcc3e52c00663e9e85dce4540f73aa92fcb3e52c0f4531c075ece45401b9e5e29cb3e52c05f0a0f9a5dce4540150f39c7ca3e52c08384cda55dce45408c7049c4ca3e52c0f49bd3765dce45405d797f72ca3e52c08356bb815dce4540277dc62aca3e52c053d21e8a5dce45401c5cdf2cca3e52c00002d6aa5dce4540c2137afdc93e52c0123fb5b05dce4540bc0e8b07ca3e52c0172aff5a5ece4540b7de2527c93e52c0dc9b84775ece45409364671bc93e52c08fbcbdb55dce45405275d9f9c83e52c0777aefb95dce4540b180ae22c83e52c0a62c9ed55dce4540db166536c83e52c03b8a181b5fce454035ef3845c73e52c0bd3a223a5fce45407cccac4ac73e52c0c9ce36925fce454059b1aec0c63e52c0ff85d4a35fce4540ca24d9d9c63e52c04574194861ce454094e06822c73e52c0e038df3e61ce4540a05d7468c73e52c010bd7b3661ce454076dec666c73e52c04b4bf61961ce45404cb5053ac93e52c0042967de60ce454052d1fd41c93e52c0e066f16261ce4540
  bbox:
  - -72.9812168
  - 43.6122273
  - -72.9808809
  - 43.612347
publishable: false
---

# 78000239 — Baxter, H. H., Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf`; rendered with `pipeline/render_gltf_png.py` and
compared against stage 3 / nomination evidence (regression pass).
**Stage-5 fix applied — awaiting independent re-judge; no self-score.**

## Evidence

- 1889 Baxter Memorial Library: 1-story Richardsonian Romanesque rock-faced grey marble, cruciform plan, red slate gable roof, arched entrance portico, centered tower with open arched upper level + pyramidal cap, semicircular wing opposite, arched windows, eyebrow dormers, marble coping/finial; 1956 rear addition.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen a4a48ecb score 111.3, dist 0.0m, area 247m2, named 'H H Baxter Memorial Library'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.85 'H H Baxter Memorial Library'"]. Rejected neighbours: 17dbddac (31, 9m), de3e3a1e (31, 9m). Anchor = footprint ring vertex-mean (-72.98105585666667, 43.61227804333334), never
the NRHP point ([-72.98090297499994, 43.612301380000076]). Identity: confident.
Footprint problem: cruciform + semicircular wing approximated within footprint; rear addition included in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 5°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 4 side bays, window bands [(1.3, 4.2)].
3. Materials/refinement: ashlar texture, wall [0.82, 0.82, 0.8], roof [0.55, 0.22, 0.18];
   eave 5.4 m, roof ridge 9.5 m, overall 12.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 — judge-fix round (2026-12-30, pending re-judge)

Independent judge, stage 3 (`judge-rutland-a.json`): **HELD, mean 2.2/5**
(massing_roof 2, openings_bays 2,
features 2, materials_color 2.5,
footprint_fit 2.5). Identity: confident (score 111.3, 0.0m, area 247.1m2, chosen 'H H Baxter Memorial Library').
Footprint problem: cruciform + semicircular wing approximated within footprint; rear addition included in outline.
Largest discrepancy: Red slate roof and tower present, but long rectangle loses cruciform plan and semicircular wing, arched entrance portico and open arched tower level absent, windows sparse, beige instead of rock-faced grey marble Richardsonian Romanesque.

Stage-5 changes, addressing that discrepancy first: Cruciform plan made legible (cross-gable transept through the centre tower, partition strips), semicircular wing built at the rear with conical red-slate roof, arched entrance portico with columns and pediment at the front, open arched tower level with openings on all faces under the pyramidal cap, eyebrow dormers, and regular arched windows; rock-faced grey marble wall colour darkened against the red slate.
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
