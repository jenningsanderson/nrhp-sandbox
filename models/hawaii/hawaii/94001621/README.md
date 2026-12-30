---
nrhp_ref: '94001621'
name: Uchida Coffee Farm
state: hawaii
county: Hawaii
city: Kealakekua
address: Off Mamalahoa Hwy.
gers_id: 4cb9dbdc-e6eb-4615-8d8e-85de421cb0af
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; house only; coffee mill separate contributing building not
  modelled; front orientation inferred
lon: -155.9137976
lat: 19.4925636
eave_height_m: 5.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001621.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001621.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001621
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; house only; coffee mill separate contributing building not
    modelled; front orientation inferred
  sculptor_agent: 9e281fb2-3f73-4f80-92dd-f4452e5ef1b5
  judge_agent: aa78388c-b528-442d-ab2e-ed74fe41e4d8
  fix_agent: 38ec9760-bff8-4020-ac6a-5475bba45c3c
  rejudge_agent: f6e98b4e-6892-47ac-bc27-a1009baccc75
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.9137976
  lat: 19.4925636
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006adfdc5f3d7d63c0bcae5fb01b7e3340f2ed5d833e7d63c0bcae5fb01b7e3340f2ed5d833e7d63c0ea793716147e33406adfdc5f3d7d63c0ea793716147e33406adfdc5f3d7d63c0bcae5fb01b7e3340
  bbox:
  - -155.913881
  - 19.492494
  - -155.913742
  - 19.49261
publishable: false
---

# 94001621 - Uchida Coffee Farm

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Uchida Coffee Farm (94001621), off Mamalahoa Hwy, Kealakekua. Evidence: single-story 3-bedroom
vernacular house (1925), board-and-batten + tongue-and-groove single-wall, dark creosote-stained
wood, rusting corrugated-metal gable roof, front porch with double-door entry between kitchen and
1940s spare room, simple 1-to-6-lite sliding windows, eyebrow shades on SW side, rear on near
one-story stilts on steep grade, lava-rock/wood foundation. Mill (kuridana 8x12 ft, 15 ft high +
hoshidana drying shed) is a separate contributing building NOT in this footprint. Photos: house
front, house side + water tank, mill (1993) viewed. Footprint 4cb9dbdc: clean 14.6x12.8 m ML
rectangle 13 m from NRHP point, size fits house; larger/irregular candidates rejected as other
farm/ranch buildings. Front taken as south long side. Anchor = ring vertex-mean. No args.

## Match decision / identity caveats

house only; coffee mill/hoshidana separate contributing building not in footprint; ML rectangle, identity medium-high. Overture footprint version 4 (hawaii-versions.json).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai features.
3. Materials/refinement: trim bands, awning/canopy/columns/steps, palette.

## Palette / heights

Eave 3.4 m, total 5.2 m. Eave 3.4 m, gable ridge 5.2 m; single-story house on raised/stilt foundation.

## Gaps

See identity caveats above; undocumented rear/side fenestration is regular
inference, labelled as such for the judge. Photos digitized and viewed
for all five tranche-F buildings (see sculpt.py docstring).

## Stage 5 fix round (judge HELD, mean 2.70; re-judge pending)

Addressed judge's largest discrepancy first: grade modelled — floor held at
2.75 m over rear grade on four visible stilt/post rows lengthening toward
the rear (rear row ~2.6 m, bearer beams + cross-rail), entrance side at
grade with a buried front foundation strip; flat perimeter slab removed.
Eave/ridge heights in front matter updated to 5.6/7.4 m over rear grade
(house itself unchanged in size). Gable-end gaps closed with wall triangles
to the roof edge. Battens, porch and eave trim recoloured to dark creosote
accent (only window trim stays light); 1-to-6-lite bars added to front/back
sliders. Porch shallowed to 0.9 m deep — it still projects just beyond the
ML rectangle, flagged here rather than hidden. Footprint proportions: the
14.6x12.8 m rectangle is retained (no new match evidence this round; larger/
irregular candidates were rejected as other farm buildings at sculpt time),
so the long-low photo reading is recovered only via the stilted section, not
a rematch — identity caveat stands. Quality verdict unchanged pending
re-judge.

## Judge reviews

# Judge review — 94001621 Uchida Coffee Farm

Independent judge (did not sculpt). Evidence re-read: nomination
Section 7 (cached Text PDF) and Photos PDF (digitized, not text-only:
house front, house side with water tank, mill), `render.png`, plus
4-azimuth views re-rendered from `candidate.gltf`, `sculpt.py`/
`README.md` caveats. Note: the PNG renderer ignores the wall
base-color texture, so the dark creosote wall was judged from the
sculpt palette (WALL 0.32/0.26/0.20 — correct) plus roof/trim/accent
materials actually in the glTF.

