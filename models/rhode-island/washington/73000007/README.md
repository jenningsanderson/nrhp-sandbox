---
nrhp_ref: '73000007'
name: Former Immaculate Conception Church
state: rhode-island
county: Washington
city: Westerly
address: 119 High St.
gers_id: f033c0ad-11de-4a63-9ee6-f222092b6434
overture_version: 3
status: held
lon: -71.82481295
lat: 41.38233011
eave_height_m: 7.8
total_height_m: 14.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000007.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000007.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000007
sculpt: sculpt.py
anchor:
  lon: -71.82481295
  lat: 41.38233011
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000052787533c8f451c0902d701ef3b0444005961238c8f451c05a626534f2b04440f6ecb94ccdf451c07805476ef2b04440a90a5751cdf451c0defe017bf1b04440615bf56fcdf451c0077eaf7cf1b04440e4f4f57ccdf451c0e5c7a9e7eeb044405b84189ecdf451c00f4757e9eeb04440382163a4cdf451c06fdffeb7edb04440a96917d3ccf451c009a4c4aeedb0444014aa40d2ccf451c063d520ccedb04440220be24dc8f451c0ec2ef598edb044408e4b0b4dc8f451c02d1e83baedb0444088eaf70ec8f451c0da1f28b7edb044401189e711c8f451c09373620fedb04440bfaa69cdc5f451c0220038f6ecb04440d0b936afc5f451c0f53a9803f3b044409a722abec6f451c018b5560ff3b044402f3201bfc6f451c0e902a8f3f2b0444029893611c7f451c03c0103f7f2b0444094c95f10c7f451c042340411f3b0444052787533c8f451c0902d701ef3b04440
  bbox:
  - -71.8250514
  - 41.3822315
  - -71.8245657
  - 41.3824194
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
review_status: sculptor only - awaiting independent judge; no score claimed
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 657db26d-d1c2-4e99-81c7-1f9e3141e4a5
  judge_agent: c70a1f7a-0aba-4428-a1e6-4773c57f6d10
  fix_agent: c618abfd-001a-4175-808d-a4c2b98c8a32
  rejudge_agent: 385ebb82-2cbb-4d0c-8b05-94e16685e6b8
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000007 — Former Immaculate Conception Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- 1886-89 clapboard Carpenter Gothic church on masonry basement half-storey above grade; basically rectangular, moderately pitched roof, basilican plan six longitudinal bays, paired lancet side windows, stained glass.
- West facade: recessed north bay, broad central gabled section, projected south stair tower/belfry; symmetrically spaced entrances, pyramidal pointed-window grouping on central axis, small pointed gable vent, cross on ridge. Photo p.1 viewed (west/south).
- Chancel triad high in east wall, small sacristy NE; religious fittings removed, concert hall since 1969 (now George Kent Performance Hall name on footprint).

## Match decision

Chosen f033c0ad score 38.4 (>=34) dist 1.6m area 663.6m2, named George Kent Performance Hall (documented concert-hall reuse); rejected 2801e1a3 (28.0, 12.0m) neighbour and f91cc10e named Immaculate Conception Catholic Church 94.3m away (later parish church). East block in footprint is treated as merged addition/hall mass, modelled subordinate and flagged.
Chosen GERS f033c0ad-11de-4a63-9ee6-f222092b6434 (Overture version 3, score 38.4,
dist 1.6m, area 663.6m2). Anchor = footprint ring vertex-mean
(-71.82481295, 41.38233011), never the NRHP point (-71.82501603799994, 41.38223932500006).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Nave eave 7.8m/ridge 11.2m, belfry 13.4m from west photo proportions; Overture height 7.38m is eave-scale only.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text. No
Mapillary imagery used, so no Mapillary attribution applies.

## Stage-5 fix round (2026-12-31)

Flat corniced belfry cap with inset louvered stage replaces pyramid; east merged hall shrunk (12.5 m wide, 4.6 m eave, plain trim walls) so nave+tower dominate; chancel triad high in east wall and small NE sacristy block added; six longitudinal bays of paired lancets (westernmost south bay occluded by tower, as in photo); stone-grey basement band with basement windows both sides. NOTE: judge asked for paired louvered arches - nomination photo p.1 shows a single louvered arch per belfry face, so single arches with slats were modelled instead.
Wall material carries explicit base colour; long walls/roofs segmented and openings offset proud to avoid bowtie clipping. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and compared with nomination photo. Status held, publishable false, no score claimed; awaiting independent re-judge.

## Stage-7 fix round (2026-12-31)

