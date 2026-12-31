---
nrhp_ref: '100006348'
name: Honoka'a Hongwanji Buddhist Mission
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-516 Lehua St. and on Honoka'a-Waipi'o Highway .47 mi. west of jct. with
  Lehua St.
gers_id: bbde5033-b3fb-4aa9-abc0-55a6357fca95
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; nomination not digitized; complex (dojo/social hall/cemetery
  not modelled)
lon: -155.47000692857142
lat: 20.07863247142857
eave_height_m: 7.0
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006348
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; nomination not digitized; complex (dojo/social hall/cemetery
    not modelled)
  sculptor_agent: 988907ee-26b9-41c0-8d04-42f4ba09fbb8
  judge_agent: 62c9cfb7-6c25-4d29-9e40-5c6560c1ead3
  fix_agent: 6a80705d-bfcd-45ac-a153-928e3ffb69bd
  rejudge_agent: 97ed4742-afa8-497e-b2c0-94a943a6e554
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.47000692857142
  lat: 20.07863247142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000432fede5086f63c06aedc7372514344092e865140b6f63c0680932022a1434403c6645790b6f63c0ea961de21f143440479e35890b6f63c03263c0481e1434405d0652180a6f63c09377691e1b1434405ab33ade096f63c09c0d43f52014344010e26f20096f63c03ddd2f551f143440432fede5086f63c06aedc73725143440
  bbox:
  - -155.4701582
  - 20.0785388
  - -155.4698362
  - 20.078766
publishable: false
---

# 100006348 - Honoka'a Hongwanji Buddhist Mission

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

