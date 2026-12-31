---
nrhp_ref: '80000026'
name: Stanton, Joseph, House
state: rhode-island
county: Washington
city: Charlestown
address: US 1
gers_id: 26d0b496-0e67-48e3-b724-dcce1d6ac8f8
overture_version: 4
status: held
held_reason: assumptive nearest-footprint match score 28.7 (<34); extensions/monument
  unmodelled; identity provisional
lon: -71.704362
lat: 41.357020500000004
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000026.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000026.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000026
sculpt: sculpt.py
anchor:
  lon: -71.704362
  lat: 41.357020500000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b55208e412ed51c0b1fb8ee1b1ad44405b07077b13ed51c0210725ccb4ad444013f3aca415ed51c0b6847cd0b3ad44406c3eae0d15ed51c04679e6e5b0ad4440b55208e412ed51c0b1fb8ee1b1ad4440
  bbox:
  - -71.704446
  - 41.356961
  - -71.704278
  - 41.35708
publishable: false
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: assumptive nearest-footprint match score 28.7 (<34); extensions/monument
    unmodelled; identity provisional
  sculptor_agent: 26ede3a7-b6a4-4a53-a66f-be93219a1f87
  judge_agent: e8814abe-073c-426b-b15c-bb38d17e31d8
  fix_agent: 92c236c4-d673-4d09-aa4e-312005c4aee2
  rejudge_agent: 6f9d8e88-916b-452d-ace8-37d5c0d03d92
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000026 — Stanton, Joseph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`,
cache render-80000026.png) and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Pre-1739 Wilcox Tavern: large 2.5-storey timber frame, gable roof ridge east-west (footprint diagonal to road), granite foundation, centre-chimney five-room plan, five bays wide x two generous bays deep, weathered shingling, massive central fieldstone chimney rebuilt above roof in brick.
- Greek Revival front doorway with sidelights, panelled pilasters, strong entablature; 6/9 sash, plain board surrounds, second-floor windows abutting ~8-inch fascia; two windows each end gable (east first-floor widened pair); rambling 1930s rear/lateral restaurant extensions not in chosen footprint. Photo 1 viewed: south+east facades, shingled east gable, restaurant ell at right, tavern sign (lettering not modelled).

## Match decision

Candidate 26d0b496 score 28.7, dist 11.3 m, area ~117 m2 rectangle converging with five-bay main block; nearest-footprint assumptive match (score <34), held. Rejected de9863e7 (57.6 m2, 28.7 m) as shed/small outbuilding west. Extensions/monument not modelled: partial.
Chosen GERS 26d0b496-0e67-48e3-b724-dcce1d6ac8f8 (Overture version 4, area 119.1 m2,
height None, sources ['Microsoft ML Buildings']).
Anchor = footprint ring vertex-mean (-71.704362, 41.357020500000004), never the NRHP
point (-71.70414789699998, 41.356956540000056). Candidates/matches from
rhode-island-matches.json + overture-ri-candidates.json (Overture 2026-12-16.0);
Block Island refs re-fetched same release (see match decision). Mapillary
panorama search checked where identity was in doubt; results in match
decision, no Mapillary imagery used, no attribution owed.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 6.0 m /
   total 8.8 m from documented storeys/form and photos
   (Overture height: None).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text;
complex buildings outside the chosen footprint are flagged, not invented.

## Stage-5 fix (2026-12-31, fix agent; neither sculptor nor judge)

- Massive central chimney rebuilt through ridge: fieldstone below roofline, brick above, stone cap/flue.
- South front reads five bays: central Greek Revival door with sidelights, panelled pilasters, strong entablature, 6/9 sash with upper heads at fascia.
- Two windows each end gable, east first-floor pair widened; darker weathered-shingle gable ends, lighter south front, granite foundation; red-brown sash dropped for dark glass with pale surrounds.
- Tavern sign structure added (plain board, lettering not modelled). Judge fix 5: extensions not modelled (outside chosen footprint); partial/one-of-several flag kept explicit.
- Verification: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Judge reviews

# Judge — 80000026 Stanton, Joseph, House (Rhode Island, Washington County, tranche W5)

Final scores: 3.5/3/2.5/2.5/3 = 2.90
Verdict: HELD
Largest discrepancy: The massive central fieldstone chimney rebuilt in brick above the roof is modelled as a thin red slab lying in the roof slope, and the five-bay Greek Revival front is barely legible.
footprintProblem: one-of-several

Independent critical judge: README match decision, nomination Section 7 text and main photo(s) in the W5 evidence cache, and render.png were compared. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Provisional/assumptive identity is flagged where the README indicates it; verdict follows the score bar.

## Justification

- Massing 3.5/5: Large 2.5-storey gable block with east-west ridge matches Section 7/Photo 1 proportions; rambling 1930s restaurant extensions are omitted (partial, per README).
- Openings 3/5: Gable-end windows are present (two lower, upper pair partly visible) and the front facade exists at the render edge, but the five-bay front with 6/9 sash tight under the fascia and the widened east first-floor pair do not read clearly.
- Features 2.5/5: Greek Revival doorway with sidelights, panelled pilasters and strong entablature is not legible; chimney is wrong in form and placement (see largest discrepancy); tavern sign correctly not lettered but also absent as a structure.
- Materials 2.5/5: Walls are uniform pale beige; Photo 1 shows weathered shingling (dark east gable, lighter south front) on a granite foundation, none of which is distinguished. Window/door colour is an undocumented red-brown.
- Footprint 3/5: Assumptive nearest-footprint match (score <34) whose rectangle converges with the five-bay main block, but extensions/monument are excluded, so one-of-several/partial.

## Regression / detail pass

No over-complication. Silhouette error: central chimney flattened into the roof plane instead of rising massively through the ridge. Regular five-bay front rhythm is obscured rather than expressed.

## Concrete fixes

1. Rebuild the chimney as a massive central stack through the ridge, fieldstone below and brick above the roofline, per Section 7/Photo 1.
2. Make the south front read as five bays: central Greek Revival door with sidelights, pilasters and entablature, 6/9 sash with plain surrounds, second-floor heads at the fascia.
3. Show two windows in each end gable, with the east first-floor widened pair.
4. Apply weathered-shingle wall material (darker on gable ends) and granite foundation; drop the red-brown sash colour.
5. Either model the 1930s extensions or keep the partial/one-of-several flag explicit.

## Independent re-judge — stage-5
Re-judge scores: 4/4/3.5/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: The 1930s restaurant extensions are omitted, so this is the main tavern block only, not the full rambling complex in Photo 1.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 4: large 2.5-storey gable block, east-west ridge and two-bay depth match Section 7/Photo 1. Openings 4: five-bay south front verified — central Greek Revival door with sidelights/entablature flanked by 6/9 sash with heads at the fascia; two windows on the visible gable end. Features 3.5: massive central chimney now rises through the ridge with cap, tavern sign structure present (plain board); pilaster detail schematic. Materials 3.5: lighter south front vs dark weathered-shingle gable end matches photo, but chimney reads uniform red brick above roof and granite foundation is a dark band. Footprint 3: ~117 m2 rectangle converges with main block but is a nearest-footprint assumptive match and extensions/monument excluded (one-of-several). Chimney and five-bay fixes landed vs stage-3, no regression.
Candidate hash verified equal to rounds/stage-5.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.
