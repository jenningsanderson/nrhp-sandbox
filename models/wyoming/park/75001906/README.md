---
nrhp_ref: '75001906'
name: Buffalo Bill Boyhood Home
state: wyoming
county: Park
city: Cody
address: 720 Sheridan Ave.
gers_id: 3788933c-9db5-4bff-8f87-6ae787db8426
status: held
footprint_problem: too-big
lon: -109.0743854
lat: 44.5196509
eave_height_m: 4.6
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001906
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; placement provisional: house inset inferred inside
    1186m2 Buffalo Bill Center complex outline, no citable garden pin'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.0743854
  lat: 44.5196509
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (local extract overture-wy-00039.json)
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000001b00000077402322c6445bc0d87e32c687424640b82c150ac7445bc0143bbfcd87424640b85a272ec7445bc0f51263997e424640ee8dc646c5445bc07e9a498a7e424640e36cdf48c5445bc0e31d3b037e424640d1634adac3445bc0546353f87d424640efc110dec3445bc0c061fdfa7c424640cd0b0b49c1445bc0cc6bdbe67c424640790db045c1445bc00d41c4bc7d424640fd0571d4c0445bc0ba4269b97d424640a9f00cbfc0445bc0edcdb9258342464045d2133bbf445bc0349424198342464027744d37bf445bc039db920b844246407b8fe9bfbd445bc01661d4ff8342464034b275babd445bc05df3f45b8542464092e2885abf445bc0152d8a6885424640e0c4eb55bf445bc0a98a04ae864246401a78a4b0c1445bc008c14fc186424640fc19deacc1445bc049c44abb87424640ae8d6786c3445bc02c7d8dc987424640cceb2d8ac3445bc050b5ccd8864246400def2884c4445bc08b7159e086424640ef906280c4445bc03dba6ccf87424640300a270ec5445bc026789ed387424640cbceec04c5445bc00d44053d8a4246407d451218c6445bc0ddbf68458a42464077402322c6445bc0d87e32c687424640
  bbox:
  - -109.074657
  - 44.5194367
  - -109.0740801
  - 44.5198447
publishable: false
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; placement provisional: house inset inferred inside 1186m2 Buffalo
  Bill Center complex outline, no citable garden pin'
---

# 75001906 - Buffalo Bill Boyhood Home

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3,
sha256 76923bb05a93c8dd4fb5348018bdd52e663de39da77925d8db179866bd9cb2f2). Rendered with `pipeline/manual/render_fit.py`
(`render.png`, east front, matching 1971 photo view west view) and visually compared with the nomination
photos; texture carries the wall colour (no near-white texture wash).
No generic generator, no photo textures, no Mapillary. Index/county
README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**,
publishable false. Nomination Text+Photos fetched cache-first sequentially
from NPS pdfhost (200s, no 429) to the shared Wyoming NPS cache.

## Evidence (nomination Section 7 read; photos viewed)

1841 Isaac Cody house from LeClaire, Iowa, moved to Cody 1933 and repeatedly since; two-story frame, two rooms up/down, rectangular about 25 ft long x 18 ft wide x 20 ft high at gable peak, shingled roof, blue paint trimmed in white, lean-to kitchen not moved, white picket-fence yard south of the Buffalo Bill Historical Center. Photo (1971, view directly west): east front centre door, two windows up and two down, chimneys near both gable ends, picket fence and sign.

## Match decision / footprintProblem evidence

Top candidate 3788933c-9db5-4bff-8f87-6ae787db8426 v2 (score 20.2, 19.8 m, 1186.2 m2, height 5.21 m) is Buffalo Bill Center complex mass, not the 42 m2 house. Searching the local Overture extract overture-wy-00039.json around 720 Sheridan found no separate house footprint; the Center of the West states the house was moved in 2004 into its Cashman Greever Garden inside the Center grounds, so it is merged into the complex footprint. footprintProblem: `too-big` (single value). Model is the documented 7.6 x 5.5 x 6.1 m house on the eastern/garden side of the merged outline, front east; exact garden inset is inferred, not surveyed. Anchor is the footprint ring vertex-mean, unverified; never
the NRHP point.

