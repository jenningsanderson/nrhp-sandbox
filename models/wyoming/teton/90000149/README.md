---
nrhp_ref: '90000149'
name: Squirrel Meadows Guard Station
state: wyoming
county: Teton
city: City Unavailable
address: Forest Rd. 20031
gers_id: 61c5f44b-6747-4893-a583-9a5f999c724f
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several — cabin modelled, frame outhouse (2nd contributing)
  has no footprint and is unmodelled; outline width oversize (10.6x8.1 m vs documented
  32x18 ft), walls to documented width
footprint_evidence: named candidate 61c5f44b 'Squirrel Meadows Guard Station' (55.2
  m from NRHP point, 82.0 m2, OSM, name-sim 1.00); scrutinized — see body
lon: -111.0220142
lat: 44.0630506
eave_height_m: 2.75
total_height_m: 4.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000149
sculpt: sculpt.py
anchor:
  lon: -111.0220142
  lat: 44.0630506
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 010300000001000000050000000686072868c15bc049264cbd130846406a172e066ac15bc0eb515d6512084640be011c3169c15bc00f1a0b5410084640360d405967c15bc0d32934b5110846400686072868c15bc049264cbd13084640
  bbox:
  - -111.0220962
  - 44.0629983
  - -111.0219329
  - 44.0631024
publishable: false
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000149 - Squirrel Meadows Guard Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256 `a9e5799c4b3fa83b018b896d5342d8e7a78b8b335a4fdb79992c88802fc6f03b`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with nomination photos. No generic generator, no photo textures, no Mapillary, never Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 + continuation sheets read; photos viewed)

Text+Photos fetched cache-first sequentially 2026-12-31 (one transient NPS 500 on Text, succeeded on paced retry; no 429). Cabin NW/SW/SE/NE corners, grounds, outhouse photos viewed. Two contributing buildings: log cabin + frame outhouse. Cabin 32x18 ft, kitchen west, living/bedroom east, 6 ft screened porch east; front-gabled east-west roof, overhanging eaves, light-green galvanized metal over wood shingles; brown lodgepole log walls, saddle notches, concrete foundation; west centered panel door (1 light), east panel door 4 lights offset south with porch screen door; five 6-light sliding sash windows (2N/2S/1E); brick chimney. Outhouse 4.5x3.5 ft false-log, green shingles.

## Match decision / footprintProblem (scrutinized)

Named candidate is 55.2 m from the NRHP point, but identity is defensible: exact name, long axis/length fit documented 32 ft incl. porch, and the only other candidate 108.8 m south matches the excluded Wyoming Fish & Game cabin described as ~180 ft south — so the named footprint is the Guard Station and the offset is NRHP point error. Outline width 8.1 m is oversize vs documented 5.49 m; walls modelled to documented width centred in outline. footprintProblem: one-of-several + too-big width. Anchor ring vertex-mean, unverified.

## Stages

1 Cabin block, east porch, front gable, foundation. 2 Doors, 2+2+1 windows, chimney, porch posts, steps. 3 Log coursing, saddle-notch corners, porch screening, purlin ends. Render viewed vs photos.

## Palette / heights

Brown log, light-green metal roof, dark sash. Eave 2.75 m, ridge 4.65 m estimated from photos.

## Gaps

Outhouse unmodelled (no footprint; moved historically, location not in candidates). Fish & Game cabin excluded per nomination.

## Judge reviews

# JUDGE — 90000149 Squirrel Meadows Guard Station (stage 3, independent)

Judge did not sculpt this model. Evidence: README/render.png vs cached nomination Text/Photos (Section 7 + cabin corners/grounds/outhouse sheet). No NPS fetch needed (cache complete); never Overpass.
Candidate == stage-3 verified: sha256 `a9e5799c4b3fa83b018b896d5342d8e7a78b8b335a4fdb79992c88802fc6f03b` for both files.

## Identity / footprintProblem
Identity defensible: exact-named candidate 55.2 m from NRHP point, length/long axis fit 32 ft incl. porch, and the southern candidate matches the excluded Wyoming Fish & Game cabin ~180 ft south — offset is NRHP point error. footprintProblem **one-of-several** (frame outhouse, 2nd contributing, unmodelled, no footprint) plus too-big width (outline 10.6x8.1 m vs documented 32x18 ft; walls to documented width). **Partial resource: cannot PASS on the cabin component alone.**

## Scores (pass: mean >=3.5, no category <3, footprint fit >=3)
| Category | Score | Basis |
|---|---:|---|
| Massing/roof | 4.0 | Rectangular log cabin, east screened porch under front gable, overhanging eaves match photos |
| Openings/bays | 3.5 | Two side windows correct (2N/2S/1E documented); east/west panel doors not legible in render, porch reads as solid dark block not screening |
| Features | 3.0 | Chimney short/fat/black vs tall brick stack + pipe in photos; porch posts/screen/steps weak; outhouse missing |
| Materials/color | 3.5 | Brown lodgepole log and light-green metal roof correct; roof a touch saturated/flat, sash very dark |
| Footprint fit | 2.5 | Width oversize corrected in walls, but 55 m point offset + missing contributing outhouse |
| **Mean** | **3.30** | |

## Verdict: HELD (partial one-of-several; also below pass bar)
Largest stage-5 fixes: (1) model/locate the 4.5x3.5 ft false-log outhouse or keep explicitly held as partial — do not pass cabin alone; (2) make east porch read as screened (posts, translucent/mesh panels, offset-south screen door, steps) not solid; (3) taller brick chimney with thin pipe, and verify east 4-light / west 1-light doors in a gable-end render.

## Re-judge — stage 5 (independent critical, 2026-12-31)

Judge did not sculpt. Read SKILL.md, README, prior JUDGE above, cached
nomination Section 7/continuation + photos, render.png. Candidate ==
rounds/stage-5.gltf verified sha256
`df724bbb4d4147d75b0432622ee53d96c9b3301d91e0d1c8de2d7bb09b0888e5`.
footprintProblem **one-of-several, partial**: cabin modelled; frame
outhouse (2nd contributing, 4.5x3.5 ft false-log, green shingles)
unmodelled, no footprint, none invented. Not labelled principal-pass;
README explicitly states it cannot pass on the cabin alone.

| Category | Score | Basis |
|---|---:|---|
| Massing/roof | 4.0 | 32x18 ft log cabin, east screened porch under front gable, overhanging eaves match photos |
| Openings/bays | 4.0 | 2 south windows visible (2N/2S/1E documented), east window in porch, offset-south screen door + steps legible |
| Features | 3.5 | Porch now screened (posts/mesh/header) not solid, taller brick chimney + thin pipe; capped by missing outhouse, chimney still short |
| Materials/color | 3.5 | Brown lodgepole log, paler light-green metal roof correct; screen grid too pale/regular, corner log ends over-pale |
| Footprint fit | 2.5 | Width oversize corrected in walls, but 55.2 m NRHP-point offset, too-big outline, missing contributing outhouse |
| **Mean** | **3.50** | |

**Verdict: HELD** — partial one-of-several (cannot pass on cabin alone)
and footprint fit <3, despite mean at bar. No material regression;
screen-panel regularity is the only stage-5 overcorrection. Next:
locate/model outhouse or keep explicitly held partial. Ship with
quality noted.
