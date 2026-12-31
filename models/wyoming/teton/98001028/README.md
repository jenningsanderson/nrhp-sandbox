---
nrhp_ref: '98001028'
name: Double Diamond Dude Ranch Dining Hall
state: wyoming
county: Teton
city: Moose
address: 5 mi. N of Moose, W side of Teton Park Rd. and Cottonwood Cr.
gers_id: 35034e1c-883a-4b8d-a8b0-19933f354421
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
footprint_evidence: REJECTED supplied top candidate 0c26d67c-6bbb-4b9f-971c-7dbd7d1d80e9
  (202.4 m, unnamed 5.1x6.9 m rectangle) and the other small rectangles as dude-ranch
  cabins, not a U-plan dining hall; REASSIGNED to 35034e1c-883a-4b8d-a8b0-19933f354421
  v2 (232.6 m from NRHP point, 93.6 m2, Esri Community Maps + Microsoft ML Buildings,
  height 2.72 m), the largest/most complex footprint at the centre-west of the Climbers'
  Ranch cluster and the only one big enough for the hall; its plus/diamond ML outline
  rotated ~42 deg does not trace the documented U, NRHP point and nomination UTM fall
  ~100-200 m south of the cluster, so identity is provisional
lon: -110.7356145
lat: 43.7041334
eave_height_m: 2.8
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001028.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001028.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001028
sculpt: sculpt.py
anchor:
  lon: -110.7356145
  lat: 43.7041334
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json)
  version: 2
  wkb: 0103000000010000000d0000006725523f14af5bc0a1b0d52f22da45407ef156a714af5bc0d01acddb22da45406cdfed8b15af5bc084b1cfad21da4540788da72f15af5bc09c3b551921da45400188bb7a15af5bc054ebb3b920da4540c0c9dbb614af5bc091099d7c1fda454037cfc76b14af5bc0d8593edc1fda45401f03c30314af5bc03daf1d311fda4540f6589f1713af5bc05b947e6720da45401a2f826b13af5bc01f903af020da4540505ce91013af5bc0add4586721da454061962cdd13af5bc095302eb022da45406725523f14af5bc0a1b0d52f22da4540
  bbox:
  - -110.7356901
  - 43.7040769
  - -110.7355387
  - 43.7041888
publishable: false
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001028 - Double Diamond Dude Ranch Dining Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified d7e6984611764e17002477d4d18790840427e79b1703bcc288f161400d0f6822). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 + continuation sheet read; photos viewed)

Text+Photos fetched cache-first to the shared Wyoming NPS cache 2026-12-31 (sequential, paced; no 429). Section 7 read, photos viewed (exteriors to NW/SE/NE/SW, interiors). One-storey saddle-notched log dining hall (ca. 1945) on concrete piers, dark-brown stain, deep teal-green 6-in butt-joint trim, quarter-pole chinking; U-shaped footprint opening south, short gabled mudroom/entry centred in the west elevation of the west wing; intersecting gable roof in rolled roofing, exposed log purlins, eave braces; large exterior fieldstone fireplace over a wide cut-limestone base, chimney sharply offset west on the north elevation. North: small four-light window east of chimney, large 2-by-2 sash near east wing. East: 4-by-4-by-4 and 6-by-6 sashes split by protruding bearing-wall log ends. South of east wing: plank door under the 3.5-ft gable extension with 1995 deck; 2-by-2 sashes south of both wings; mudroom flanked by 2-by-2 sashes.

## Match decision / footprintProblem evidence

Scrutinised as instructed and NOT forced: no candidate is named, all five sit 202-251 m north of the NRHP point in the Climbers' Ranch cluster, and the nomination UTM also falls south of that cluster. The supplied top candidate and its twin 5.1x6.9 m rectangles are cabins. The reassigned 35034e1c is the only footprint of dining-hall size/complexity, but its ML outline is a plus/diamond, not the documented U, so the model builds the documented U inside its envelope and identity stays provisional. footprintProblem: `unsure-match`. Anchor is the reassigned footprint's ring vertex-mean, unverified. A judge/coordinator with imagery should confirm or replace this GERS before publishing.

## Stages

