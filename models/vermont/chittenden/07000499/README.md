---
nrhp_ref: 07000499
name: LeFarriere House
state: vermont
county: Chittenden
city: Burlington
address: 171-173 Intervale AVe.
gers_id: 17ca14b4-58e9-418e-8294-172073b5b10f
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: ell-plan
  gable wings, polygonal tower with cap/finial, polygonal entrance porch and 2-story porch/balcony vs
  photo 1. Remaining: tower faces blank, entrance porch tiny, rear wing blank, windows irregular with
  triangular artifacts, assumptive Intervale identity. No regression.'
lon: -73.21054341666667
lat: 44.48902386666666
eave_height_m: 6.8
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000499.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000499.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000499
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: ell-plan
    gable wings, polygonal tower with cap/finial, polygonal entrance porch and 2-story porch/balcony vs
    photo 1. Remaining: tower faces blank, entrance porch tiny, rear wing blank, windows irregular with
    triangular artifacts, assumptive Intervale identity. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 2
footprint_problem: assumptive in Intervale cluster by house-number order 171-173 between Normand/Mintzer;
  rear wing merged in outline
sculpt: sculpt.py
anchor:
  lon: -73.21054341666667
  lat: 44.48902386666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000051bb5f05784d52c0aea06989953e464088307e1a774d52c07196ed9e973e464080a955aa7a4d52c022bf23cf9a3e4640cd2cf8237b4d52c046c950ba993e46409805c9f1794d52c0291202a8983e46404aad9c627a4d52c0411251a7973e464051bb5f05784d52c0aea06989953e4640
  bbox:
  - -73.2106409
  - 44.4889385
  - -73.2103945
  - 44.4890994
publishable: false
---

# 07000499 — LeFarriere House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- c.1888 LeFerriere House, 2.5-story Queen Anne ell-plan apartment house, two east gable wings, 2-story polygonal tower with cap/finial, polygonal entrance porch, slate roof, vinyl over clapboard, c.1990 rear wing.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 17ca14b4 score 22.4, dist 17.6m, area 143m2; evidence ['dist 17.6m']. Rejected neighbours: d8384626 (20, 20m), ce3e345b (19, 21m). Anchor = footprint ring vertex-mean (-73.21054341666667, 44.48902386666666), never
the NRHP point ([-73.21020927399996, 44.48891553200008]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive in Intervale cluster by house-number order 171-173 between Normand/Mintzer; rear wing merged in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 148°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.92, 0.88, 0.78], roof [0.3, 0.32, 0.36];
   eave 6.8 m, roof ridge 10.6 m, overall 11.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.00/5** (massing_roof 2, openings_bays 2, features 1.5, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Ell-plan with two east gable wings merged into one long gable mass; 2-story polygonal tower with cap/finial absent (small pyramid nub), polygonal entrance porch and 2-story porch/balcony in photo 1 become a flat slab, vinyl/clapboard renders beige with sparse green X windows; assumptive Intervale identity.

Stage-5 changes, addressing that discrepancy first: Ell-plan rebuilt with two differentiated east gable wings in front of the main block (no single long mass); 2-story polygonal tower modelled as a cylinder with conical cap, finial and windows; polygonal entrance porch (cylindrical bay, columns, cone roof) and 2-story side porch/balcony added; sash widened/regularised; clapboard palette lightened, green X windows replaced by dark glass. Assumptive identity retained/flagged.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: assumptive-nearest (weak score, flagged); footprint problem: assumptive in Intervale cluster by house-number order 171-173 between Normand/Mintzer; rear wing merged in outline.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 0141734abb07d1ff784216d0208b9d78) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
