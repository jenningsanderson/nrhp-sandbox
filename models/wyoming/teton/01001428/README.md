---
nrhp_ref: 01001428
name: Flat Creek Ranch
state: wyoming
county: Teton
city: Jackson
address: Approx. 12 mi. E and N
gers_id: f78793d1-4d95-4179-b9f3-dbf98758e9d2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: 'No named candidate (all scores <=0.5, 52-204 m from NRHP point
  inside the ranch polygon). Five unnamed candidates assigned by position/form only,
  identities provisional: f78793d1-4d95-4179-b9f3-dbf98758e9d2 v1 west-row north T-cabin
  (Cabin A/B type; anchor), edfe203d-8f10-4307-a112-c7bcc517399b v1 large west/southwest
  footprint = Lodge across the creek, 3e521c5a-8c62-45bc-9ad9-caa8da6b30c6 / 2e25e532-a04f-462c-96bd-a2512fe47ba0
  / 18f2122e-109a-4ae9-aed6-a673ed07f25a east-of-road cabins (F/D/E types). Outlines
  oversize/ML-simplified; buildings modelled at documented sizes at footprint centres
  (offsets in sculpt.py). Bath house, one west-row cabin, one further cabin and the
  distant red barn have no assignable footprint and are unmodelled — partial complex,
  hence one-of-several.'
lon: -110.5439607
lat: 43.52753
eave_height_m: 2.9
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001428.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001428.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001428
sculpt: sculpt.py
anchor:
  lon: -110.5439607
  lat: 43.52753
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 01030000000100000009000000a1f9f774d0a25bc08580d7c287c34540adbeba2ad0a25bc0c7ffd3c386c34540dcf70379d1a25bc0eb6525f785c34540e2a0ce26d1a25bc092f249dd84c34540dd706946d0a25bc0ebaddc6685c345400d6bcfd1cfa25bc05d0d9aa784c345400d4059e7cea25bc0c8050c3785c345408ad1cec4cfa25bc0850a0e2f88c34540a1f9f774d0a25bc08580d7c287c34540
  bbox:
  - -110.5440352
  - 43.5274858
  - -110.5438784
  - 43.5275935
publishable: false
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 2.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
additional_gers_ids:
- 2e25e532-a04f-462c-96bd-a2512fe47ba0
- 18f2122e-109a-4ae9-aed6-a673ed07f25a
- edfe203d-8f10-4307-a112-c7bcc517399b
- 3e521c5a-8c62-45bc-9ad9-caa8da6b30c6
gers_ids:
- f78793d1-4d95-4179-b9f3-dbf98758e9d2
- 2e25e532-a04f-462c-96bd-a2512fe47ba0
- 18f2122e-109a-4ae9-aed6-a673ed07f25a
- edfe203d-8f10-4307-a112-c7bcc517399b
- 3e521c5a-8c62-45bc-9ad9-caa8da6b30c6
---

# 01001428 - Flat Creek Ranch

Bespoke sculpting script `sculpt.py` (no arguments; writes `candidate.gltf`, copied byte-identical to `rounds/stage-5.gltf`; stages 1-3 preserved in `rounds/`). Rendered with `pipeline/manual/render_fit.py` and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/JUDGE are the coordinator's; not touched by the stage-5 fixer. Status: **pending-rejudge** (stage-3 held), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos cache-first 2026-12-31 (200, paced); Section 7 Features 1-13 read, photos viewed (cabins 1/2/3/5 rows, barn 13, Cal's Cabin SE front). 1923-24 Charles Fox log ranch, nine contributing: Cabins A-F, bath house, U-plan Lodge (65ft south elevation x 31ft east, stone chimney, south porch on log posts, paired ten-light windows), red board-and-batten barn one-third mile south. All log except barn; saddle-notched flattened crowns, asphalt-shingle gables with 5-7 exposed log purlins, six-light horizontally sliding windows, eight-light French doors, log-post porches/decks, stone/treated-wood foundations, cement chinking. PARTIAL: 5 of 9 contributing modelled (see match).

## Match decision / footprintProblem

No named candidate (all scores <=0.5, 52-204 m from NRHP point inside the ranch polygon). Five unnamed candidates assigned by position/form only, identities provisional: f78793d1-4d95-4179-b9f3-dbf98758e9d2 v1 west-row north T-cabin (Cabin A/B type; anchor), edfe203d-8f10-4307-a112-c7bcc517399b v1 large west/southwest footprint = Lodge across the creek, 3e521c5a-8c62-45bc-9ad9-caa8da6b30c6 / 2e25e532-a04f-462c-96bd-a2512fe47ba0 / 18f2122e-109a-4ae9-aed6-a673ed07f25a east-of-road cabins (F/D/E types). Outlines oversize/ML-simplified; buildings modelled at documented sizes at footprint centres (offsets in sculpt.py). Bath house, one west-row cabin, one further cabin and the distant red barn have no assignable footprint and are unmodelled — partial complex, hence one-of-several.

footprint_problem: `one-of-several` (single value). Anchor is the footprint ring vertex-mean, unverified, never the NRHP point.

## Stages

1 Massing: T-cabin A with bath wing, U-lodge (south bar, east wing with porch, west arm), east cabins D (false-front), E, F with south wing — all at documented sizes/offsets. 2 Openings/features: French doors, six-light sliding windows, lodge stone chimney, gable purlin ends. 3 Materials: log courses, foundation bands, deck rails; clapboard texture carries dark log colour. Render SE elevated viewed: five log buildings spread across the ranch cluster as in site photos (spread is geographic, ~230 m).

