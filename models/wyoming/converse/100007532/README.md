---
nrhp_ref: '100007532'
name: Old Douglas Armory
state: wyoming
county: Converse
city: Douglas
address: 400 West Center St.
gers_id: 11e66aab-85a8-4703-9a24-e7178a205652
status: held
held_reason: 'below judge pass bar (mean 1.9, verdict HELD); ships with quality noted,
  iteration continues; provisional: nomination not digitized, no photo/Mapillary;
  neutral footprint extrusion placeholder, form unknown'
lon: -105.3892823
lat: 42.7589936
eave_height_m: 5.94
total_height_m: 5.94
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007532.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007532.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007532
quality:
  verdict: HELD
  score: 1.9
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 1.5
  - 1.5
  - 2.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 1.9, verdict HELD); ships with quality
    noted, iteration continues; provisional: nomination not digitized, no photo/Mapillary;
    neutral footprint extrusion placeholder, form unknown'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.3892823
  lat: 42.7589936
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000847c75fae6585ac0bec6890a30614540cd0f1258ef585ac089d3a46f2d61454063d8bc05ed585ac0d318085d1d6145401a4520a8e4585ac09ccbc3f81f614540847c75fae6585ac0bec6890a30614540
publishable: false
---

# 100007532 - Old Douglas Armory

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD (stage 3) — stage 5 PENDING-REJUDGE**.

## Evidence

SUBSTITUTE / NOT-DIGITIZED: NPS nomination Text+Photos PDFs not digitized (pdfhost and GetAsset both return placeholder PNG, checked 2026-12-30); Mapillary search around footprint returned 0 images (pano and all); no Wikimedia Commons exterior found. Substitute facts: WPA-built National Guard armory (Living New Deal), Depression Era Federal Projects in Wyoming MPS, listed 28 Mar 2022, 400 West Center St, on Wyoming State Fairgrounds (old Armory Building next to Gate 3, still in use). No Section 7 or nomination photos available - form/openings/materials are provisional armory-typology assumptions, explicitly unverified.

## Match decision

Accepted top candidate: point-in-footprint, score 90, 2377.9 m2 rotated rectangle 42.7x55.4 m, Overture height 5.94 m. **footprintProblem: identity by point+address only; no name on footprint and no nomination to confirm plan/roof/openings; anchor unverified. Provisional model, not evidence-verified.**

## Stages

1. Massing/roof form rooted in the Overture footprint.
2. Openings/features per evidence above.
3. Materials/refinement (trim, bands, parapet/coping, surface courses).
   Candidate was stage 3 (HELD); see Stage 5 below.

## Palette / heights

PROVISIONAL: neutral extrusion to Overture ML height 5.94 m only (stage 5); roof/openings/materials unknown. NPS Text/Photos not digitized.

## Gaps

MAJOR: nomination not digitized - roof form, materials, openings, entry position, heights all assumed from WPA armory typology + footprint + Overture height; needs re-sculpt when nomination/photos obtained. Interior Defense.gov 2009 photo (Fred W. Baker III, public domain, Commons) confirms armory use only.

## Stage 5 fix round (HELD stage-3 mean 1.8, PENDING-REJUDGE)
Evidence re-seek 2026-12-30: NPS Text/Photos pdfhost still placeholder PNG (Content-Type image/png, sequential HEAD checks, no 429); Mapillary panorama search 600 m around footprint returned 0 (cache 100007532-mapillary-stage5.json; CC BY-SA attribution would apply, none used); web search found only listing notices + Living New Deal WPA note, no exterior photo/description. Per judge, form detail NOT iterated: stage-3 invented shallow gable, brick texture, 8-bay windows, doors, gable window, pilasters, parapet block, cornice/base bands and flagpole all REMOVED. Stage 5 is a neutral-material footprint extrusion to Overture ML height 5.94 m with flat cap (roof unknown — least assertion), no openings/features. footprintProblem: unsure-match, provisional flag explicit; FOOTPRINTS unchanged. Regression check: simplification only, no unevidenced complexity remains. Needs nomination (SHPO/archives) or dated exterior imagery before any re-sculpt. Candidate = stage 5 = rounds/stage-5.gltf (hash-identical, verified fresh no-arg run).

## Judge reviews

# 100007532 Old Douglas Armory — Stage 3 Judge

Independent judge (not the sculptor), critical review against README, render.png, sculpt.py, and the labelled substitute evidence in the cache. NPS nomination Text/Photos are not digitized; no Section 7 or nomination photos were available. `candidate.gltf` verified byte-identical to `rounds/stage-3.gltf` (sha256 10a34702ab84dac43a5471542dab431c3f97d480536d7e58be1b62845354bf22).

## Evidence summary
Substitute evidence only: WPA-built National Guard armory, Depression Era Federal Projects in Wyoming MPS, listed 2022, 400 West Center St, Wyoming State Fairgrounds old Armory by Gate 3, still in use. Footprint is a point-in-footprint rotated rectangle 42.7 x 55.4 m with Overture height 5.94 m, no name on footprint. Roof form, materials, openings, entry position, and heights are explicitly provisional armory-typology assumptions; Mapillary returned no images and no Commons exterior was found.

