---
nrhp_ref: '79001761'
name: Washington County Courthouse
state: north-carolina
county: washington
city: Plymouth
address: Main and Adams Sts.
gers_id: 991d56c1-f519-436b-9787-83258f32bbcc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -76.74870597
lat: 35.86689254
eave_height_m: 12.0
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001761.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001761.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001761
  substitute_text: https://files.nc.gov/ncdcr/nr/WH0006.pdf
sculpt: sculpt.py
anchor:
  lon: -76.74870597
  lat: 35.86689254
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000140000007c0c569cea2f53c0d29b40c7fdee41400f023cb3ee2f53c0d3799e89faee41403fa07df6ed2f53c0b1f1aa18f8ee4140df94a8cdee2f53c0ab06616ef7ee41405d5d047ced2f53c018b5560ff3ee4140daaf9696ec2f53c0421a5fc5f3ee414087f9f202ec2f53c04fce50dcf1ee4140b73b10feea2f53c0e9a683abf2ee4140c300d3b3ea2f53c067e20cb4f1ee414088ebbd9de92f53c04eb4ab90f2ee41400bcad9e0e92f53c06005f86ef3ee41409b1430cbe82f53c047d7964bf4ee41404744e7ebe82f53c04761cdb7f4ee41401e108d93e72f53c03b996ec8f5ee41406c932f0de82f53c04cd0155bf7ee4140adf5ea88e82f53c02d8320f6f8ee4140f42be79ce92f53c06f302f1bf8ee414094201274ea2f53c0098d60e3faee41400bcad9e0e92f53c0d992fa57fbee41407c0c569cea2f53c0d29b40c7fdee4140
  bbox:
  - -76.7489504
  - 35.8667512
  - -76.7485093
  - 35.8671197
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 766e66f3-59ae-4e73-8970-e506c9c48755 S3
  judge_agent: d681e7be-0eb7-4cf6-890e-73dad5124ae6 J3 independent (did not sculpt)
  fix_agent: 1da322f5-dc01-4fd6-93e5-ade96a44e5e4 F1
  rejudge_agent: 2c4c376b-6c3b-4b53-a257-d0d2d8bc8663 RJ1 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001761 — Washington County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement), `stage-5.gltf` (= candidate, judge fix). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence

NPS PDFs not digitized. Substitute NC HPO thematic nomination extract + NRHP summary: 1918-19 Benton & Benton three-story Classical Revival brick courthouse, heavy stone trim, monumental tetrastyle Ionic portico. No photos viewed.

## Match decision

Named exactly, score 60.5, dist 4.5 m, area 929.8 m2, margin 42.8. Footprint is complex and larger than main block (portico/steps/adjacencies); model is main block + portico inscribed.
Anchor = footprint ring vertex-mean (-76.74870597, 35.86689254), never the NRHP point
(-76.74877907099994, 35.86671576100008).

## Model / stages / palette / heights

Stage1 three-story brick block, low hip roof, stone base; stage2 regular 3-floor window rhythm (bay count inferred); stage3 tetrastyle Ionic portico with podium/entablature/pediment, stone bands, steps. Eave matches Overture height 12.08 m.
Heights eave 12.0 m / total 13.4 m (basis in sculpt.py SPEC note).
Gaps/inference flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

Stage 5 fix (judge J3, 3/3/3/4/2 HELD, largest discrepancy rotation/too-big
footprint): ANG 0->25.9 deg derived from polygon edges (25.9/116.2 deg);
model anchored to the polygon front edge -- portico front on the
v=-14.29 m protrusion with portico centre at its u=-3.0 m centre, main
front wall v=-9.5 m. Small Ionic volutes added at the documented tetrastyle
portico capitals. Footprint remains complex/too big (929.8 m2 incl. rear
adjacencies beyond the 27x19 m main block); bay count remains inferred and
no detail was added without photo evidence. Regression vs stage-3: window
rhythm unchanged/regular. Awaiting re-judge.

## Judge reviews

# Judge review — 79001761 (independent judge J3, tranche-3; not the sculptor)

Scores: 3/3/3/4/2 = 3.0
Verdict: HELD
Largest discrepancy: Complex 929.8 m2 footprint (about 33x36 m in its own 26/116-degree axes) is much larger than the inscribed 27x19 m main block plus portico, and the model frame ANG 0 is ~26 degrees off those footprint/street axes.
footprintProblem: too-big

Order of scores: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass = mean>=3.5, none<3, footprint>=3).

Evidence: NPS PDFs are not-digitized placeholders; judged against README NC HPO thematic-nomination extract/NRHP summary and render. No photos viewed.
Massing/roof 3: three-story Classical Revival block with stone base and eave matching Overture height 12.08 m is plausible, but low hip roof behind the cornice is inferred and the block is inscribed in, not rooted to, the complex polygon. Openings/bays 3: regular three-floor rhythm is clean, but bay counts (seven front including centre, four sides, four rear) are wholly inferred from no photo/text evidence in the README. Features 3: monumental tetrastyle Ionic portico with podium, entablature, pediment and steps is present, yet columns are plain with box capitals (no Ionic reading), and portico width/depth are invented. Materials/color 4: brick with heavy pale stone trim/bands follows evidence; dark roof is invented. Footprint fit 2: identity strong (named, score 60.5, dist 4.5 m) but footprint includes portico/steps/adjacencies and is too big/complex for the modelled main block, compounded by the 26-degree rotation mismatch.
Regression/detail check: windows are regular with no overlap; silhouette portico pediment is correct in type, no statue/spire confusion, no chimneys/dormers claimed. Invented bay rhythm is the main unsupported complexity. Fix first: rotate to ~26-degree facade axis, anchor main block/portico to the polygon's front edge, and verify bay count from a photo before adding detail.

## Independent re-judge RJ1 (stage-5; did not sculpt/judge/fix)

Final scores: 3.5/3/3.5/4/2.5 = 3.3
Final verdict: HELD
Verdict: HELD
Largest discrepancy: The 16 m-wide portico and 27 m main block still extend beyond the polygon (portico protrusion is only u-6.3..0.3 m; main west end and north-east corner fall outside the outline) while the complex footprint's rear adjacencies remain unmodelled, and the bay count is wholly inferred with no photo evidence.
footprintProblem: too-big

Critique (massing/openings/features/materials/footprint): Massing 3.5 — three-story block at Overture height with low hip roof and stone base, frame rotated to the 25.9-degree street/polygon axis; roof form and block dimensions inferred. Openings 3 — regular three-floor rhythm, but seven-bay front/four-bay sides/rear counts are unsupported by any photo or text in evidence. Features 3.5 — monumental tetrastyle portico with podium, entablature, pediment, steps and added Ionic volutes; capitals still boxy and portico width/depth invented. Materials 4 — brick with heavy pale stone trim/bands follows evidence; dark roof invented. Footprint 2.5 — rotation fixed and portico front anchored to the protrusion's front edge, but the model is wider than that protrusion and overhangs the polygon west/east-front edges, and the 929.8 m2 footprint remains too big/complex for the modelled block; hence too-big with fit below 3.
Regression vs stage-3: no regression in openings (regular, unchanged rhythm, volutes are a documented-order detail), but the stage-5 shift west (DU=-3.0) trades the old rotation error for west-side polygon overhang — a placement defect, not added complexity. No chimneys/dormers/statue invented; pediment silhouette correct in type. Stage-3 and stage-5 renders viewed.