## Stages

1 Massing: two-story frame block at documented size, steep shingled gable (ridge N-S), two chimneys. 2 Openings/features: east centre door, 2-up/2-down windows east and west, gable-end windows (inferred), steps, white picket fence with gate gap. 3 Materials: white corner boards/eave/foundation bands, sills, door head trim; clapboard texture carries the blue wall colour (no near-white wash), trim whitened.

## Palette / heights

Blue painted clapboard, white trim/fence, grey-brown shingles, dark sash. Eave 4.6 m photo-estimated, ridge 6.1 m = documented 20 ft.

## Gaps

Exact position/orientation within Greever Garden unverified; west/gable fenestration inferred (only east front photographed); interior, sign lettering, flagpole and garden planting not modelled. No Mapillary needed.

## Stage 5 — fix round (2026-12-30, pending-rejudge)

Judge stage 3: mean 3.40 HELD (footprint fit 2.0), footprintProblem
`too-big` (single value, unchanged). Stage 5 (`rounds/stage-5.gltf`
== `candidate.gltf`, sha256
1e2263195c70e641b31d2bb234f079385544463aa00323a51668cdd51afad241;
stages 1-3 unchanged, hash-verified; `render.png` east front
re-rendered and viewed): blue lightened, chimneys masonry tone with
trim caps and dark flues, invented west/gable fenestration
de-emphasised (west one centred window per floor, gable ends one
small attic window, lower gable windows dropped). Garden placement
pin attempted and NOT made: Buffalo Bill Center of the West
(https://centerofthewest.org/explore/buffalo-bill/research/boyhood-home/)
confirms the Cashman Greever Garden, just outside the Buffalo Bill
Museum, moved there in 2004, but publishes no garden plan or
coordinates, and no separate house footprint exists in the
overture-wy-00039 extract; placement stays provisional inside the
merged Center outline, HELD/pending-rejudge. Sign not modelled
(current form undocumented). Anchor unchanged (merged footprint ring
vertex-mean, unverified).

## Judge reviews

# JUDGE — 75001906 Buffalo Bill Boyhood Home

Independent judge (did not sculpt this model), stage 3, very critical pass.
Evidence checked: README nomination Section 7 summary + 1971 photo
description, `sculpt.py`, `render.png` (east front). No Overpass used.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything
rule: HELD means below the bar / iterate and ship honestly labelled, not
withheld. A provisional placement is not passed.

Hash verified: `candidate.gltf` = `rounds/stage-3.gltf`, sha256
`76923bb05a93c8dd4fb5348018bdd52e663de39da77925d8db179866bd9cb2f2`,
matching README.

## Evidence

1841 Isaac Cody house, moved repeatedly, now (since 2004) in the Buffalo
Bill Center of the West's Cashman Greever Garden: two-story frame, about
25 x 18 ft, 20 ft to gable peak, shingled roof, blue paint trimmed white,
lean-to kitchen not moved. 1971 photo (view west): east front centre door,
two windows up / two down, chimneys near both gable ends, white picket
fence and sign.

## Identity / footprintProblem

Identity of the resource is firm, but its modelled position is
PROVISIONAL. `footprintProblem: too-big` is correct and honestly recorded:
GERS `3788933c-9db5-4bff-8f87-6ae787db8426` v2 is the 1,186.2 m2 Buffalo
Bill Center complex mass, not the ~42 m2 house, and no separate house
footprint exists in the local Overture extract. The documented-size
7.6 x 5.5 m house is placed on the eastern/garden side of that merged
outline with front east; the exact garden inset and orientation are
inferred, not surveyed, and the anchor is the merged footprint's ring
vertex-mean (unverified, correctly never the NRHP point). Correctly not
stretched to fill the complex — but an invented inset inside a complex
outline cannot score as a footprint fit, and a provisional placement
cannot pass.

## Scores (0-5)

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 4.0 |
| Footprint fit | 2.0 |
| **Mean** | **3.40** |

**Verdict: HELD** (mean < 3.5, footprint fit < 3, provisional placement).

Form itself is the strongest of this batch: render matches the 1971 east
front well — centre door, 2-up/2-down sash, twin gable-end chimneys, steep
shingle gable, blue clapboard with white corner/eave trim, picket fence
with gate gap. Deductions: west and gable-end fenestration is mirrored/
invented from the single photographed elevation; blue reads dark navy;
chimneys are plain dark blocks; sign/flagpole/garden context absent.

## Largest remaining discrepancy

Placement, not form: the house floats at an inferred inset inside the
merged Center-complex outline, so on the map it will sit wherever the
guess put it within the Greever Garden rather than where the house
actually stands, with east-front orientation assumed from the 1971
pre-move photograph rather than the current garden siting.

## Specific fixes for next round

1. Pin the actual garden position/orientation from a citable source
   (Center of the West garden plan, current aerial/Mapillary imagery with
   attribution, or surveyed coordinates) and record it; until then keep
   HELD/provisional labelling.
2. Evidence or explicitly de-emphasise the invented west/gable-end
   windows instead of mirroring the east front.
3. Lighten blue toward the documented paint, give chimneys masonry tone/
   caps, and add the sign if its current form is documented.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/fix), 2026-12-30. Evidence: stage-3
