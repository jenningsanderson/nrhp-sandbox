---
nrhp_ref: '82000016'
name: Champlin, Peleg, House
state: rhode-island
county: Washington
city: New Shoreham
address: Rodman Pond Lane
gers_id: 678d7166-dae8-49b1-a569-849cf3bf8eb0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.59287895
lat: 41.1902368375
eave_height_m: 3.3
total_height_m: 5.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000016
sculpt: sculpt.py
anchor:
  lon: -71.59287895
  lat: 41.1902368375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c5cd041ef3e551c0e498767b5a9844404edf217bf3e551c04a50b28b589844403df3cd91f0e551c0866e9b4e57984440b5e1b034f0e551c020b75f3e599844404987e2e9f0e551c09d908c8b5998444020c319b2f0e551c043fdd3b25a98444054747f50f2e551c0efe4d3635b9844407e384888f2e551c0b4b8b53b5a984440c5cd041ef3e551c0e498767b5a984440
  bbox:
  - -71.5929859
  - 41.1901644
  - -71.592786
  - 41.190289
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 26ede3a7-b6a4-4a53-a66f-be93219a1f87
  judge_agent: e8814abe-073c-426b-b15c-bb38d17e31d8
  fix_agent: 1b0786b8-22cf-4794-8bd7-2961e7eed280
  rejudge_agent: 594b5d35-f0c6-49a5-ab82-d58d58f87b50
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000016 — Champlin, Peleg, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`,
cache render-82000016.png) and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- c.1820 simple shingled story-and-a-half gabled centre-chimney house, slightly later one-storey gable ell at western corner of north (rear) side; barn outbuilding not modelled. Exterior walls and roofs shingled, plain painted corner/ridge boards, rubblestone foundations, central brick chimney rebuilt.
- South facade central doorway flanked by two pairs of windows, simply molded surround, four-pane transom; gable ends two bays deep, pair of windows upper and lower; 6/6 sash replaced 2/2 first storey. Ell: pair of windows + doorway east facade, three windows + door west. Photo 1 viewed: south front + east gable, rear ell, Y gutters.

## Match decision

No candidates in matches file: Block Island was excluded by the candidates fetch latitude cutoff (min lat 41.304). Re-fetched Overture 2026-12-16.0 Block Island buildings into cache-washington-5/overture-block-island.json (2,802 rows). Chosen 678d7166 v2, area ~140 m2, ~47 m east of NPS point, house+ell shape with 7ef08d45 small building south (barn/outbuilding); published coords 41.19000,-71.59389 are ~88 m west, so identity provisional, held. Mapillary 300 m: 0 panoramas.
Chosen GERS 678d7166-dae8-49b1-a569-849cf3bf8eb0 (Overture version 2, area 140.2 m2,
height 3.0508534908294678, sources ['OpenStreetMap', 'Microsoft ML Buildings']).
Anchor = footprint ring vertex-mean (-71.59287895, 41.1902368375), never the NRHP
point (-71.59341068899994, 41.19009324800004). Candidates/matches from
rhode-island-matches.json + overture-ri-candidates.json (Overture 2026-12-16.0);
Block Island refs re-fetched same release (see match decision). Mapillary
panorama search checked where identity was in doubt; results in match
decision, no Mapillary imagery used, no attribution owed.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 3.3 m /
   total 5.9 m from documented storeys/form and photos
   (Overture height: 3.0508534908294678).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text;
complex buildings outside the chosen footprint are flagged, not invented.

## Stage-5 fix (2026-12-31, fix agent; neither sculptor nor judge)

- South doorway centred with molded surround/four-pane transom, flanked by two symmetric pairs of windows (one pair was previously hidden; outward reference set to main-house centre).
- Gable ends corrected to two bays deep with paired upper/lower windows; small garret sash in west gable.
- Central brick chimney shrunk to photo proportions; one-storey rear ell legible with east pair+door, west three windows+door, north window.
- Shingled walls/roofs, plain painted corner/ridge boards, rubblestone foundation, Y-gutter and bulkhead; red-brown sash/door removed.
- Judge fix 5 (confirm identity vs published coordinates) NOT applied from cache alone; remains held unsure-match.
- Verification: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Stage-7 fix (2026-12-31, second fix iteration; neither sculptor, judge, nor stage-5 fixer)

- Rear ell subordinated: ell eave 2.7->2.45 m and ell ridge 4.35->3.45 m, well below the main ridge; main roof ridge trimmed 5.9->5.55 m and chimney/ridge board lowered to match, so the ell no longer pokes up as an odd triangle behind the ridge. Ell openings lowered to the new eave.
- Painted corner boards widened for legibility. Colours/panelization/offsets, FOOTPRINTS/GERS/anchor unchanged; identity flag (unsure-match, ~47 m east of NPS point, barn unmodelled) remains.
- Verification: `~/.local/bin/uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Stage-9 fix (2026-12-31, final fix iteration; neither sculptor nor judge)

