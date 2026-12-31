---
nrhp_ref: '10000890'
name: Peck, Cicero Goddard, House
state: vermont
county: Chittenden
city: Hinesburg
address: 18 Mechanicsville Rd
gers_id: 8f048ae4-058c-46ea-98a0-3253e30bf02c
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: polygonal NW tower with ball finial, Palladian pediment window, bay window,
  ell and porch across ell. Remaining: tower faces blank with no decorative slate, main roof oversize/steep,
  windows sparse, ell/shed merged. No regression.'
lon: -73.110042025
lat: 44.3318972125
eave_height_m: 6.8
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000890.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000890.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000890
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: polygonal NW tower with ball finial, Palladian pediment window, bay window,
    ell and porch across ell. Remaining: tower faces blank with no decorative slate, main roof oversize/steep,
    windows sparse, ell/shed merged. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 2.5
footprint_problem: matched score>=34, 1.7m; ell/shed merged in outline
sculpt: sculpt.py
anchor:
  lon: -73.110042025
  lat: 44.3318972125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ca935ade0b4752c0793f6ebf7c2a46409538e1140c4752c06d91b41b7d2a46408e2dbaab0d4752c0a9f7544e7b2a46405fdd674b0c4752c03976f5cf782a46400dd1d7e2094752c05c5a0d897b2a4640e43dbd08094752c01b9fc9fe792a46402b1ecd47084752c0af720dd87a2a4640a11ae54f0a4752c0d79d93837e2a4640ca935ade0b4752c0793f6ebf7c2a4640
  bbox:
  - -73.1102094
  - 44.3318119
  - -73.1098804
  - 44.3319859
publishable: false
---

# 10000890 — Peck, Cicero Goddard, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- Cicero Goddard Peck House, 2.5-story pedimented gable-front Queen Anne wood frame, 3x2-bay ell east + shed rear, polygonal NW tower decorative slate roof/ball finial, Palladian pediment window, bay window, clapboard, standing-seam roof ex-slate, porch across ell. Photos PDF not digitized.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 8f048ae4 score 38.3, dist 1.7m, area 227m2; evidence ['dist 1.7m']. Rejected neighbours: 6fcfe675 (16, 24m), b193e79c (9, 31m). Anchor = footprint ring vertex-mean (-73.110042025, 44.3318972125), never
the NRHP point ([-73.11015638099997, 44.33193700500004]). Identity: matched (score>=34).
Footprint problem: matched score>=34, 1.7m; ell/shed merged in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 38°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.95, 0.94, 0.9], roof [0.55, 0.57, 0.58];
   eave 6.8 m, roof ridge 10.8 m, overall 13.6 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.30/5** (massing_roof 2.5, openings_bays 2, features 2, materials_color 2.5, footprint_fit 2.5).
Largest discrepancy: Photos not digitized, judged on Sec.7: main block, ell and shed merged into a wide mass; polygonal NW tower is a squat offset pyramid with no decorative slate/ball finial, Palladian pediment window and bay window absent, porch across ell is a flat slab, clapboard renders beige with sparse green windows.

Stage-5 changes, addressing that discrepancy first: Merged mass subdivided into pedimented gable-front main block, east ell and rear shed; polygonal NW tower rebuilt taller as a cylinder with decorative slate cone and ball finial; Palladian pediment window (arched centre light, flanking sash, disc) and bay window added; porch across the ell rebuilt with columns/fascia/rail; sash widened/regularised; white clapboard palette, green windows replaced by dark glass.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: matched (score>=34, 1.7m); footprint problem: matched score>=34, 1.7m; ell/shed merged in outline.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 582d64ac5b4baddd161f185f90666bc7) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
