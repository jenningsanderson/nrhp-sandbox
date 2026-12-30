---
nrhp_ref: '95000536'
name: Cuthbert, D. H., House
state: montana
county: Lewis and Clark
city: Helena
address: 602 N. Ewing
gers_id: 301834de-2657-4572-9031-9a15a055e085
status: finished
publishable: true
held_reason: null
lon: -112.03236554285715
lat: 46.59104094285714
eave_height_m: 6.48
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000536.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000536.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000536
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.03236554285715
  lat: 46.59104094285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000c2c47afe0f025cc0d4f60a66a74b474043c5387f13025cc073582b24aa4b4740c689af7614025cc08082e6cea74b4740a9e9697613025cc08da66906a74b47400ef7915b13025cc069465046a64b47407a6ea12b11025cc058e1968fa44b4740c2c47afe0f025cc0d4f60a66a74b4740
  bbox:
  - -112.032499
  - 46.5909595
  - -112.0322262
  - 46.5911298
  index_anchor_offset_m: 1.82
---

# 95000536 Cuthbert, D. H., House — sculpting candidate (rebuild from scratch, tranche A)

602 N. Ewing, Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/95000536.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 1016 triangles, 154275 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/95000536.pdf` / `.cache-nrhp-photos/95000536.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "two and a half story, Queen Anne style home built of red brick"
- "full two-story octagonal bay on the south"
- "porch which fully spans the front and wraps the southeast corner to the bay"
- "projecting gable dormer/balconet crowns the front facade"
- "oval window set with keystones trims the angled northeast corner"
- "hipped lines over the main block and a gable roof on the rear wing"
- "coursed foundation of native slate"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000536.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000536.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000536
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `301834de-2657-4572-9031-9a15a055e085`, confidence medium, provisional False.
- Sculpt origin (anchor): lon -112.03236554285715, lat 46.59104094285714
  (county index.yaml anchor, footprint ring vertex-mean,
  verified=True, source cache:overture-montana.json).
- Footprint bbox metres E/N of anchor: x[-10.21, 10.66],
  y[-9.0, 9.82]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Hipped main block in rotated street-grid frame, gable rear wing, octagonal south bay, wrap porch, front gable dormer/balconet.
- Iteration 2 (openings/features/materials): Entry+sidelights, paired center upper, oval NE-corner window, bay windows both floors, rear entrance.
- Iteration 3 (sculptor refinement): Pedimented porch entry gable, belt/eave bands, chimney, steps, square window above oval, balustrades.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- Manifest heights 6.48/8.99m are ML means; eave 7.0m/ridge 11.0m from photo proportion + 10ft ceilings in text.
- Porch and south octagonal bay project beyond Overture footprint rectangle; depths inferred from photos. Angled front corners chamfered inside footprint corners.
- Scroll/swag porch ornament, carved spindles, staggered balusters and rusticated lintel detail simplified; chimney position inferred.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Judge reviews

# Judge — 95000536 Cuthbert, D. H., House

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: 2.5-story Queen Anne red brick, slate foundation, hipped main block + gable rear wing, full 2-story octagonal south bay, wraparound porch with pedimented gable, projecting gable dormer/balconet, oval window angled NE corner. Footprint 20.9x18.8 m; candidate 23.3x21.2x11.7 m (porch/bay beyond footprint).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000536.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000536.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.5 / 3.0 / 3.5 / 2.0 / 3.0 (mean 3.00)
  - Final (iteration-4-judge): 3.5 / 3.5 / 4.0 / 4.0 / 3.0 (mean 3.60)
- Largest discrepancy: Red brick rendered beige; octagonal bay glazing and balconet not readable; oval window weak.
- Fix applied: Stage 4: wall baseColorFactor (red brick) + light pattern; accent bay glazing both floors, balconet rail/posts, trim oval-window ring. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **publishable**