Identity flag: provisional
footprintProblem: unsure-match

| Category | Score |
|---|---:|
| Massing | 2.0 |
| Openings | 1.5 |
| Features | 1.5 |
| Materials | 1.5 |
| Footprint | 2.5 |
| Mean | 1.8 |

Verdict: HELD

Pass-bar assessment: fails all three — mean 1.8 < 3.5, every category < 3, footprint 2.5 < 3. Provisional identity and inferred form must not pass. Ship only as a clearly labelled provisional placeholder with honest quality noted.

## Largest discrepancy
The entire architectural form is inferred: a shallow-gabled brick drill hall with regular tall windows, north parapet block, pilasters, and flagpole is asserted without nomination text, photos, or street imagery. None of roof form, brick material, entry hierarchy, or opening rhythm is evidence-verified, so the model cannot be judged a representation of this armory beyond its footprint rectangle.

## Other discrepancies
- Eave 5.2 m / ridge 7.4 m are assumed around the Overture ML height, not measured; a 42.7 m-wide gable of this pitch may be wholly wrong (flat, barrel, monitor, or headhouse forms are all possible for armories).
- North/south doors, gable window, eight-bay side windows, cornice/base bands, pilasters, and flagpole are typology inventions.
- The large rectangle may include additions or merged fairgrounds structures; point-in-footprint plus address does not confirm plan composition.

## Fixes
1. Obtain nomination (SHPO/Wyoming archives) or dated exterior imagery of the Gate 3 armory; do not iterate form details until evidence exists.
2. Verify footprint composition (single hall vs additions/headhouse) and anchor against imagery.
3. Re-sculpt roof, entries, openings, and materials from that evidence and re-judge; until then keep provisional labelling prominent.

## Re-judge (stage 5)

Independent critical re-judge (not sculptor/fixer) against README, render.png, sculpt.py, and the labelled substitute evidence in the cache (NPS Text/Photos not digitized; stage-5 Mapillary recheck 600 m returned 0 images; no exterior photo/description found). `candidate.gltf` verified md5-identical to `rounds/stage-5.gltf` (c7f9e3d6ac58b750f3089e95c72eda1a). Render and sculpt.py agree: a neutral-material footprint extrusion to Overture ML height 5.94 m with flat cap, no openings, no features (`openings()`/`details()` are empty).

Identity flag: provisional
footprintProblem: unsure-match

| Category | Score |
|---|---:|
| Massing | 2.0 |
| Openings | 1.5 |
| Features | 1.5 |
| Materials | 2.0 |
| Footprint | 2.5 |
| Mean | 1.9 |

Verdict: HELD

Pass-bar assessment: fails all three — mean 1.9 < 3.5, every category < 3, Footprint 2.5 < 3. A provisional, inferred model with no nomination evidence must not pass. Ship only as a clearly labelled provisional placeholder with honest quality noted.

## Largest remaining discrepancy

The entire architectural form remains unknown: roof form (flat cap is the least-assertion choice, not an evidenced one), materials, openings, entry position, and true height are all unverified because the nomination is not digitized and no exterior imagery was found. The model now honestly asserts nothing beyond the footprint rectangle and ML height, but for that same reason it is not yet a representation of this armory beyond its plan outline. The large 42.7 x 55.4 m rectangle may also include additions or merged fairgrounds structures; point-in-footprint plus address does not confirm plan composition, and the anchor is unverified.

Improved vs stage 3 epistemically (mean 1.8 → 1.9, the small rise reflecting only that neutral material no longer falsely claims brick); as a representation it remains a placeholder, which is the correct outcome until evidence exists — this is not a regression. Per-fix assessment:
- Invented shallow gable removed, replaced by flat cap at ML height: correct — removes an unevidenced roof assertion; flat roof itself remains unproven and is scored as such.
- Invented brick texture removed, neutral plain material: correct — no longer asserts a material without evidence.
- Invented 8-bay windows, doors, gable window removed: correct — opening rhythm/entry hierarchy were typology inventions.
- Pilasters, parapet block, cornice/base bands, flagpole removed: correct — all unevidenced features gone; verified empty in sculpt.py and absent in render.
- Evidence re-seek (NPS placeholder recheck, Mapillary 0 within 600 m, web search): appropriately documented; no new evidence obtained, so no form iteration was warranted.

Regression/detail check: simplification only; no unevidenced complexity remains, no irregular openings, no invented silhouette details (no spire/finial/dormer/chimney/signage). The one residual assertion is the flat cap and 5.94 m ML height, both labelled provisional.

Next fixes if HELD:
1. Obtain the nomination (SHPO/Wyoming archives) or dated exterior imagery of the Gate 3 armory; do not iterate form details until evidence exists.
2. Verify footprint composition (single hall vs additions/headhouse) and anchor against imagery.
3. Re-sculpt roof, entries, openings, and materials from that evidence and re-judge; until then keep provisional labelling prominent.
