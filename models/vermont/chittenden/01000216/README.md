---
nrhp_ref: '01000216'
name: Methodist Episcopal Church of Winooski
state: vermont
county: Chittenden
city: Winooski
address: 24 W Allen St.
gers_id: 91ad26d9-6eee-4bf6-a377-bcfe371c0ae8
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix lands: teal-green
  clapboard, taller corner belfry with paired Gothic openings, large front Gothic window with mullions
  and paired side windows now read. Remaining: recessed arched porticos are flat cream slabs, rose window
  absent, side windows are irregular tall X shapes and tower cap/finial are plain. No regression vs stage
  3.'
lon: -73.1874251
lat: 44.49123635
eave_height_m: 6.4
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000216.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000216.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000216
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix lands: teal-green
    clapboard, taller corner belfry with paired Gothic openings, large front Gothic window with mullions
    and paired side windows now read. Remaining: recessed arched porticos are flat cream slabs, rose window
    absent, side windows are irregular tall X shapes and tower cap/finial are plain. No regression vs
    stage 3.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
footprint_problem: none; named point-in footprint
sculpt: sculpt.py
anchor:
  lon: -73.1874251
  lat: 44.49123635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000196a652fd4b52c0f79febb1e33e464077a62b33004c52c009ddcab7e33e464089e30a39004c52c0473b6ef8dd3e464013d38558fd4b52c035fe8ef2dd3e46400196a652fd4b52c0f79febb1e33e4640
  bbox:
  - -73.1875136
  - 44.4911483
  - -73.1873366
  - 44.4913244
publishable: false
---

# 01000216 — Methodist Episcopal Church of Winooski

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- 1918 vernacular neo-Gothic Methodist church, 3x4-bay 2-story wood frame, limestone foundation, teal-green clapboard/shingles, high-pitched slate gable-front roof, NE corner belfry pyramidal roof, 7-section Gothic stained-glass front window, paired Gothic side windows, recessed arched porticos.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 91ad26d9 score 115.0, dist 0.0m, area 272m2, named 'Methodist Episcopal Church of Winooski'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Methodist Episcopal Church of Winooski'"]. Rejected neighbours: b9399b64 (27, 13m), 471744df (26, 14m). Anchor = footprint ring vertex-mean (-73.1874251, 44.49123635), never
the NRHP point ([-73.18739988199997, 44.491229762000046]). Identity: confident.
Footprint problem: none; named point-in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 90°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.13, 0.45, 0.43], roof [0.3, 0.32, 0.36];
   eave 6.4 m, roof ridge 10.6 m, overall 14.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 3, openings_bays 2, features 2, materials_color 2, footprint_fit 3.5).
Largest discrepancy: Gable-front mass and corner tower read, but tower is squat/plain with no paired Gothic belfry openings, the 7-section Gothic stained-glass front window and recessed arched porticos are absent, side paired Gothic windows collapse to sparse X slits, and teal-green clapboard/shingles render beige.

Stage-5 changes, addressing that discrepancy first: Teal-green clapboard palette saturated (was beige read) with stained-glass accent; corner tower raised with paired Gothic belfry openings on all four faces and teal pyramid cap + finial; 7-section Gothic stained-glass front window modelled as a tall central Gothic light with six trim mullions; recessed arched porticos added flanking the front (arched openings, columns, slab roofs); side elevations rebuilt as four paired Gothic windows per side, wider/taller; limestone foundation and cornice in light trim.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: confident (named point-in footprint); footprint problem: none; named point-in footprint.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 fa1fac263c1b4e96012cf5e2b803841d) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