## Palette / heights

Dark weathered logs, dark asphalt-shingle roofs, stone chimney/foundations. Cabin eaves 2.7-2.9 m, ridges 4.3-5.0 m, lodge chimney 6.1 m, estimated from photos/text.

## Gaps / unmodelled complex members

PARTIAL: bath house, one west cabin, one cabin and red barn (1/3 mi south) unmodelled; cabin identities provisional by position/form; non-contributing outhouse/pump house/caretaker/maintenance unmodelled.

## Stage 5 fix (pending re-judge; partial retained)

Stage-3 independent judge: mean 2.1, HELD, partial complex 5/9 (massing 2.5, openings 1.5, features 2.0, materials 2.5, footprint 2.0). The missing bath house, two cabins and red barn still have no assignable footprint and were NOT invented, so the partial verdict is retained honestly. Stage 5 makes the modelled component legible: lodge 65 ft south elevation in four log-crown-divided sections with the Section 7 window pattern, 11 ft south porch roof on log posts with rail at the east segment, paired ten-light east windows flanking the entrance, courtyard entrances/sliders, board-and-batten west arm, and stone chimney bisecting the east-wing north ridge; cabins gain saddle-notch crowns, exposed purlin ends in both gables, log-post porches/decks/rails, French doors and six-light sliders, Cabin D stepped false-front gables with two entrances. Per-building close renders supplied for re-judge: `render-lodge.png`, `render-cabin-a.png`, `render-cabin-d.png`, `render-cabins-e-f.png` (triangle-filtered close views of the same candidate), plus overview `render.png`. Identities remain provisional by position/form. `candidate.gltf` == `rounds/stage-5.gltf`. FOOTPRINTS/anchor unchanged; JUDGE.md and county index untouched by the fixer.

## Judge reviews

# 01001428 — Flat Creek Ranch — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 (Features 1–13) and photos in the Wyoming NPS cache, and
compared `render.png` against them. footprintProblem: `one-of-several`.
**Partial complex (5 of 9 contributing modelled) — cannot pass on the
modelled component alone.**

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`c60688a1179108bd5111c1b91b0478610a18715721c09115c90ded69e42eb5e5`, both).

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 2.5 |
| Openings / bays | 1.5 |
| Features | 2.0 |
| Materials / color | 2.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.10** |

**Verdict: FAIL — partial complex and below pass bar (mean ≥3.5, no category
<3, footprint ≥3); ship with quality noted, iterate (stage 5+).**

## Largest fixes

1. **Complete or honestly bound the complex (largest).** Bath house, one
   west-row cabin, one further cabin, and the red board-and-batten barn
   (Feature 13, a signature red building ⅓ mi south) are missing; 5/9 cannot
   pass. Add the missing contributing buildings or keep the partial verdict
   until footprints are assignable — do not pass on the five present.
2. **Render is unverifiable at this scale.** The ~230 m spread renders five
   specks; French doors, six-light sliding windows, porches/decks, exposed
   purlins, and the lodge's paired ten-light windows/stone chimney cannot be
   checked against photos. Provide per-building close renders (lodge south/
   east, Cabin A/B, D false front, E/F) for the next judge round.
3. **Identities are provisional.** No named candidates; five unnamed,
   oversize/ML-simplified outlines assigned by position/form only, modelled
   inset at documented sizes. Verify each assignment (west-row T-cabin vs
   Cabin A/B, lodge across creek, east D/E/F) before raising footprint fit.
4. **Lodge identity needs legibility:** U-plan reads in plan, but the 65 ft
   south elevation's four sections, 11 ft porch roof on log posts, courtyard
   entrances, board-and-batten west arm, and stone chimney bisecting the
   north gable ridge must be visible, not a dark U blob. Cabins likewise need
   saddle-notched crowns, asphalt gables with 5–7 purlin ends, and log-post
   porches at readable scale; uniform dark-brown is not yet log/chinking/
   foundation differentiation.

---

# Independent Stage-5 Re-judge — 2026-12-31

Independent critical judge (did not sculpt/fix). Read `SKILL.md`, README,
prior JUDGE, nomination text/photos in Wyoming NPS cache, and renders
(overview, lodge, Cabin A, Cabin D, Cabins E/F).
footprintProblem: `one-of-several`. **Partial complex: 5 of 9 contributing
modelled (bath house, two cabins, red barn missing); not explicitly labelled
principal — cannot pass on the modelled component alone.**
Verified `candidate.gltf` == `rounds/stage-5.gltf`
(sha256 `6ebe2bb183aba68fdbaa7fec82c274c3b38d5024e8e7250831b52ac4a2ebcc8c`, both).

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 2.5 |
| Features | 2.5 |
| Materials / color | 2.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.50** |

**Verdict: HELD — partial 5/9 and below pass bar (mean ≥3.5, no category <3,
footprint ≥3); ship with quality noted, iterate.**

Largest discrepancies: (1) partial retained — missing members have no
assignable footprint and were rightly not invented, but that caps the verdict;
(2) detail regressions in close renders — exposed purlin ends float as detached
sticks above Cabin D/lodge roofs, Cabin A render shows blank walls with no
legible French doors/sliders, Cabins E/F render is still tiny/unverifiable;
(3) lodge east wing wall is largely blank, porch roof merges into the main
roof slab, stone chimney reads pale boxy; (4) identities remain provisional by
position/form on oversize ML outlines, so footprint fit stays 2.0. Uniform
dark-brown log colour with little chinking/foundation differentiation.
