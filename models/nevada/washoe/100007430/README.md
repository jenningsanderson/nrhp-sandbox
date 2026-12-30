---
nrhp_ref: 100007430
name: St. Thomas Aquinas Cathedral Complex
state: nevada
county: washoe
city: Reno
address: 310 West 2nd St.
gers_id: c9946e97-be29-4189-a7a8-9bd571f93500
overture_version: 2
status: finished
held_reason: null
lon: -119.817392425
lat: 39.525850675
eave_height_m: 11
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007430.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007430.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007430
sculpt: sculpt.py
anchor:
  lon: -119.817392425
  lat: 39.525850675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 01030000000100000019000000539b937252f45dc09548a29751c34340b891b24552f45dc0354069a851c34340fa9ae5b251f45dc0c64e78094ec34340a6de09ac52f45dc0a97d84ab4dc3434059a0826852f45dc07ad10d034cc3434041bad8b452f45dc0b55f88e64bc34340ee48505752f45dc0d4c6229749c343408910b28751f45dc0e65f26e549c343401ea2766451f45dc0d50eda0649c3434085a4051e4ef45dc06f7143424ac34340b4fa8ff14df45dc0ec7882b34ac34340de7cd92c4df45dc0155454fd4ac34340f0fed3684df45dc0745655794cc34340265a4d324df45dc0684c778d4cc34340026ac5924df45dc0e9dca3ed4ec34340cc0e4cc94df45dc0f5e681d94ec34340c6d8ae754ef45dc070c8ab1853c34340ba89b5534ef45dc02902412553c343402b42fba24ef45dc0fe06921c55c343402a0eb10b50f45dc0cfcaac9454c343403013a00150f45dc0766b3e5354c34340fa3ec16a51f45dc0462f59cb53c34340bf993d7551f45dc09f8ec70c54c343408eb344c252f45dc06a4df38e53c34340539b937252f45dc09548a29751c34340
  bbox:
  - -119.8175512
  - 39.5256661
  - -119.8172104
  - 39.5260349
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: one-of-several
---

# 100007430 — St. Thomas Aquinas Cathedral Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement = candidate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

Substitute SHPO summary (NPS PDF not digitized): Renaissance/Classical/Neo-Baroque brick cathedral, cruciform N-S nave E-W transept, front-gabled roof, small domed cupola crossing, pedimented north facade between identical square domed-cupola bell towers, three processional doors, rusticated stone+brick rounded stained glass molded cornices columns. School+rectory Spanish Colonial contributing, flagged not modelled. Text-only substitute.

## Match decision

Top c9946e97 score136 point-in+overlap+name Saint Thomas Aquinas Cathedral area851m2; cathedral only modelled.
Chosen GERS `c9946e97-be29-4189-a7a8-9bd571f93500` v2, score 136.1, dist 0.0 m,
area 851.2 m². Anchor = footprint ring vertex-mean (-119.817392425, 39.525850675),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -14..14 m, v -17..17 m
   at 14°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
   Candidate = stage 3.

## Palette / heights

Wall [0.55, 0.3, 0.22, 1] (brick), roof [0.42, 0.34, 0.28, 1], accent [0.88, 0.84, 0.76, 1].
Eave 11 m, total 16.5 m (nomination/photo proportion;
Overture height None).

## Gaps / judge

Held pending independent judge; same-agent render self-check only, no
independent scores claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 100007430 St. Thomas Aquinas Cathedral Complex

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: School/rectory contributing buildings not modelled; facade columns/cornices and rounded stained glass simplified.
footprintProblem: one-of-several

## Assessment
Brick cruciform cathedral, pedimented facade between identical domed-cupola towers, crossing cupola and three doors match substitute summary.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Add cornice/column detail; model or explicitly flag school/rectory as separate complex masses.