- Upper gable windows inset toward the ridge centre and resized (centres v=-3.15/0.15, 0.72 m wide, 3.55-4.35 m) so the whole sash sits inside the gable triangle (roof line 4.53 m at the outer corners), instead of protruding through the roof slope; west garret sash likewise shrunk inside the triangle. Lower paired gable windows, colours/panelization, FOOTPRINTS/GERS/anchor unchanged; identity flag (unsure-match, ~47 m east of NPS point, barn unmodelled) remains.
- Verification: `~/.local/bin/uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Judge reviews

# Judge — 82000016 Champlin, Peleg, House (Rhode Island, Washington County, tranche W5)

Final scores: 3/2.5/2.5/2.5/2.5 = 2.60
Verdict: HELD
Largest discrepancy: The south facade's central doorway flanked by two pairs of windows is modelled with the door off-centre and one window pair missing, leaving half the front blank.
footprintProblem: unsure-match

Independent critical judge: README match decision, nomination Section 7 text and main photo(s) in the W5 evidence cache, and render.png were compared. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Provisional/assumptive identity is flagged where the README indicates it; verdict follows the score bar.

## Justification

- Massing 3/5: Story-and-a-half gabled centre-chimney house with rear ell matches Section 7 in outline and the exterior photo, but the main roof is oversized/low and the ell is barely visible behind it.
- Openings 2.5/5: Section 7: south central doorway with four-pane transom flanked by two pairs of windows; gable ends two bays deep with a pair upper and lower; ell with paired windows/doors. Render front has door plus two windows only; gable-end windows are misplaced toward the edges.
- Features 2.5/5: Central brick chimney is present but oversized and slab-capped; Y-gutter arrangement on the east gable, corner/ridge boards and bulkhead are absent.
- Materials 2.5/5: Uniform beige walls/roof contrast with documented shingled walls and roofs and rubblestone foundations; red-brown doors/sash are undocumented.
- Footprint 2.5/5: Provisional identity per README: chosen footprint ~47 m east of the NPS point and ~88 m from published coordinates, house+ell shape assumed; barn unmodelled.

## Regression / detail pass

Regular paired-window front rhythm was made asymmetric/incomplete. Chimney over-scaled relative to the story-and-a-half mass; ell under-expressed so the plan reads as a single block.

## Concrete fixes

1. Centre the south doorway with simply molded surround and four-pane transom, flanked by two pairs of windows (2/2 first storey, 6/6 above).
2. Correct gable ends to two bays deep with paired upper/lower windows, plus the small garret sash in the west gable.
3. Shrink the central brick chimney to photo proportions and make the one-storey rear ell legible with its east/west openings.
4. Apply shingled walls and roofs, plain painted corner/ridge boards and rubblestone foundation; remove red-brown sash.
5. Confirm identity/position against published coordinates before any pass; keep unsure-match until then.

## Independent re-judge — stage-5
Re-judge scores: 3.5/4/3/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: The chosen footprint lies ~47 m east of the NPS point (published coords ~88 m west), so identity remains provisional.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: story-and-a-half gabled centre-chimney house with rear ell matches Section 7/exterior photo, though main roof is oversized and the ell roof pokes up as an odd triangle behind the ridge. Openings 4: symmetric south front verified — central doorway with transom flanked by two window pairs; gable end two bays with upper/lower pairs. Features 3: smaller central brick chimney, corner boards, bulkhead/Y-gutter suggested but faint. Materials 3: shingled walls/roof in brown tones, rubblestone foundation a dark band, red-brown sash removed. Footprint 2.5: house+ell shape plausible but offset from NPS/published coords, barn unmodelled (unsure-match). Front-symmetry fix landed vs stage-3; no regression beyond ell-roof oddity.
Candidate hash verified equal to rounds/stage-5.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: The chosen footprint lies ~47 m east of the NPS point (published coords ~88 m west), so identity remains provisional.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: story-and-a-half gabled centre-chimney house matches Section 7 and the south/east photo, and the subordinated rear ell no longer pokes up as an odd triangle behind the ridge as at stage-5, though the main roof remains oversized. Openings 3.5: symmetric south front verified — central doorway with four-pane transom flanked by two window pairs, gable end two bays with upper/lower pairs — but the upper gable windows protrude awkwardly through the roof slope. Features 3: smaller central brick chimney, widened painted corner boards, bulkhead/Y-gutter suggested but faint. Materials 3: shingled walls/roof in brown tones and rubblestone foundation as a dark band, red-brown sash absent. Footprint 2.5: house+ell shape plausible but offset from NPS/published coords, barn unmodelled (unsure-match). Ell subordination is a gain with no major regression beyond the gable-window protrusion; identity caps the verdict.
Candidate hash verified equal to rounds/stage-7.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.

## Independent re-judge — stage-9
Re-judge scores: 3.5/4/3/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: The chosen footprint lies ~47 m east of the NPS point (published coords ~88 m west), so identity remains provisional.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: story-and-a-half gabled centre-chimney house with subordinated rear ell matches Section 7 and the south/east photo, though the main roof remains oversized. Openings 4: symmetric south front verified — central doorway with four-pane transom flanked by two window pairs, gable end two bays with upper/lower pairs — and the upper gable windows are now inset toward the ridge centre so the whole sash sits inside the gable triangle instead of protruding through the roof slope as at stage-7. Features 3: smaller central brick chimney, widened painted corner boards, bulkhead/Y-gutter suggested but faint. Materials 3: shingled walls/roof in brown tones and rubblestone foundation as a dark band, red-brown sash absent. Footprint 2.5: house+ell shape plausible but offset from NPS/published coords, barn unmodelled (unsure-match). Gable-window inset fix improves on stage-7 with no regression; identity caps the verdict.
Candidate hash verified equal to rounds/stage-9.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.
