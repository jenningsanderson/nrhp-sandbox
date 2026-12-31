---
nrhp_ref: '79000754'
name: Kohala District Courthouse
state: hawaii
county: Hawaii
city: Kapaau
address: Government Rd.
gers_id: 8dc0ad7f-4a63-4780-bf47-7c3aa321971d
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; merged/oversize footprint; additions inferred, footprint deliberately
  not filled
lon: -155.7979835
lat: 20.229813749999998
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000754.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000754.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000754
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; merged/oversize footprint; additions inferred, footprint
    deliberately not filled
  sculptor_agent: 613159de-c8d8-49d3-a647-b5175c1407a0
  judge_agent: 57170f3f-0fe0-4548-8720-051e48615e1a
  fix_agent: c44c4698-e285-4427-b3d4-770a11d0c5ca
  rejudge_agent: 82c8fa85-425a-457b-9e25-6f8f95a4f2cf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.7979835
  lat: 20.229813749999998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f3412a20887963c0f5a4a723db3a3440ec3603b7897963c06ba1bf2bdd3a3440e68d38098a7963c0a8323102cf3a3440ed985f72887963c0323619facc3a3440f3412a20887963c0f5a4a723db3a3440
  bbox:
  - -155.7981001
  - 20.2296902
  - -155.7978669
  - 20.2299373
publishable: false
---

# 79000754 - Kohala District Courthouse

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 2, lon/lat
outline at line start). Rounds: stage-1 massing, stage-2 +openings,
stage-3 +materials/refinement (= candidate). Rendered render.png and
compared with nomination evidence. No generator, no photo textures.
Index/county README are the coordinator's; not touched. PENDING-JUDGE.

## Evidence / identity

Section 7 + 3 photos + renovation elevations viewed: one-story frame, lateral gable corrugated-iron roof, 8-ft lanai wrapping facade+both sides with hipped roof, original 56x32 ft, shiplap siding, double doorway left of center, 12-ft ceiling, lanai chamfered posts 10 ft apart with elliptical arches, 3-ft railing, lattice skirt, steps three sides, 6x6 double-hung sash, gable louvers, rear-corner vertical-siding additions. Footprint 500 m2, 24.4x20.7 m is oversize vs original+lanai (~268 m2): includes rear additions and likely merged fabric - flagged; model fills it with original block + rear additions, identity by 2.1 m point distance + Government Rd siting.

Identity confidence: medium-high (nearest footprint, siting) with merged/oversize footprint caveat.

## Stages

1. Massing: footprint-rooted body/roof form as documented in sculpt.py.
2. Openings/features: documented doors/windows/porch/steeple/lanai.
3. Materials/refinement: trim, bands, posts/rails/steps, palette.

## Palette / heights

Eave 4.6 m, total 7.8 m (see sculpt.py comments;
Overture height/floors in queue file where available).

## Gaps

Undocumented elevations use regular fenestration consistent with the
documented elevations; inferred items are labelled in sculpt.py/README.

## Stage-5 fix round (re-judge pending; verdict unchanged)

Judge's largest discrepancy addressed first by rebuilding the massing:
the original block is now at its documented 56×32 ft (17.1×9.8 m) with
a lateral gable whose ridge runs parallel to the long facade, and an
8-ft (2.44 m) lanai wrapping the facade and both sides under a hipped
lanai roof (three slopes, hip corners, no rear slope). The near-square
stage-3 block with facade on its short gable end and the two enormous
rear blocks filling the merged footprint are gone; the oversize
footprint is deliberately not filled. Rear additions are now small
rear-corner volumes (3.9×3.9 m) with vertical-siding strips and
subordinate single-slope roofs well below the main eave. Elliptical
arch trim (segmented, 0.38 m rise) was added between the ~10-ft-spaced
lanai posts on facade and both sides, and steps now serve three sides
(facade and both side lanais). Double doorway left of centre, 6×6 sash,
gable louvers in both ends, 3-ft railing, and lattice skirt retained.
Saved as rounds/stage-5.gltf; render.png updated; candidate.gltf
verified byte-identical to stage-5 after a clean no-argument rebuild.

## Judge reviews