judge above (3.40 HELD), README nomination Section 7 summary/1971 photo
description and stage-5 fix note, `sculpt.py`, east-front `render.png`
viewed. No Overpass used. Candidate == `rounds/stage-5.gltf` verified by
sha256 `1e2263195c70e641b31d2bb234f079385544463aa00323a51668cdd51afad241`
(both files); glTF extras: `held: true, stage: 5,
footprintProblem: too-big, status: pending-rejudge`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything: HELD = below bar / iterate, shipped honestly labelled,
not withheld; a provisional placement is not passed.

Identity: resource identity firm (1841 Isaac Cody house, documented
25 x 18 ft, 20 ft to peak, blue/white, now in the Cashman Greever Garden
since 2004), but modelled position PROVISIONAL. footprintProblem:
`too-big` (single value, unchanged, correct) — GERS
`3788933c-9db5-4bff-8f87-6ae787db8426` v2 is the 1,186.2 m2 Buffalo Bill
Center complex mass, not the ~42 m2 house; no separate house footprint
exists in the extract and the Center publishes no garden plan/coordinates,
so the stage-5 pin was attempted and honestly not made. The documented-
size house sits at an inferred inset with east front assumed from the
1971 pre-move photo; anchor is the merged ring vertex-mean, unverified.

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 4.0 | 3.5 | 3.5 | 3.5 | 2.0 | 3.30 | **HELD** |

Form remains the strength: centre door, 2-up/2-down sash, twin gable-end
chimneys now masonry-toned with trim caps/dark flues, steep shingle
gable, picket fence with gate gap all match the 1971 east front.
Invented west/gable fenestration de-emphasised per fix note (not visible
in this view; credited in code, not render).

## Largest remaining discrepancy

Placement, unchanged from stage 3: the house floats at a guessed inset
inside the merged Center outline, so on the map it sits wherever the
guess put it in the Greever Garden, with orientation assumed, not where
it verifiably stands. That keeps footprint fit at 2.0 and the verdict
HELD however good the form is. Secondarily, the "lightened" blue still
renders dark slate-navy and the white trim reads grey, hence materials
3.5 rather than stage 3's generous 4.0 — a scoring correction, not a
geometry regression.

## Regression check

No regression: east-front composition, fence, chimneys and massing
retained or improved; de-emphasised invented fenestration is the right
call. Sign still absent (current form undocumented — correctly not
invented). Next: pin garden position/orientation from a citable source
(garden plan, current aerial/Mapillary with attribution, surveyed
coords) before any PASS; lighten blue/whiten trim in render.
