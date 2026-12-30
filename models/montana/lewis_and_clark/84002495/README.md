---
nrhp_ref: '84002495'
name: Murphy, John T., House
state: montana
county: Lewis and Clark
city: Helena
address: 418 N. Benton Ave.
gers_id: 1fabe462-4751-414e-9a25-9f5a03c8ddca
status: finished
publishable: true
held_reason: null
lon: -112.0416742
lat: 46.591055788888895
eave_height_m: 4.19
total_height_m: 7.39
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002495.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002495.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002495
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.0416742
  lat: 46.591055788888895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000c048c384ac025cc0cea96400a84b4740e33213b1ad025cc039ea8dffa74b47404e733cb0ad025cc05823168ca54b4740b6dac35ea8025cc0ab21718fa54b4740803a2f5fa8025cc0b0202812a74b4740a4ce92b6a7025cc045e0fe12a74b4740398e69b7a7025cc0795d1a1aaa4b474054089a85ac025cc0265fbf16aa4b4740c048c384ac025cc0cea96400a84b4740
  bbox:
  - -112.0418513
  - 46.5909896
  - -112.0414864
  - 46.5911286
  index_anchor_offset_m: 0.73
---

# 84002495 Murphy, John T., House — sculpting candidate (rebuild from scratch, tranche A)

418 N. Benton Ave., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/84002495.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 1358 triangles, 204439 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/84002495.pdf` / `.cache-nrhp-photos/84002495.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "front portion is a simple one and one-half story intersecting gable with projecting front entry and bay window; rear portion full two stories with flattened gable roof behind ridgeline of front"
- "wood frame building set on rubble stone foundation; wide wooden stairs to double door entrance, vestibule projects slightly"
- "wrap around front porch, second front entry south of main entry; paired Doric columns mark main entry, groups of three columns and pilasters otherwise"
- "primary windows 2/2 double hung wooden sash; later dormer/replacement fixed glass or 1/1"
- "rear extends 40 ft west, full two stories with full attic; south bay with large center fixed glass, south porch concrete slab; early hipped roof kitchen addition west end, exterior chimney west wall, back door west"
- "Neo-Classical wrap-around porch replaced Victorian porch; larger shed roofed dormer front and shed projection rear (1940s); south second floor balcony survives; asbestos siding, asphalt shingles"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002495.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002495.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002495
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `1fabe462-4751-414e-9a25-9f5a03c8ddca`, confidence medium, provisional False.
- Sculpt origin (anchor): lon -112.0416742, lat 46.591055788888895
  (county index.yaml anchor, footprint ring vertex-mean,
  verified=True, source cache:overture-montana.json).
- Footprint bbox metres E/N of anchor: x[-13.55, 14.37],
  y[-7.32, 8.05]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Intersecting front/cross gables, lower rear 2-story block, wrap-porch decks/roofs, kitchen addition, shed dormer mass.
- Iteration 2 (openings/features/materials): Double entry + second south entry, 2/2 sash rows all elevations, east gable attic pair, porch columns paired at entry.
- Iteration 3 (sculptor refinement): East stairs, south fixed-glass bay, exterior west chimney + ridge chimney, eave bands, north balcony slab, porch balustrades.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- Intersecting-gable geometry simplified: south front wing gable + cross gable + main N-S gable overlap; exact valley lines not surveyed.
- Shed dormer (1940s) modeled on south slope; earlier hipped triplet dormer not modeled. Balconies north/south simplified slabs.
- Porch balustrade solid pale panels per asbestos-clad photo; column grouping paired at east bays, single south.
- Rear shed projection and kitchen hipped addition extents approximate from text/photos.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Judge reviews

# Judge — 84002495 Murphy, John T., House

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: 1.5-story intersecting-gable front, full 2-story rear, wrap porch paired Doric columns, rubble foundation, shed dormer, south fixed-glass bay, hipped kitchen + exterior chimney west. Footprint 27.9x15.4 m; candidate 31.5x16.3x8.1 m (kitchen/chimney west, steps east beyond footprint).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002495.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002495.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.5 / 3.0 / 3.5 / 3.5 / 3.0 (mean 3.30)
  - Final (iteration-4-judge): 3.5 / 3.5 / 4.0 / 4.0 / 3.0 (mean 3.60)
- Largest discrepancy: Intersecting gables merged into one dark slab in iteration-3; east attic read as single wide opening; shed dormer glazing invisible.
- Fix applied: Stage 4: trim ridge caps on front/rear/cross gables, paired east attic windows, accent shed-dormer glazing; wall baseColorFactor + light pattern texture. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **publishable**
