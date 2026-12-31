---
nrhp_ref: '85001653'
name: Northrup, Stephen, House
state: rhode-island
county: Washington
city: North Kingstown
address: 99 Featherbed Lane
gers_id: b03c5d5b-7804-4762-9456-a916446899ee
overture_version: 1
status: held
lon: -71.447433325
lat: 41.5511973625
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001653.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001653.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001653
sculpt: sculpt.py
anchor:
  lon: -71.447433325
  lat: 41.5511973625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009c27e840a0dc51c09af27c618dc64440b937bf61a2dc51c02e36525b8fc64440e3885a3fa2dc51c0bc4c5eae8fc644404d39155fa3dc51c03307f7b990c644404029ffffa4dc51c088fd54cb8cc64440d67844e0a3dc51c0a70293c08bc644403b2a487da3dc51c0c48bcfae8cc644401f1a715ca1dc51c03048fab48ac644409c27e840a0dc51c09af27c618dc64440
  bbox:
  - -71.4475708
  - 41.551108
  - -71.4472811
  - 41.5512917
publishable: false
held_reason: below judge pass bar (mean 3.7, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
review_status: stage-7 fix round applied per JUDGE.md stage-5 re-judge; awaiting independent
  re-judge; no score claimed
quality:
  verdict: HELD
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e26ff035-60f1-4a50-910a-7453d9559172
  judge_agent: 60d3e22d-f2c7-40f9-9681-fcce2b84390e
  fix_agent: 1e2fe4d7-3374-4cd2-89ae-d9df5eaa676c
  rejudge_agent: 964b8291-84bd-4442-9f26-91dda58e00ee
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001653 — Northrup, Stephen, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Two-storey shingled flank-gable house, early-18th-century original with mid/late-18th-century section added at chimney end and mid-19th-century rear ell; facade west to Featherbed Lane, slightly asymmetrical five-bay front, doorway just north of centre matched by large chimney projecting from ridge, older south section longer (Section 7).
- Photo p.1 viewed: dark shingle two-storey facade, white-trimmed regular windows, central-offset door and large brick chimney.

## Match decision

Reassigned by size: rejected nearest 60e7f0a0 score 21.8 dist 18.2m area 13.3m2 as shed; chosen b03c5d5b score 17.5 dist 22.5m area 237.3m2, rotated house-plus-ell footprint. Identity: assumptive/reassigned, held.
Chosen GERS b03c5d5b-7804-4762-9456-a916446899ee (Overture version 1, score 17.5,
dist 22.5m, area 237.3m2). Anchor = footprint ring vertex-mean
(-71.44743332500, 41.55119736250), never the NRHP point (-71.44740065799994, 41.55148771900008).
Mapillary panorama search around the NRHP point returned no coverage, so no
Mapillary imagery was used and no Mapillary attribution applies.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.6m/ridge 8.2m from two storeys and photo; no Overture height on chosen footprint.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering, if any, is a plain band, not modelled text.

## Stage-5 fix round (per JUDGE.md concrete fixes)

Main block NOT shortened: footprint u-extent -8.9..7.1 m verifies the 16 m
length (judge's verify alternative); older south section (9 m) vs north
addition (7 m) now marked by seam/corner board at the offset door line.
Rear ell lowered below main-ridge sightline; large brick chimney raised on
ridge aligned with offset door; walls darkened to shingle, trim white.
Reassigned footprint identity remains unverified, held.
Tranche-wide: long walls/roof slopes segmented into bays and opening planes
offset proud of walls so regular sash no longer bowtie-triangulates in
painter-sorted renders; accent colour no longer misused for chimneys/
foundations (glazing uses roof-dark). Verified: `uv run python sculpt.py`
exit 0, `rounds/stage-5.gltf` hash matches `candidate.gltf`, `render.png`
(z-buffer, principal facade) viewed against nomination photo. Status held,
publishable false, no scores.

## Stage-7 fix round (per JUDGE.md stage-5 re-judge)

Section seam board moved from u=1.0, where it bisected the window above
the offset door, to u=2.2 between that bay and the next window, still
marking the older-south/north-addition junction zone; no other geometry,
footprint, GERS or anchor change. Reassigned footprint identity remains
unverified, held — not resolved here.
Stage-5 panelization, opening offsets and base colours otherwise kept.
Verified: `uv run python sculpt.py` exit 0, `rounds/stage-7.gltf` hash
matches `candidate.gltf`, `render.png` (z-buffer, principal facade) viewed
against nomination photo. Status held, publishable false, no scores.

## Judge reviews

# Judge — 85001653 Northrup, Stephen, House

Final scores: 3/3.5/2.5/3/2.5 = 2.9
Verdict: HELD
Largest discrepancy: 16 m-wide main block with rear ell peak and chimney hidden behind the roof does not read as the slightly asymmetrical five-bay two-storey shingled house in the photo.
footprintProblem: unsure-match

Independent critical judge (did not sculpt); nomination Section 7 text and main photo(s) in cache-washington-6 viewed, render.png viewed. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Categories: massing/openings/features/materials/footprint.

## Justification
- Massing 3: Two-storey flank-gable block and rear ell present, but block is too long/low, ell roof pokes up behind ridge, and large ridge chimney is barely visible vs prominent chimney in photo.
- Openings 3.5: Five-bay two-storey regularity and offset door are coded; render triangulation blanks the right half of facade, making regular windows look missing/irregular.
- Features 2.5: Offset door/chimney alignment (Section 7) not legible; no older-south-section length distinction.
- Materials 3: Shingle texture specified, but walls render light beige vs dark shingled facade in photo; trim not white.
- Footprint 2.5: README: reassigned by size from shed candidate, score 17.5, 237.3 m2 house-plus-ell — assumptive identity flagged.

## Regression / detail pass
Silhouette-detail error: ell gable peak behind main ridge reads as an unrelated roof; regular five-bay windows made irregular by shading/blanking.

## Concrete fixes
1. Shorten main block or verify 16 m length against footprint; lower ell so its roof stays below main ridge sightline.
2. Raise/centre large brick chimney on ridge aligned with offset door.
3. Darken shingle walls, white trim; fix window triangulation so all five bays read.
4. Confirm reassigned footprint identity (22.5 m, low score) before publish.

## Independent re-judge — stage-5
Re-judge scores: 4/4/3.5/4/2.5 = 3.6
Verdict: HELD
Largest discrepancy: The reassigned footprint identity (score 17.5, 22.5 m, chosen by size over a shed candidate) remains unverified, holding an otherwise strong model.
footprintProblem: unsure-match

Justification: Hash verified candidate.gltf == rounds/stage-5.gltf. Massing 4: two-storey flank-gable block with rear ell lowered below the main-ridge sightline matches Section 7/photo; on the fixer's rejected fix, the fixer is right — the judge offered 'shorten or verify', the footprint u-extent (-8.9..7.1 m) verifies the 16 m length, and the photo itself shows a long five-bay facade, so not shortening is evidence-based, not evasion. Openings 4: slightly asymmetrical five-bay two-storey regularity and offset door now read across the whole facade (stage-3 blanking/triangulation fixed), white trim against dark walls as in photo. Features 3.5: large brick chimney raised on the ridge aligned with the offset door per Section 7, older-south-section seam marked; the seam board bisects the window above the door, a small over-complication, and the door renders as a red double door. Materials 4: walls darkened to shingle with white trim, matching the dark shingled facade in the photo, a clear gain over stage-3 beige. Footprint 2.5: assumptive/reassigned identity unverified (README) — mean clears the bar but footprint < 3, so HELD on identity alone.

## Independent re-judge — stage-7
Re-judge scores: 4/4/4/4/2.5 = 3.7
Verdict: HELD
Largest discrepancy: The reassigned footprint identity (score 17.5, 22.5 m, chosen by size over a shed candidate) remains unverified, holding an otherwise strong model.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Hash verified candidate.gltf == rounds/stage-7.gltf. Massing 4: two-storey flank-gable block with rear ell below the main-ridge sightline matches Section 7/photo, and the verified 16 m footprint length suits the long five-bay facade. Openings 4: slightly asymmetrical five-bay two-storey regularity and the door just north of centre read across the whole facade with white trim against dark walls, as in the photo. Features 4: large brick chimney on the ridge aligned with the offset door per Section 7, and the seam-board fix is verified — the board now sits between the door bay and the next window, marking the older-south/north-addition junction without bisecting the window above the door; the door still renders red. Materials 4: dark shingle walls with white trim match the dark shingled facade in the photo. Footprint 2.5: assumptive/reassigned identity unverified (README) — mean clears the bar but footprint < 3, so HELD on identity alone. No regression versus stage-5.
