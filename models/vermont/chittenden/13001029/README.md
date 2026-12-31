---
nrhp_ref: '13001029'
name: Duplex at 73-75 Sherman Street
state: vermont
county: Chittenden
city: Burlington
address: 73-75 Sherman St.
gers_id: 78edaf98-6e9d-4a1e-bafd-558ac1e64353
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: 2-story 3-bay front porch with columns/rail, bay windows, twin ridge chimneys.
  Remaining: porch decks are stacked slabs, scalloped slate bands render as cream roof patches, windows
  irregular X, Doric detail plain. No regression.'
lon: -73.2181459
lat: 44.483738349999996
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001029.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001029.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001029
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: 2-story 3-bay front porch with columns/rail, bay windows, twin ridge chimneys.
    Remaining: porch decks are stacked slabs, scalloped slate bands render as cream roof patches, windows
    irregular X, Doric detail plain. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 3.5
footprint_problem: none; point-in footprint
sculpt: sculpt.py
anchor:
  lon: -73.2181459
  lat: 44.483738349999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ee015f76f44d52c06b1aca3fe93d46401e9d0480f44d52c063efc517ed3d4640e61e12bef74d52c0c2f7fe06ed3d4640b7836cb4f74d52c0ca22032fe93d4640ee015f76f44d52c06b1aca3fe93d4640
  bbox:
  - -73.218246
  - 44.4836787
  - -73.2180458
  - 44.483798
publishable: false
---

# 13001029 — Duplex at 73-75 Sherman Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- Duplex 73-75 Sherman St, 2.5-story 4x5-bay gable-front Colonial Revival wood frame, clapboard, slate roof scalloped bands, twin ridge chimneys, 2-story 3-bay front porch Doric columns, bay windows. Photos PDF not digitized.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 78edaf98 score 90.0, dist 0.0m, area 205m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: d4939bb9 (33, 7m), 347217ff (30, 10m). Anchor = footprint ring vertex-mean (-73.2181459, 44.483738349999996), never
the NRHP point ([-73.21807643199998, 44.48378095100003]). Identity: confident.
Footprint problem: none; point-in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 1°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.95, 0.94, 0.9], roof [0.3, 0.32, 0.36];
   eave 7.0 m, roof ridge 10.8 m, overall 11.0 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.70/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 2.5, footprint_fit 3.5).
Largest discrepancy: Photos not digitized, judged on Sec.7: gable-front Colonial Revival duplex mass reads, but 2-story 3-bay Doric-column front porch becomes stacked flat slabs, bay windows absent, twin ridge chimneys are one oversize black stack plus a nub, scalloped slate bands absent, clapboard renders beige.

Stage-5 changes, addressing that discrepancy first: 2-story 3-bay Doric-column front porch rebuilt at both levels with stouter columns, entablature slabs, rails and brackets (not stacked flat slabs on sticks); bay windows added on both sides with glazed faces and hip caps; twin ridge chimneys rebuilt equal, narrower and seated; scalloped slate bands read as trim strips on the front gable; sash widened/regularised; white clapboard palette.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: confident (point-in footprint); footprint problem: none; point-in footprint.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 77923b4e1762b129b4419ee1ee09b4af) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
