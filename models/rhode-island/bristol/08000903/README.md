---
nrhp_ref: 08000903
name: Jackson, Benjamin Aborn, House
state: rhode-island
county: Bristol
city: Barrington
address: 115 Nayatt Rd.
gers_id: 069ee931-a28f-43d3-b63d-14d64fb18521
overture_version: 4
status: held
lon: -71.3323748
lat: 41.72701269
eave_height_m: 7.4
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000903
sculpt: sculpt.py
anchor:
  lon: -71.3323748
  lat: 41.72701269
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ee76bd3445d551c027b8fd9710dd4440e1911dc047d551c04ba8853710dd4440e1630b9c47d551c0113ae8120edd44402370da4246d551c088e013460edd44409bbae12d46d551c059bed3090ddd44405456d3f544d551c053e7f6370ddd4440c5b2f4fc44d551c029f27fa20ddd4440a812affc43d551c0529f3fc80ddd444078bc242944d551c0c24eb16a10dd4440a799492f45d551c098a1f14410dd4440ee76bd3445d551c027b8fd9710dd4440
  bbox:
  - -71.3325043
  - 41.7269604
  - -71.3322746
  - 41.7270689
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; assumptive match score 35.9, small margin over possible split
  ML fragment; identity provisional
footprint_problem: too-small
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
    iteration continues; assumptive match score 35.9, small margin over possible split
    ML fragment; identity provisional
  sculptor_agent: 4a062716-7ab7-4081-aa81-664f57088824
  judge_agent: d784f185-f0d3-4dd3-87b9-d063ee2ef901
  fix_agent: eda886cf-b18e-4a41-bdfb-ddcec18430bc
  rejudge_agent: 26104c0d-719d-450c-9c31-a70bd8a42d4f
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000903 — Jackson, Benjamin Aborn, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 2.5-story flank-gable neo-Georgian brick house 1910-13 (Norman M. Isham), 9-bay asymmetrical north facade, L-plan with lower servants wing at right angle on east end.
- Steep 12/12 slate roof, four north dormers with broken ogee pediments, six similar south dormers; offset lower gabled entrance bay, porte-cochere with balustrade/urns/flame finials; Palladian windows 2nd/3rd floor; 6/6 sash, marble sills/lintels; two chimneys on west end wall.
- South facade: two elliptical 2-story projecting bays flanking center entry, 5-bay porch clustered Ionic columns + balustrade + Palladian window, one-story loggia SE corner. Photos pp.1,3,5 viewed (north, porte-cochere detail, south).

## Match decision

Chosen 069ee931 score 35.9 dist 4.1m area 165m2 L/notched outline converging with L-plan; margin over 97bdc040 (32.1, 7.9m, 120m2 rectangular west neighbour/split ML fragment) is small, identity flagged assumptive. Rejected 714c3eef etc. as distant neighbours.
Chosen GERS 069ee931-a28f-43d3-b63d-14d64fb18521 (Overture version 4, score 35.9,
dist 4.1m, area 165.0m2). Anchor = footprint ring vertex-mean
(-71.3323748, 41.72701269), never the NRHP point (-71.33248281799996, 41.72695543000003).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.4m/ridge 11.2m from 2.5 stories + steep 12/12 slate roof in photos; Overture height 6.04m is ML roof under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/clock numerals are plain bands/discs, not modelled text.

## Stage-5 fix round (2026-12-30, per JUDGE.md)

Added the north entrance cross-gable projecting through the roof with
Palladian window (arched centre + sidelights) over the porte-cochere
(ph-01/ph-03); restored 9 north bays (5 sash west + entrance/Palladian bay
+ 3 sash east, asymmetrical); 6 south dormers (4 north retained, clear of
the cross-gable); windows on both elliptical south bays; 6 chimneys total;
SE one-storey loggia with arched openings and balustrade (ph-05); flame
finial cones on porte-cochere piers; trim whitened to marble white
(0.96,0.95,0.92) via post-write material edit in `sculpt.py`. NOT done:
judge fix 1 (re-examine west neighbour as split-footprint other half /
rematch-merge and rescale) — outside this fix round's scope (only these
building dirs, no index/rematch), so footprint extent remains unverified
and bays are fitted to the existing 14.5 m block. Dormer broken-ogee
pediments remain plain gables (no ogee primitive). Rendered and compared
with ph-01/ph-03/ph-05; no window-irregularity regression.

## Judge reviews

# Judge — 08000903 Jackson, Benjamin Aborn, House (independent, did not sculpt)

Final scores: 3.0/2.5/3.0/3.5/2.5 = 2.9
Verdict: HELD
Largest discrepancy: North entrance cross-gable/Palladian bay is missing and the 9-bay facade is compressed to 7 positions on a likely split footprint.
footprintProblem: split

