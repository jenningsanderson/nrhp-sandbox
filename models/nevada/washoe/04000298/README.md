---
nrhp_ref: 04000298
name: Wadsworth Union Church
state: nevada
county: washoe
city: Wadsworth
address: Jct. of Lincoln Hwy and Railroad Ave.
gers_id: c9bb253f-2e6b-4c9d-978a-8ee1b969ca2d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.28462950000001
lat: 39.635067125
eave_height_m: 4.4
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000298.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000298.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000298
sculpt: sculpt.py
anchor:
  lon: -119.28462950000001
  lat: 39.635067125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 010300000001000000090000000d8d278238d25dc0404f030649d143400d8d278238d25dc08f54dff945d143402194f77134d25dc08f54dff945d143400952297634d25dc043705cc64dd143409642209738d25dc073f4f8bd4dd14340ad84ee9238d25dc063f19bc24ad143404f965aef37d25dc063f19bc24ad143404f965aef37d25dc0404f030649d143400d8d278238d25dc0404f030649d14340
  bbox:
  - -119.284704
  - 39.634948
  - -119.284451
  - 39.635186
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-big
---

# 04000298 — Wadsworth Union Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1888 Gothic Revival church 1,120sqft, front-gabled clapboard, composition roof, three Gothic windows north+south, tiny front vestibule west with belfry+steeple, double doors Gothic tracery window above, amber glass. Photo1 white church tall steeple front.

## Match decision

Top c9bb253f score30.5 dist9.5m area547m2 ML merged/oversize vs 104m2 church; church modelled inside footprint, footprint-fit flagged.
Chosen GERS `c9bb253f-2e6b-4c9d-978a-8ee1b969ca2d` v4, score 30.5, dist 9.5 m,
area 546.6 m². Anchor = footprint ring vertex-mean (-119.28462950000001, 39.635067125),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -6.5..6.5 m, v -4.2..4.2 m
   at 90°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.00 (scores 3/3.5/2.5/4/2).
5. Fix round: Shrank the church inside the oversize merged footprint (13x8.4 m to 11.6x7.2 m, narrower vestibule) and rebuilt the steeple as a tall slender spire: narrower belfry to 9.0 m with Gothic louvre openings on all four faces and cornices, steep pyramid spire to 14.2 m with cross finial; added Gothic tracery disc at the front window.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.93, 0.91, 0.86, 1] (clapboard), roof [0.3, 0.28, 0.26, 1], accent [0.55, 0.48, 0.4, 1].
Eave 4.4 m, total 7.6 m (nomination/photo proportion;
Overture height None).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.00); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 04000298 Wadsworth Union Church

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3.5/2.5/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Steeple is a short pyramid on a stub tower, not the tall spire with louvred belfry in the photo.
footprintProblem: too-big

## Assessment
White front-gabled Gothic church with three pointed windows per side and vestibule present; 547 m2 merged footprint is far larger than 104 m2 church.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Raise slender spire, add belfry louvres/Gothic tracery, keep church small inside oversize footprint.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Shrank the church inside the oversize merged footprint (13x8.4 m to 11.6x7.2 m, narrower vestibule) and rebuilt the steeple as a tall slender spire: narrower belfry to 9.0 m with Gothic louvre openings on all four faces and cornices, steep pyramid spire to 14.2 m with cross finial; added Gothic tracery disc at the front window.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3.5/3.5/4/2 = 3.30
Verdict: HELD
Largest discrepancy: Tall spire still merges into the nave roof in silhouette rather than standing as a separate belfry/steeple, and the 547 m2 merged footprint is over five times the 104 m2 church.
footprintProblem: too-big

Assessment: Shrunk nave/vestibule, narrower belfry with Gothic louvres on four faces, steep spire with cross finial, Gothic windows/tracery and white clapboard match Section 7/Photo 1.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