Belfry raised: tower to 11.4 m, inset louvered stage 11.4-14.0 m and flat corniced cap at 14.25 m, clearly above the 11.2 m nave ridge as in photo p.1 (single louvered arch per face kept, slats raised with it); tower lancets extended to 10.4 m; basement side door east of the tower made legible with pale surround. Merged-footprint identity flag unchanged.
Stage-5 colours/panelization/opening offsets, FOOTPRINTS/GERS/anchor unchanged. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (hash match); `render.png` re-rendered facing principal facade and compared with nomination photo. Status held, publishable false, no score claimed; awaiting independent re-judge.

## Judge reviews

# 73000007 — Former Immaculate Conception Church — Independent Judge

Final scores: 3/3.5/2.5/3.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: The east merged hall block is wider than the nave and dominates, while the south belfry is capped with a pyramid instead of the photo's flat, corniced, louvered belfry top.
footprintProblem: too-big

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores are massing/openings/features/materials/footprint, 0.5 steps, 1-5. Independent judge; sculpt.py/README.md not edited. Evidence: README match decision, nomination Section 7 text and main photo(s) in cache-washington-3, render.png.

## Justification

- Massing 3: rectangular nave, moderately pitched gable and projected south tower follow Section 7/photo p.1, but the subordinate east block (19.3 m wide vs 14.5 m nave) reads as a second, larger building, not the documented church with small NE sacristy/chancel triad.
- Openings 3.5: west pyramidal group of five lancets, small gable vent, three entrances with steps and paired side lancets are present; side rhythm is four pairs rather than the six-bay basilican plan/south photo grouping, and basement windows only on one side.
- Features 2.5: cross and tower lancets present, but pyramid cap invents a spire where photo shows flat corniced belfry with paired louvered arches; no louver treatment, recessed north bay or chancel triad legible.
- Materials 3.5: pale clapboard and dark roof match photo; masonry basement half-storey is a near-black band, too dark/blue for the stone basement in photo.
- Footprint 2.5: named George Kent Performance Hall match is credible (score 38.4, 1.6 m), but 663.6 m2 footprint merges east hall/addition mass beyond the historic church, hence too-big.

## Regression / detail pass

Silhouette-detail error: flat belfry turned into pyramid/spire. Regular paired lancets kept regular (good); east block windows are generic and over-regular for an undocumented addition. No other over-complication.

## Concrete fixes

1. Replace pyramid with flat corniced belfry cap and louvered paired arches on west/south faces at photo proportions.
2. Shrink/lower east block or visually subordinate it (lower eave, plainer roof) so nave+tower dominate; add chancel triad/sacristy cue if retained.
3. Make side windows six bays of paired lancets; lighten basement band to stone grey and add basement windows both sides.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: The merged east hall still extends the model well beyond the historic church and the flat belfry cap sits below the nave ridge, whereas the photo belfry rises clearly above it.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5 — rectangular nave, moderately pitched roof, projected south tower and now-subordinated east hall read correctly against Section 7 and photo p.1, a clear improvement on stage-3, but the belfry stage is squat/low and the hall remains a long tail. Openings 3.5 — six longitudinal bays of paired lancets (westernmost occluded by the tower), pyramidal west window group, gable vent, three entrances and basement windows on both sides are present; the basement side door visible in the photo is not legible. Features 3.5 — the pyramid/spire regression is fixed with a flat corniced cap, and the fixer's single louvered arch per belfry face is correct: photo p.1 clearly shows one louvered arch on each visible face, not the paired arches the stage-3 judge asked for; cross, tower lancets, chancel triad and NE sacristy are present or claimed on unseen faces, but louver/cornice proportions are compressed. Materials 3.5 — pale clapboard and dark roof match the photo, though the masonry basement band still renders near-black rather than stone grey. Footprint 2.5 — the named George Kent Performance Hall match is credible, but the 663.6 m2 footprint merges east hall/addition mass beyond the historic church, so too-big and below the pass bar regardless of the improved modelling; no new regression beyond the low belfry.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/4/3.5/2.5 = 3.4
Verdict: HELD
Largest discrepancy: The merged east hall still extends the model well beyond the historic church, even though it is now lowered and subordinated to the nave and tower.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5 — rectangular nave, moderately pitched roof and projected south tower read correctly against Section 7 and photo p.1, and the stage-5 fix works: the flat-corniced belfry now rises clearly above the nave ridge as photographed, with no regression; the east hall remains a long subordinate tail. Openings 3.5 — pyramidal west lancet group, gable vent, three entrances with steps, paired side lancets and basement windows are present, though the side rhythm and basement door are only approximate. Features 4 — flat belfry cap with a single louvered arch per visible face (correct per photo, not paired), cross and tower lancets are all legible. Materials 3.5 — pale clapboard and dark roof match the photo; the basement band is still darker than the stone in the photo. Footprint 2.5 — the named George Kent Performance Hall match is credible, but the 663.6 m2 footprint merges east hall/addition mass beyond the historic church, so too-big and below the pass bar regardless of the improved belfry.