1 Massing: concrete piers, U of log wings (north bar + east/west wings, courtyard open south-east in plan), intersecting low-pitch gables, gabled west mudroom, massive stone chimney at the north-west junction. 2 Openings/features: teal-trimmed multi-light sashes per elevation, south doors + deck, mudroom door/flanking sashes, courtyard faces. 3 Materials: log coursing, protruding corner and bearing-wall log ends, purlin ends and eave braces, chimney stone courses, teal eave trim. Render (courtyard/south view) viewed: U massing, intersecting gables, chimney and teal trim read against the photos. 4 Judge gate: mean 2.60 held (see JUDGE.md). 5 Fix (judge 2.60, unsure-match): identity stays provisional — no GERS/footprint change and no invented footprint, imagery confirmation still required before any pass. Chimney enlarged to dominant fieldstone mass (2.2 m wide, stone courses/joints, wide limestone base, cap to 5.9 m) offset west on north; wings widened/courtyard narrowed within the same envelope and wing roofs run into the bar roof closing the junction, courtyard back wall solid with ground plane; teal confined to 6-in opening trim/jambs (dark plank doors, dark glass, multi-light grids), teal wall stripe removed, chinking darkened to relief tone, mudroom door/steps/teal jambs legible.

## Palette / heights

Dark-brown logs, dark rolled roofing, deep teal-green trim/glass accent, pale stone chimney/foundation. Heights estimated from photos: eave 2.8 m, ridge 4.6 m, chimney 5.9 m; Overture ML height 2.72 m supports the eave.

## Gaps / unmodelled complex members

Single-building listing; surrounding cabins are not contributing and unmodelled. Cardinal elevation labels in the nomination are loose against the ~42-degree-rotated outline; the U is oriented to the outline axis. Identity provisional as above -- the main gap. No Mapillary used.

## Judge reviews

# 98001028 — Double Diamond Dude Ranch Dining Hall — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 and photos in the Wyoming NPS cache, and compared
`render.png` (courtyard/south view) against them.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`d7e6984611764e17002477d4d18790840427e79b1703bcc288f161400d0f6822`, both).
footprintProblem: `unsure-match` — identity provisional: reassigned largest/
complex candidate `35034e1c-883a-4b8d-a8b0-19933f354421`, whose plus/diamond ML
outline does not trace the documented U-plan. **A provisional match cannot
pass on component quality alone, regardless of scores.**

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 2.5 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.60** |

**Verdict: FAIL / HELD — provisional identity and below pass bar (mean ≥3.5,
no category <3, footprint ≥3); ship with quality noted, confirm or replace
the GERS with imagery before any pass, iterate (stage 5+).**

## Evidence / largest fixes

1. **Identity first (largest fix).** No candidate is named, all sit
   202–251 m from the NRHP point, and the modelled U is built inside an ML
   envelope that is not a U. Until imagery confirms this footprint is the
   dining hall, footprint fit stays 2.0 and the model cannot pass.
2. **Chimney undersized.** Section 7/photos: large exterior fieldstone
   fireplace over a wide cut-limestone base, a dominant element sharply offset
   west on the north elevation. The render shows a small pale block behind the
   ridge. Enlarge, texture as fieldstone courses, and re-render north.
3. **U massing reads stubby and broken.** Photos show longer low-pitch wings
   around the south-opening courtyard with intersecting gables; the render's
   wings are short, the courtyard back shows a floating brown panel/gap, and
   the west mudroom is not legible from this view. Lengthen wings within the
   envelope, close the courtyard roof junction, re-render west/north.
4. **Teal trim misapplied.** Documented deep teal-green is 6-in butt-joint
   trim around multi-light windows/doors; the render draws it as a horizontal
   stripe across the log walls and a solid teal door. Move teal to opening
   trim only; keep dark-brown log coursing, which reads correctly.

---

## Independent Stage-5 Re-judge (2026-12-31)

Independent critical judge (did not sculpt). Read `SKILL.md`, README, prior
JUDGE, NPS cache text/photos, and `render.png` (courtyard/south). Verified
`candidate.gltf` == `rounds/stage-5.gltf` (sha256
`c30feb7ff6eb3eb7e3a9025378018006402c22c5d43d73e4dc53bd2aaf0c92d1`).
footprintProblem: `unsure-match` — identity provisional, reassigned
`35034e1c-883a-4b8d-a8b0-19933f354421` plus/diamond ML outline does not trace
the documented U. **Provisional gate: cannot PASS regardless of scores.**

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.70** |

**Verdict: HELD (provisional) — identity unconfirmed and below pass bar
(mean ≥3.5, no category <3, footprint ≥3); confirm/replace GERS with imagery
before any pass; ship with quality noted.**

Regression/detail: teal wall stripe correctly removed (teal now opening trim),
courtyard junction closed and dark door/deck read — no regression. But wings
still read short/stubby against the long low wings in photos, gable triangles
are blank dark planes, the courtyard is a pale flat panel, and the enlarged
chimney still shows only as a dark block with pale cap behind the ridge, not
the dominant exterior fieldstone fireplace on a wide limestone base offset
west on the north elevation. West mudroom not legible from this view;
re-render north/west. Identity remains the largest fix.
