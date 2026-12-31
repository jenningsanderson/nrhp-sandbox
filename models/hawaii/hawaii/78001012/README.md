---
nrhp_ref: '78001012'
name: Lyman, Rev. D. B., House
state: hawaii
county: Hawaii
city: Hilo
address: 276 Haili St.
gers_id: 20e7fc45-d4d6-4eef-9303-0ce948e5502a
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; merged complex footprint; northern non-historic fabric not
  modelled
lon: -155.090438775
lat: 19.724048425
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001012.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001012.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001012
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; merged complex footprint; northern non-historic fabric not
    modelled
  sculptor_agent: 613159de-c8d8-49d3-a647-b5175c1407a0
  judge_agent: 57170f3f-0fe0-4548-8720-051e48615e1a
  fix_agent: c44c4698-e285-4427-b3d4-770a11d0c5ca
  rejudge_agent: 82c8fa85-425a-457b-9e25-6f8f95a4f2cf
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.090438775
  lat: 19.724048425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000176536c8e46263c0429eb87768b933401c959ba8e56263c062af665364b93340a01a2fdde46263c0ddefabcd5ab93340e137cf22e56263c0a3957b8159b933408274b169e56263c0c13e952e58b93340118e59f6e46263c0767176c652b93340e1968fa4e46263c03aafb14b54b9334029047289e36263c09d908c8b59b93340176536c8e46263c0429eb87768b93340
  bbox:
  - -155.0905345
  - 19.7239193
  - -155.0902755
  - 19.7242503
publishable: false
---

# 78001012 - Lyman, Rev. D. B., House

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 1, lon/lat
outline at line start). Rounds: stage-1 massing, stage-2 +openings,
stage-3 +materials/refinement (= candidate). Rendered render.png and
compared with nomination evidence. No generator, no photo textures.
Index/county README are the coordinator's; not touched. PENDING-JUDGE.

## Evidence / identity

Section 7 + 2 photos viewed: two-story+attic wood, wide two-story verandah, low-pitch gable corrugated-iron roofs, wood siding/trim, paneled doors, double-hung sash, green louvered shutters, 20-pane first-floor sash, one-story gabled wing at end, moved 1932 facing SE. Footprint point-in, 485.8 m2 L-shaped complex (named current occupant Big Island Substance Abuse Council); northern mass modelled lower, may include non-historic/rear fabric - flagged merged/complex.

Identity confidence: high for main block (point-in-footprint, 276 Haili St); complex footprint caveat.

## Stages

1. Massing: footprint-rooted body/roof form as documented in sculpt.py.
2. Openings/features: documented doors/windows/porch/steeple/lanai.
3. Materials/refinement: trim, bands, posts/rails/steps, palette.

## Palette / heights

Eave 6.8 m, total 9.6 m (see sculpt.py comments;
Overture height/floors in queue file where available).

## Gaps

Undocumented elevations use regular fenestration consistent with the
documented elevations; inferred items are labelled in sculpt.py/README.

## Stage-5 fix round (re-judge pending; verdict unchanged)

Judge's largest discrepancy addressed first: the two large northern
complex masses are removed entirely. The model is now only the
documented historic house — main two-story-and-attic block, its wide
two-story verandah, and a one-story gabled wing projecting north from
the east end (u 7.0–12.8, v −0.7–6.3, inside the footprint's northern
arm but much smaller than it); the rest of the L-shaped complex
footprint is left unmodelled as non-historic/museum fabric rather than
filled. The separate upper-verandah shed roof (6.55–7.05 m, double-
roofing the verandah) is removed; the main gable's front slope is
continued in its own plane over the verandah so the main roof covers it
as photographed, with upper posts shortened to meet it. The three small
attic windows were added to the east gable end, the near-blank main rear
wall got regular sash both stories (clear of the wing), and the green
shutters were reduced from oversized solid slabs to 0.32 m louvered
panels flanking — not covering — the sash, with thin louver slats.
Verandah posts/rails/steps and front bay rhythm are unchanged. Saved as
rounds/stage-5.gltf; render.png updated; candidate.gltf verified
byte-identical to stage-5 after a clean no-argument rebuild.