Pass bar: mean>=3.5, no category<3, footprint fit>=3. Render: render.png (pipeline/render_gltf_png.py on candidate.gltf); wall texture is not shown by that renderer, so materials judged from sculpt.py palette/texture + glTF materials. Evidence: nomination text Section 7 + photos ph-01 (north), ph-03 (porte-cochere/Palladian detail), ph-05 (south).

## Per-category justification
- Massing/roof 3.0: L-plan, lower east servants wing, steep flank-gable slate roof and 2.5-storey height read correctly. But the offset lower gabled entrance bay that breaks the north roofline in ph-01/ph-03 is absent (flat porte-cochere slab against a plain wall), and the 14.5 m main block is squat/short for the photographed mansion.
- Openings/bays 2.5: North side has 6 sash positions + centre door/Palladian arch = 7, not the documented 9-bay asymmetrical facade; south side has only 3 window positions + door, with no windows on the two elliptical bays. Dormers: 4 north (correct) but 5 south vs documented 6. Window regularity itself is clean (no irregular/overlapping regression), spacing is simply too compressed.
- Features 3.0: Porte-cochere with columns/rail/finial blocks, dormers, elliptical south bays, south porch with rail, and 4 chimneys are present; documented total is 6 chimneys (2 on west end wall), dormer broken-ogee pediments are plain gables, SE loggia and marble-column detail are missing, urn/flame finials are plain blocks.
- Materials/color 3.5: Red-brown brick texture, dark slate roof, dark shutters are right; trim is cream (0.88,0.83,0.72) where photos show near-white marble/painted trim, so porte-cochere/dormers will read too tan.
- Footprint fit 2.5: Model plan (~162 m2) fills the 165 m2 footprint, but porches project beyond it north and south, and the footprint is too small/short to contain the documented 9-bay house plus wing at photographic proportions.

## Identity assessment
Assumptive and concerning: chosen GERS score 35.9 at 4.1 m with only a small margin over a 120 m2 rectangular west neighbour explicitly noted as a possible split ML fragment. A 165 m2 L/notched outline for this mansion, with the model forced to compress bays, is consistent with a split footprint (house divided between two Overture polygons) rather than the whole building. Do not treat identity/extent as verified.

## Regression/detail check
No window-irregularity regression; bay rhythm is regular but under-counted. Silhouette: chimneys and dormers present, no spire/statue confusion; missing entrance cross-gable is the main silhouette error. Complexity (finial blocks, shutters) is evidence-based, not invented.

## Fix instructions
1. Re-examine the west neighbour footprint as the other half of a split: if combined outline matches the L-plan/9-bay length, rematch/merge and rescale the main block longer before any detail work.
2. Add the north entrance cross-gable projecting through the roof with Palladian window (2nd/3rd floor) over the porte-cochere, per ph-03.
3. Restore 9 north bays (asymmetrical), 6 south dormers, windows on both elliptical bays, 6 chimneys total, and the SE one-storey loggia.
4. Whiten trim toward marble white; keep brick/slate.

## Re-judge stage-5 (independent, did not sculpt or fix)
Re-judge scores: 3.5/3.0/3.5/4.0/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Model still fitted to the likely split 165 m2 footprint; 9 north bays are achieved only by squeezing three narrow east bays (1.0 m spacing, 0.72 m windows) against the wing versus 1.5 m west spacing, and porches/loggia project beyond the footprint.
footprintProblem: split

Justification: Massing 3.5 — north entrance cross-gable now projects through the steep slate roof over the porte-cochere with Palladian arch+sidelights (ph-01/ph-03), L-plan/lower east wing retained, but main block remains short/squat for the photographed mansion. Openings 3.0 — 9 north positions, 4 north + 6 south dormers, windows on both elliptical south bays now present; east-bay compression is irregular and south facade still sparse (3 sash + door + bay windows). Features 3.5 — 6 chimneys, SE loggia with arched openings/balustrade, flame-finial cones added; dormer broken-ogee pediments still plain gables, south porch only 3 plain columns not clustered Ionic 5-bay. Materials 4.0 — brick/slate/dark shutters, trim whitened to marble white (0.96,0.95,0.92) in sculpt.py. Footprint 2.5 — rematch/merge with west neighbour not done (README stage-5 admits this), extent unverified.
Prior largest discrepancy: partially fixed — cross-gable/Palladian bay added and bay count restored, but the split-footprint cause was not fixed, so compression moved to the east bays.
Regression: east north windows narrower/tighter than west (new irregularity, though facade is documented asymmetrical); no overlapping windows, dormer/chimney counts improved, no other regression vs stage-3 description. Render: render-rejudge.png from candidate.gltf (= rounds/stage-5.gltf).
