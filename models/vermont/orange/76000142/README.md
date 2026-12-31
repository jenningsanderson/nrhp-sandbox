---
nrhp_ref: '76000142'
name: Well River Graded School
state: vermont
county: Orange
city: Wells River
address: Main St.
gers_id: 66a644c2-7841-4af9-b044-01eabe6e0d92
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Signature mansard
  now reads: steep slate slope with two red bands/diamonds/scallops, dentilated cornice/frieze, staggered
  quoins, pedimented dormers with pilasters, mansard entrance porches and open cupola, matching the west-facade
  photo. Remaining: merged ML outline is about twice documented area with offset inferred, windows/dormer
  glass and basement band render solid red accent instead of glass/granite ashlar, side dormers are blank
  outlines, and date plaque is illegible.'
lon: -72.0450381375
lat: 44.1518187875
eave_height_m: 6.8
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000142
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Signature mansard
    now reads: steep slate slope with two red bands/diamonds/scallops, dentilated cornice/frieze, staggered
    quoins, pedimented dormers with pilasters, mansard entrance porches and open cupola, matching the
    west-facade photo. Remaining: merged ML outline is about twice documented area with offset inferred,
    windows/dormer glass and basement band render solid red accent instead of glass/granite ashlar, side
    dormers are blank outlines, and date plaque is illegible.'
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: merged/oversize ML outline 454m2 vs documented ~230m2; documented school modelled inside
  outline, offset inferred
sculpt: sculpt.py
anchor:
  lon: -72.0450381375
  lat: 44.1518187875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001184d0e6dd0252c075b977c36c1346400a31f20de00252c0aea5db6d72134640de2637e5e50252c04850fc187313464061d74004e60252c0976945e570134640dac0c2eee00252c0aff3ca50701346402861a6eddf0252c0c2c650a96d134640b069ef9de20252c0409248916b13464033068ce4e10252c0b88663a7691346401184d0e6dd0252c075b977c36c134640
  bbox:
  - -72.0452891
  - 44.1516618
  - -72.0447938
  - 44.15195
publishable: false
---

# 76000142 — Well River Graded School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination evidence and
the stage-3 render (regression pass). **Stage-3 verdict HELD (mean
3.00/5); stage-5 fix pending independent re-judge; no new score
claimed. Status held.**

## Evidence

Wells River Graded School, rectangular one-story+full basement+attic behind mansard, ~62x40ft, west front to US5, one-story mansard pavilion ~10ft projecting center front with pyramid cupola (Sec.7). Brick common bond, granite water table/ashlar basement front, quoins, brick frieze/corbels, dentilated mansard cornice on brackets, gray slate mansard with two red decorative bands (imbricated+diamond), pedimented dormers each elevation, front 5 bays, entrances either side of pavilion with mansard porches+canopies, paired pavilion windows, date plaque 1874. Sides 4 bays mirror. Photo 1 west facade viewed.

## Match decision

score 35.8, 4.2m nearest; second candidate 6db24e98 (17.6, 22.4m, 210m2) considered for size but rejected - farther SE and L-shaped, while chosen contains NRHP point vicinity; identity held pending judge. Anchor = footprint ring vertex-mean (-72.0450381375, 44.1518187875), never
the NRHP point (-72.04510003499996, 44.15175582900008).
Footprint problem: merged/oversize ML outline 454m2 vs documented ~230m2; documented school modelled inside outline, offset inferred.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 6.8m,
   total 15.2m. Basement+first story eave 6.8m, slate mansard to 9.8m, shallow hip 10.8m, pavilion cupola to 15.2m from photo; Overture height 3.2m is not usable.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-3 candidate bytes 252580, sha256 f781f58eca249a0c9f48c5ba6cfc6e7b6959802ada2e8407a2938c837f60fa60.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.00/5** (massing_roof
3.0, openings_bays 3.5, features 3.0,
materials_color 3.0, footprint_fit 2.5).
Largest discrepancy: Signature slate mansard renders as a hipped roof: grey slate with two red decorative bands (imbricated + diamond), dentilated cornice on brackets, quoins/frieze/corbels and pedimented dormers with Tuscan pilasters are mostly bands/blocks, and front pavilion/cupola and mansard entrance porches are simplified. Merged ML outline is about twice documented area, offset inferred.
Identity: confident (score 35.8, 4.2m nearest; second candidate considered for size but rejected as farther/L-shaped). Footprint problem: merged/oversize ML outline 454m2 vs documented ~230m2; documented school modelled inside outline, offset inferred.

Stage-5 changes, addressing that discrepancy first: Signature mansard rebuilt: steep slate mansard slope with shallow hip above the break (was a plain hipped roof) on main block and pavilion, two red decorative bands carried around the mansard slope with diamond motifs on the upper band and scallops on the lower, pavilion red band; dentilated cornice with corbels and brick frieze, staggered quoins at all outside corners; pedimented dormers given Tuscan pilasters, stepped pediments and dentils front and sides; entrance porches rebuilt as mansard roofs on square column/pilasters with pedestals, solid wainscot railings and gable canopies over the steps; granite lintels/sills on front windows; cupola opened up with corner columns around an arched core, red band and blind gablets.

Regression/detail pass vs stage 3: massing, footprint placement and all
openings not named above retained and regular; no unevidenced complexity
added (every new feature is in Section 7/photos, or, where the nomination
is not digitized, in the labelled substitute source); render compared with
the stage-3 render and nomination photos. `candidate.gltf` verified
identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py`
run (579473 bytes, sha256 8b6f9719b85157d997f33bb5bdc46c1767dd156ab04d351e1d4ab026770e756d).
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