## Judge reviews

# Judge review — 78001012 Rev. D. B. Lyman House

Judge: independent judge (did not sculpt). Scored very critically against
nomination Section 7 and VIEW photos in `.cache-nrhp-match/nps-hi/`,
`render.png` plus an opposite-elevation render from `candidate.gltf`,
and `sculpt.py`/`README.md` identity and footprint caveats.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Evidence

Section 7 + 2 photos (SE and SW corners, 1974) re-read: two-story-and-attic wood house, wide two-story verandah, low-pitch gable corrugated-iron roofs, wood siding/trim, paneled doors, double-hung sash with green louvered shutters, 20-pane first-floor sash, one-story gabled wing projecting from the end of the main building, moved 1932 facing SE. Photos also show three small attic windows in the gable end and a separate hipped-roof building beside the house.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---|
| Massing / roof | 2.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / colour | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **2.90** |

**Verdict: HELD** (mean 2.90; pass bar mean >= 3.5, none < 3, footprint >= 3)

## Largest discrepancy

The footprint's northern complex mass is modelled as two large gabled/hipped house blocks behind the main block, dominating the model; the documented form is a main block with a one-story wing at its end, and the extra mass reads as non-historic/museum fabric, not the Lyman house.

## Regression / detail pass

Verandah posts/rails/steps and green shutters are present and regular; bay rhythm on the front is plausible. Regression/detail: a separate shed roof at 6.55-7.05 m under the main eave double-roofs the upper verandah (photos show the main roof covering it); attic gable windows are missing; shutter panels are oversized solid slabs; rear masses have almost no openings on the main rear wall. Complexity was added (rear blocks) without nomination evidence.

## Specific fix instructions

1. Model only the main two-story block, its verandah, and the one-story end wing as the historic house; shrink/remove the northern complex masses or clearly separate them as non-historic fabric, and re-check which footprint portion is the house.
2. Remove the extra upper-verandah shed roof so the main gable eave covers the upper verandah; add the three small attic gable windows.
3. Reduce shutter panels to louvered-shutter proportions flanking, not covering, the sash.

## Re-Judge (stage-5 fix, independent re-judge)

Re-judge: independent judge (did not sculpt or fix these models).
Re-read nomination evidence in `.cache-nrhp-match/nps-hi/` (Section 7 +
photos), viewed `render.png` plus an opposite-elevation render from
`candidate.gltf` (verified byte-identical to `rounds/stage-5.gltf`),
and checked regression against `rounds/stage-3.gltf`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

### Evidence

Section 7 re-read (two-story-and-attic wood house, wide two-story verandah, low-pitch gable corrugated-iron roofs, green louvered shutters, 20-pane first-floor sash, one-story gabled wing at the end, moved 1932 facing SE) and both 1974 photos (SE and SW corners) viewed, including three small attic windows in the gable end.

### Scores (0-5, 0.5 steps)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.5 |
| Materials / colour | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.30** |

**Verdict: HELD** (mean 3.30; pass bar mean >= 3.5, none < 3, footprint >= 3)

### Regression / detail pass

Vs stage-3: the two large northern complex masses are gone — model is now main block + verandah + small one-story end wing, a clear improvement with no massing regression; separate upper-verandah shed roof removed, attic windows added, shutters reduced to 0.32 m flanking panels. But the claimed rear-wall sash do not read in the opposite render (rear elevation still near-blank), and the sash themselves are solid green accent, so sash and shutters merge into green slabs instead of white sash with green shutters.

### Largest remaining discrepancy

Rear elevation still reads blank in the opposite render despite the stage-5 rear sash, and front sash/shutters merge as solid green slabs; the verandah roof plane also cuts across the upper sash. Fix rear-window placement/orientation so they actually show, make sash pale with green shutters only, and lift the verandah roof edge clear of the upper windows.