NPS Text/Photos PDFs both returned 1,965-byte placeholder PNGs (not digitized). Substitute evidence: Historic Hawaii Foundation summary (Hondo + attached Priest's Residence dedicated 1951; Judo Dojo 1929; Social Hall 1970; Japanese Cemetery off-site; Hawaii International Buddhist style by Charles Kohara; Mughal-style rounded arch, flat-roofed towers, starburst textured glass) and Honoka'a Heritage Center front photo viewed (cream walls, brown base, green roof, raised entry steps, tall narrow tower windows with scalloped trim, circular crest, glass-banded side wing).

## Match decision

Queue-top bbde5033: point-in-footprint, score 90, 498.9 m2 L-shape (main block + east wing). Other candidates are the other campus buildings (a04e7184 14.5x42.1 m long hall north-west, 5d16298b 28.7x11.5 m south, 3282d95c north-east) - complex flagged, only the Hondo/residence footprint modeled; dojo/social hall/cemetery not modeled.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/awning/porch features.
3. Materials/refinement: trim bands, brackets/steps, palette.

## Palette / heights

Eave 7.0 m, total 8.3 m (see sculpt.py docstring for basis).

## Gaps

No nomination Section 7/photos digitized; heights and rear fenestration estimated from one substitute photo; arch is a flat arch panel, starburst glass not modeled.

## Stage 5 (fix round, re-judge pending)

Judge HELD (mean 3.10): identity facade illegible. Root cause found: arch/
door/crest and tower windows were placed on the main wall plane (u=-13.8)
behind the solid tower/arch-panel boxes, so they were occluded. Fixes:
openings moved onto the tower front plane (u=-14.4) and arch-panel front
(u=-14.1); arch (3.4 m wide, 1.0-6.7), narrower door inside it (1.7 m,
1.0-3.7) and crest disc above the arch top (7.15-8.05) separated so each
reads; tall arched tower windows with trim surround on both towers; towers
raised to 8.15 with flat caps and hip ridge raised to 7.6 with less overhang
so towers read flat-roofed and distinct from the green hip; finer wall
panelization (0.8 m) so side windows render as rectangles, not bowtie
fragments; rear fenestration reduced and labelled estimated (no photo
evidence). Wall colour now carries a baseColorFactor with a light texture
so cream renders as cream. Dojo/social hall/cemetery remain unmodelled
(other campus footprints). Quality verdict unchanged pending re-judge.

## Judge reviews

# JUDGE — 100006348 Honoka'a Hongwanji Buddhist Mission

Independent judge (did not sculpt). Agent identity note: independent judge (did not sculpt) — separate critical judge per SKILL.md judge loop; sculptor's README/sculpt.py read for identity/footprint caveats only, geometry not edited. Viewed `render.png` plus an opposite-elevation render from `candidate.gltf` (judge-side flip of `pipeline/render_gltf_png.py` projection, saved outside repo) because the default isometric hides the principal facade.

## Evidence basis

NPS Text and Photos PDFs in `.cache-nrhp-match/nps-hi/` are both 1,965-byte placeholder PNGs (150x90), i.e. not digitized; no Section 7 or VIEW photos to re-read. Judged against substitute evidence recorded in README/sculpt.py (Historic Hawaii Foundation summary + Honoka'a Heritage Center front photo: 1951 hondo, Mughal rounded arch, flat-roofed towers, starburst glass, cream/brown/green, glass-banded wing). That substitute basis caps confidence.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 2.5 |
| Features | 2.5 |
| Materials / colour | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.10** |

Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Verdict: HELD

Below pass bar — ships with honest quality per SKILL.md, fix round required addressing largest discrepancy, then independent re-judge.

## Largest discrepancy

Identity facade is illegible: in the opposite-elevation render the west front reads as two blank tower slabs and a blank raised panel; the Mughal arch, door and circular crest are stacked at the same centre (arch 3.6w/1.0-6.9, door, disc 5.5-6.5) and mutually occlude/clip, and the tall tower windows do not read. The building's defining features are in code but not in the model as seen.

## Footprint / identity

Point-in-footprint, score 90, 498.9 m2 L-shape; modelled rectangles sum to ~498 m2, good plan fit. Complex campus: only hondo/residence footprint modelled, correctly flagged. Anchor unverified.

## Regression + detail pass

Window regularity: FAIL as rendered — side windows are triangular/bowtie fragments, not regular rectangles. Silhouette: towers/arch panel present in massing but arch/crest silhouette detail absent; no spire/finial invented (good). Over-complication: stacked arch+door+disc panels and invented regular rear fenestration add complexity without legibility — simplify to fewer, larger, offset panels.

## Specific fix instructions (next round)

1. Separate arch/door/crest in depth and size so each reads: recessed dark arch opening proud of tower plane, door inside it, crest disc above arch springing, not overlapping panels at one centre.
2. Make tower windows tall, narrow, dark and regular on both towers with light scalloped-trim surround; verify in a front-elevation render, not only isometric.
3. Reduce hip-roof dominance / check pitch against photo: eave 7.0 to ridge 7.45 over a 19x21 m block is near-flat and the green hip swallows the towers (towers 7.9 barely clear it); towers should read flat-roofed and distinct.
4. South/north/east windows render as bowtie/triangular fragments (panelisation clipping) — regularise opening panels so rectangles read as rectangles; do not add invented rear bays without labelling.
5. Keep L-plan/glass-banded east wing and brown base/cream/green palette (strengths); label dojo/social hall/cemetery omission in any ship note.

## Re-Judge (stage-5 candidate, 2026-12-30)

Independent re-judge (did not sculpt or fix this model). NPS Text/Photos
in `.cache-nrhp-match/nps-hi/` re-checked: both 1,965-byte placeholder
PNGs, not digitized — no Section 7/photos; judged against the substitute
evidence in README (Historic Hawaii Foundation + Heritage Center front
photo). Viewed `render.png` plus opposite-elevation render from
`candidate.gltf` (hash-identical to `rounds/stage-5.gltf`), and compared
with stage-3 opposite render for regression.

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 2.5 |
| Features | 3.0 |
| Materials / colour | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.20** |

Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

### Verdict: HELD

Regression vs stage-3: clear improvement, no regression in identity —
arch, crest disc above it, steps and both tower windows now read on the
front (stage-3 front was blank slabs), side windows are regular narrow
rectangles, cream/brown/green palette renders. But the fix is only
partly legible at close range.

Largest remaining discrepancy: the identity openings still render as
tapered/triangular fragments — tower windows are keyhole/tapered brown
shapes rather than tall narrow rectangles with scalloped trim, and a
large cream triangle occludes the left half of the arch/door, so the
Mughal arch reads as a brown shape, not a clean recessed opening with a
door inside it. The green hip roof still dominates and the flat-roofed
towers (thin green caps, barely above the ridge) do not read as distinct
towers. Starburst glass remains unmodelled; dojo/social hall/cemetery
remain unmodelled (correctly flagged). Next fix: regularise arch/door/
tower-window panels to clean rectangles/arch outline proud of the wall
plane, and raise/distinguish the tower caps from the hip.