# Judge review — 79000754 Kohala District Courthouse

Judge: independent judge (did not sculpt). Scored very critically against
nomination Section 7 and VIEW photos in `.cache-nrhp-match/nps-hi/`,
`render.png` plus an opposite-elevation render from `candidate.gltf`,
and `sculpt.py`/`README.md` identity and footprint caveats.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Evidence

Section 7 + 3 photos + renovation elevations re-read: one-story frame, lateral gable corrugated-iron roof, 8-ft lanai wrapping facade and both sides with hipped roof, original 56x32 ft, shiplap siding, double doorway left of center, 12-ft ceiling, lanai chamfered posts 10 ft apart with elliptical arches, 3-ft railing, lattice skirt, steps on three sides, 6x6 double-hung sash, gable louvers, rear-corner vertical-siding additions. Footprint (500 m2) is oversize/merged vs original-plus-lanai (~268 m2) per README.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---|
| Massing / roof | 2.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / colour | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.60** |

**Verdict: HELD** (mean 2.60; pass bar mean >= 3.5, none < 3, footprint >= 3)

## Largest discrepancy

The original block is modelled near-square (11.6x11.8 m) with the facade on its short gable end and two enormous rear-addition blocks filling the merged footprint, so the model reads as three big gabled houses instead of a 56x32 ft lateral-gable courthouse with a wrapping lanai and small rear-corner additions.

## Regression / detail pass

Lanai posts, railing, lattice skirt, front steps, door left of center, and gable louver are present. Regression/detail: elliptical arches between posts are missing (posts-and-rail only); steps are on one side only, not three; addition roofs are as prominent as the main roof, contradicting elevations where additions are subordinate; filling the oversize footprint is complexity without evidence and harms footprint fit rather than helping it.

## Specific fix instructions

1. Rebuild the original block at 56x32 ft (17.1x9.8 m) with lateral gable ridge parallel to the facade and an 8-ft (2.44 m) lanai wrapping facade and both sides under a hipped lanai roof; do not fill the merged footprint.
2. Shrink rear additions to small rear-corner volumes with vertical siding and subordinate roofs, per the renovation elevations.
3. Add elliptical arch trim between lanai posts and steps on three sides.

## Re-Judge (stage-5 fix, independent re-judge)

Re-judge: independent judge (did not sculpt or fix these models).
Re-read nomination evidence in `.cache-nrhp-match/nps-hi/` (Section 7 +
photos), viewed `render.png` plus an opposite-elevation render from
`candidate.gltf` (verified byte-identical to `rounds/stage-5.gltf`),
and checked regression against `rounds/stage-3.gltf`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

### Evidence

Section 7 re-read (one-story frame, lateral gable corrugated-iron roof, 8-ft lanai wrapping facade and both sides with hipped roof, original 56x32 ft, shiplap siding, double doorway left of center, chamfered lanai posts 10 ft apart with elliptical arches, 3-ft railing, lattice skirt, steps on three sides, 6x6 double-hung sash, gable louvers, rear-corner vertical-siding additions) and 3 photos plus renovation elevations viewed.

### Scores (0-5, 0.5 steps)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / colour | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.40** |

**Verdict: HELD** (mean 3.40; pass bar mean >= 3.5, none < 3, footprint >= 3)

### Regression / detail pass

Vs stage-3: near-square block and two enormous rear blocks gone; original block now 17.1x9.8 m lateral-gable with wrapping hipped lanai, small rear-corner additions, elliptical arch trim, and steps on three sides — major documented improvement, no massing regression. Remaining defects are refinement: lanai roof top edge (4.7 m) sits above the main eave (4.6 m) and its slope obscures the facade sash, posts/lattice skirt read near-black against white posts and open lattice in photos, and addition shed roofs still read prominent/hip-like from the rear.

### Largest remaining discrepancy

Lanai execution: the hipped lanai roof intersects the main eave and hides the long facade, while dark posts and a solid dark lattice skirt contradict the white chamfered posts, elliptical arches, and open lattice in the photos. Lower the lanai roof junction below the eave, lighten posts/arches/skirt to painted white with open lattice, and subordinate the rear-addition roofs further.
