---
nrhp_ref: '93000218'
name: Masonic Temple
state: west-virginia
county: marion
city: Fairmont
address: 320 Jefferson St.
gers_id: cb66aa5e-5cbb-4c06-82ce-e5111e825f4a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.14281958000001
lat: 39.48551894
eave_height_m: 18.0
total_height_m: 19.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000218.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000218.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000218
anchor:
  lon: -80.14281958000001
  lat: 39.48551894
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000010e445cb260954c0164b917c25be434052f01472250954c0d1f2f22a21be4340bacd65b41f0954c052071e8425be4340ef22a70a210954c062a81ec429be434010e445cb260954c0164b917c25be4340
  bbox:
  - -80.1429928
  - 39.4853872
  - -80.1425601
  - 39.4856496
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000218 — Masonic Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Section7: Masonic Temple large five-story mixed use + partial sixth + basement, three bays front eight sides, flat roof, Beaux Arts beige face brick terra cotta, Roman arch windows keystones, four brick pilasters 4th-5th, brown brick upper, storefront, sides/back reddish common brick. Footprint 538m2 33x16m, Overture h14.96; model 5-story flat block, front 3 wide bays.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/93000218-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 37.2, dist 2.8m, area 538.0m2, name None, evidence ['dist 2.8m']; flag: height from Overture/stories.
Anchor = footprint ring vertex-mean (-80.14281958000001, 39.48551894), never the NRHP point [-80.14258792399994, 39.485611979000055].
Footprint 538.0 m2, dist 2.8 m, score 37.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 18.0 m, total 19.2 m. 5 stories + partial 6th; Overture 14.96m is lower bound.
No Mapillary used. No self-judge; held pending independent judge.

## Stage-5 fix (held, awaiting re-judge)

Front reworked as three wide bays with paired sash, three Roman-arch windows with keystones, four brick pilasters with capitals/bases, terra-cotta banding and bracketed cornice, dark/brown storefront level with sign band, square nameplate pediment with medallions (lettering not modelled), set-back partial sixth floor; side bays narrowed to eight regular openings.

`rounds/stage-5.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Stage-6 fix (held, awaiting re-judge)

Brick sides implemented: wall material is now reddish common brick for sides/back/partial sixth, with a beige face-brick (trim) overlay on the three-bay Beaux Arts front; Roman arches given piers, stepped heads and keystones, paired sash meeting rails/mullions/lintels/sills, pilasters re-asserted in brown brick, nameplate inset and cap, side stone sills/lintels, partial-sixth cornice and rear sash; pale long-strip flat roof with parapet coping. Render is front-oblique (documented front faces away from the default camera; labelled in the render title).

`rounds/stage-6.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Judge reviews

# Judge review — 93000218 Masonic Temple

Independent judge (did not sculpt this model). Render, README and sculpt.py
compared against cache-wv8 nomination Text/Photos (Section 7 and photo sheet).
Regression/detail pass included: window regularity, bay rhythm, and silhouette
details checked against NPS text/images; no complexity credited without evidence.

Scores: massing/roof 3.0, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 3.0 (mean 2.70)

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 3.0 (mean 2.70)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean >=3.5, no category <3, footprint >=3)

## Findings

Five-story flat-roof beige-brick block on a plausible 538 m2 footprint (2.8 m dist), with three-bay front/eight-bay side counts in code. Render openings are oversized regularised panels, not the photo's paired sash within three wide bays, three Roman-arch fourth-floor windows, four pilasters, terra-cotta banding/cornice with brackets/dentils and square nameplate pediment; brown first floor/storefront and partial sixth floor are not legible.

**Largest fix:** Rework front as three wide bays with paired sash, Roman arches, pilasters, terra-cotta cornice/pediment, brown storefront level and partial sixth.

Final scores: 3.0/2.5/2.0/3.0/3.0 = 2.70
Verdict: HELD
Largest discrepancy: see judge findings above.
footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)

Five-story flat-roof massing and eight-bay side rhythm are plausible on the 538.0 m2 footprint (2.8 m), but the documented front features and brown storefront level do not read, so features fail the bar. Candidate verified identical to `rounds/stage-5.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.0/3.0/2.5/3.0/3.0 = 2.90
Verdict: HELD
Largest discrepancy: three-bay Beaux Arts front with Roman arches, pilasters, terra-cotta cornice and nameplate pediment is not legible in render (side elevation dominates), side walls are beige instead of reddish common brick, and the partial sixth floor reads as an inset dark slab.
footprintProblem: none

## Re-judge — stage 6 (independent, did not sculpt/fix)

Three-bay Beaux Arts front with paired sash, Roman-arch row, brown pilasters, terra-cotta cornice/nameplate band, brown storefront level, reddish common-brick side with eight-bay rhythm and partial sixth floor now read against the photos on the 538.0 m2 footprint (2.8 m); footprint fit and flat-panel glazing keep it below pass. Candidate verified identical to `rounds/stage-6.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Regression/detail pass: window regularity, bay rhythm and silhouette details checked; no complexity credited without evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: footprint fit is only adequate (538.0 m2, 2.8 m) and openings render as irregular flat panels; partial sixth reads as an inset slab.
footprintProblem: none