## Scores (0–5, pass = mean ≥ 3.5, none < 3, footprint ≥ 3)

| Category | Score |
|---|---|
| Massing / roof | 2.5 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 2.5 |
| Footprint fit | 3.0 |
| **Mean** | **2.70** |

**Verdict: HELD** (mean below 3.5; three categories below 3).

## What matches

- Single-story house, shallow corrugated-metal gable roof, front
  porch with double-door entry between flanking rooms, simple
  sliding-lite windows, eyebrow shades on the front-west windows,
  dark creosote palette in code, rusty-brown roof. The coffee mill /
  hoshidana are correctly not forced into this footprint.

## Largest discrepancy

Site/massing response to the steep grade is absent, and the plan
proportions fight the photos. The text is explicit: entrance at
ground level, rear on almost one-story-high stilts. The model sits
on a flat 0.55 m foundation slab all round; the modelled "stilts"
(columns at v=4.8) are inside the wall box and invisible. The
14.6 × 12.8 m near-square body also reads much deeper/shorter than
the long, low house in the front photo, so the gable roof plane
dominates every azimuth and the house identity is weak. If the ML
rectangle really is this house, the sculpt still needs the stilted
rear and a roof/porch treatment that recovers the long-low reading;
if not, the match itself needs re-examination (identity is only
medium-high, 13 m from the NRHP point).

## Regression / detail pass

- Window regularity: windows are regular rectangles, no irregular
  regression; but fenestration is invented regular inference on all
  four sides, with no 1-to-6-lite subdivision, and the genkan side
  door is placed without photo support for that wall.
- Silhouette details: black triangular gaps at both gable ends where
  the roof overhang meets the gable triangle; porch roof is a
  separate shed slab floating over a deck that projects ~1.9 m
  beyond the footprint with steps, more prominent than any porch
  visible in the photos; eyebrow shades are flat slabs.
- Materials: board-and-batten verticals are modelled in light
  "trim" (0.88/0.83/0.72) against the dark creosote wall — in the
  photos the battens are the same dark stained wood, so the model
  will read as cream-striped, the opposite of the documented
  dark-stained vernacular. Foundation accent is near-black, not
  lava-rock/wood.

## Footprint / identity caveats

House only; mill/hoshidana are separate contributing buildings and
are omitted (flagged in README) — the NRHP property as listed is
therefore only partly modelled. ML rectangle, identity medium-high,
anchor unverified. Walls trace the rectangle, but porch/steps extend
beyond it.

## Specific fix instructions (next round)

1. Model the grade: raise the rear (v+) side on visible stilts/post
   foundation ~2.5–3 m with the floor level held, entrance side at
   grade; remove the flat perimeter slab or step it with the slope.
2. Re-check the footprint against the long-low proportions in the
   front photo (other farm buildings were rejected — record why this
   rectangle's depth is right, or rematch); close the gable-end gaps.
3. Recolor battens/porch trim to the dark creosote wood tone; keep
   only true trim light. Add lite subdivision to sliding windows.
4. Tone the porch to the photo evidence (shallow, under the main
   eave if that is what the front photo shows) and keep it within,
   or explicitly flag it beyond, the footprint.

## Re-Judge (independent, stage-5 fix; did not sculpt or fix)

Evidence re-read: Section 7 continuation (digitized Text PDF, not
not-digitized) and Photos PDF (house front, side + water tank, mill);
`render.png`, 4-azimuth re-renders of `candidate.gltf` (= stage-5,
hash-verified) and of `rounds/stage-3.gltf`. Wall color from palette:
dark creosote 0.32/0.26/0.20, roof 0.48/0.42/0.36, accent 0.24/0.18/0.12.

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 2.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.00** |

**Verdict: HELD** (mean < 3.5; openings < 3).

Fixes verified: grade now modelled — visible stilt/post rows
lengthening to the rear (~2.6 m) with bearer/cross-rail, entrance side
at grade, flat perimeter slab gone; gable-end gaps closed; battens/
porch/eave trim dark creosote (cream-striping gone); porch shallowed;
lite bars added. No stage-3 regression in massing/materials, but the
near-square 14.6 x 12.8 m body and dominant gable plane still fight the
long, low house in the front photo — proportions/identity caveat
unchanged (house only; mill/hoshidana omitted, flagged).

Largest remaining discrepancy: openings — fenestration is still invented
regular inference on all sides, and the added lite bars render as
bowtie/X artifacts inside the sliders rather than 1-to-6-lite
subdivision, so windows read broken at judging distance; eyebrow
shades remain oversized flat slabs and the genkan side door lacks photo
support for its wall. Next fix: simplify lite bars to clean verticals
(or drop them), shrink eyebrows to photo scale, and re-examine the
footprint proportions against the front photo before more detail.
