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
  (models/model-anchors.json, footprint ring vertex-mean,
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
