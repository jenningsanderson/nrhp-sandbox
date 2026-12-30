---
nrhp_ref: '91000333'
name: Olsen House
state: montana
county: Lewis and Clark
city: Helena
address: 516 N. Park
gers_id: 47ba322d-a181-4887-b4e3-c09b0ec0b99a
status: finished
publishable: true
held_reason: null
lon: -112.04059304545454
lat: 46.59245614545455
eave_height_m: 5.85
total_height_m: 9.58
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000333
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.04059304545454
  lat: 46.59245614545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000b0000001ec6a4bf97025cc0ab819ce6d34b4740ac808cca97025cc0279710bdd64b4740dc77561c98025cc068588cbad64b474071372d1d98025cc080f67efed64b4740bdce3c6f99025cc01bbb44f5d64b4740290f666e99025cc0a41419c2d64b4740c2120f289b025cc0ebda83b5d64b4740f296ab1f9b025cc0b771d586d44b474005dac29899025cc0462cbd91d44b47407c3bd39599025cc05e8830d9d34b47401ec6a4bf97025cc0ab819ce6d34b4740
  bbox:
  - -112.04072
  - 46.5924026
  - -112.040512
  - 46.5924986
  index_anchor_offset_m: 1.78
---

# 91000333 Olsen House — sculpting candidate (rebuild from scratch, tranche A)

516 N. Park, Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/91000333.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 1132 triangles, 169540 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/91000333.pdf` / `.cache-nrhp-photos/91000333.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "front (east), two-story section, is of Italianate styling"
- "low-pitched, hip roof"
- "deep, single bracketed eaves"
- "full-width, covered porch"
- "Tuscan order columns in groupings of two and three resting upon stone piers"
- "oval, decorative, fixed-pane window"
- "short, Palladian type dormer window projecting from the east side of the roof"
- "uncoursed (or "broken-face") ashlar"
- "one-story laundry room was built to the west (rear) end"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000333.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000333.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000333
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `47ba322d-a181-4887-b4e3-c09b0ec0b99a`, confidence medium, provisional False.
- Sculpt origin (anchor): lon -112.04059304545454, lat 46.59245614545455
  (county index.yaml anchor, footprint ring vertex-mean,
  verified=True, source cache:overture-montana.json).
- Footprint bbox metres E/N of anchor: x[-9.71, 6.2],
  y[-5.92, 4.69]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Front Italianate hip block, rear gabled stone wing, full-width east porch, west laundry, Palladian dormer.
- Iteration 2 (openings/features/materials): Offset entry, cottage window, paired upper + oval between, rear arched 2-over-2 rows N/S, attic window.
- Iteration 3 (sculptor refinement): Bracketed-eave bands, porch pediment, N/S ashlar chimneys, laundry deck, steps, balustrade.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- Manifest eave 5.85m is an ML mean height, too low for two stories + porch roof; eave 6.8m by photo proportion, ridge 9.58m kept from manifest total. Rear wing eave/ridge estimated from photos.
- East porch and west laundry/deck project beyond Overture footprint (footprint is main T massing); porch depth and laundry depth inferred from photos.
- Oval window rendered circular; diamond dormer lights, brackets, lattice and balustrade simplified; interior/landscape/signage not modeled.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Judge reviews

# Judge — 91000333 Olsen House

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: Front east 2-story Italianate bluestone/limestone, low-pitched hip, deep single-bracketed eaves, full-width porch Tuscan columns in groups on stone piers, oval window, Palladian dormer; rear west 2.5-story gabled stone wing, arched brick lintels, ashlar chimneys, one-story laundry west. Footprint 15.9x10.6 m; candidate 21.9x11.2x9.6 m (porch east, laundry west beyond footprint).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000333.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000333.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.5 / 3.0 / 3.5 / 2.0 / 3.0 (mean 3.00)
  - Final (iteration-4-judge): 3.5 / 3.0 / 4.0 / 4.0 / 3.0 (mean 3.50)
- Largest discrepancy: Bluestone rendered beige (largest material miss in tranche); bracketed eaves, porch piers and oval window weak.
- Fix applied: Stage 4: wall baseColorFactor (bluestone blue) + light ashlar pattern; bracket rows east/south, stone porch piers, trim oval-window ring. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **publishable**
