---
nrhp_ref: '100006699'
name: Shaw’s Best Factory
state: montana
county: Lewis and Clark
city: Helena
address: 426 ½ Harrison Ave.
gers_id: 3dbac2eb-a25f-4d3d-9518-2f5090855789
status: finished
publishable: true
held_reason: null
lon: -112.0462869
lat: 46.59122522
eave_height_m: 3.1
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006699.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006699.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006699
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.0462869
  lat: 46.59122522
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000a6947c91f5025cc0f43e4459ae4b47409f138c94f7025cc024c3e050ae4b47405836188ff7025cc0e4970ba6ab4b47405fb7088cf5025cc01f5498adab4b4740a6947c91f5025cc0f43e4459ae4b4740
  bbox:
  - -112.0463611
  - 46.5911758
  - -112.046237
  - 46.5912582
  index_anchor_offset_m: 1.3
---

# 100006699 Shaw’s Best Factory — sculpting candidate (rebuild from scratch, tranche A)

426 ½ Harrison Ave., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/100006699.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 229 triangles, 40438 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/100006699.pdf` / `.cache-nrhp-photos/100006699.pdf`
and viewed (contact sheets) where digitized. NPS Text+Photos both 1,965-byte PNG placeholders (not digitized); index evidence from Historic Montana summary + nomination/historic photos.
- "stone carriage house in 1890 (Historic Montana nomination summary)"
- "remodeled it into a food processing factory (Historic Montana)"
- "View of alley facade, north elevation looking south (nomination photo caption via Historic Montana)"
- "never made alterations to the second floor (Historic Montana)"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006699.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006699.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006699
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `3dbac2eb-a25f-4d3d-9518-2f5090855789`, confidence medium, provisional False.
- Sculpt origin (anchor): lon -112.0462869, lat 46.59122522
  (county index.yaml anchor, footprint ring vertex-mean,
  verified=True, source conflation/montana-review-queue.json).
- Footprint bbox metres E/N of anchor: x[-5.68, 3.82],
  y[-5.46, 3.65]; ring embedded in `sculpt.py`.
- Footprint mismatch: No footprint mismatch identified: 9.4x9.0m square Overture/OSM footprint used as-is and matches photographed stone carriage house; height mismatch instead - manifest total 4.76m rejected vs photographed steep hip roof (ridge 7.3m).

## What improved each round
- Iteration 1 (massing/roof): Stone square block steep hip, north dormer.
- Iteration 2 (openings/features/materials): North carriage door + segmental-arch transom (no other north openings), south tall windows, east arched door, west inferred window.
- Iteration 3 (sculptor refinement): Chimney, dark-green fascia bands, concrete step, transom pane divisions.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- NPS Text and Photos PDFs not digitized: both returned 1965-byte 150x90 PNG placeholder 2026-12-17; sculpted from Historic Montana nomination summary + nomination north-elevation photo and historic south/east view viewed via image search
- West elevation openings inferred (unseen)
- Dormer/chimney position from historic B/W view only; exact roof ridge orientation inferred from north hip face
- Interior factory machinery/second floor not modeled
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Principal north carriage facade made legible: proud segmented carriage door, segmental-arch ring + transom, threshold; coursed-rubble bands S/W/E, larger quoins, east arched door. Sparse-evidence label remains. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.

## Round 6 (fix loop, stage 6 — sculptor, not judge)

Visible S/W tall windows proud with stone lintels/mullions, E/W fascia. `iteration-6.png` two-panel: standard + opposite/principal-north carriage facade (door/arch/transom verifiable). Sparse-evidence label remains. `candidate.gltf` = stage 6. Independent re-judge pending — no pass claimed; index/models-by-gers untouched.

## Judge reviews

# Judge — 100006699 Shaw's Best Factory

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: Stone carriage house (1890) remodelled as food-processing factory; index evidence sparse (Historic Montana summary, north alley photo caption, second floor unaltered). Footprint 9.5x9.1 m; candidate 10.1x10.1x7.5 m, close fit, steep hip roof.
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006699.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006699.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.5 / 2.5 / 2.5 / 3.0 / 4.0 (mean 3.10)
  - Final (iteration-4-judge): 3.5 / 3.0 / 3.0 / 3.5 / 4.0 (mean 3.40)
- Largest discrepancy: Visible south/west elevations near-blank (single small windows); stone read as plain beige; carriage door/dormer on north face hidden in render.
- Fix applied: Stage 4: wall baseColorFactor (stone) + light pattern; accent south tall upper windows, second west tall upper window, trim stone quoins, accent dormer glazing. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — mean 3.40 < 3.5; sparse index evidence, principal north carriage facade unverified in render**

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.0 / 3.0 / 3.5 / 4.0 (mean 3.40)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Stone bands/quoins and close footprint fit, but north carriage facade faces away/unverified and evidence sparse; visible elevations sparse.
- Verdict: **HELD**

## Round 6 independent blind re-judge (2026-12-29)

Independent re-judge of stage-6 candidate (`iteration-6.png` two-panel +
`candidate.gltf` geometry/materials), scored from nomination text/index
evidence + renders + anchor-registry footprint WKB before reading round-6
sculptor claims; prior JUDGE scores not consulted. Rubric: Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5.
Pass bar: footprint >= 3, no category < 3, mean >= 3.5. No sculpt/index/
models-by-gers changes by judge; append only.

Scores: Footprint/anchor 4.5 | Massing/roof 3.5 | Openings/facade 3.0 | Detail/material 3.0 | Mean 3.500

Square stone block and steep hip read; north carriage door with segmental arch/
transom is verifiable in the principal panel (partly painter-occluded), S/W tall
windows proud with lintels, coursed bands/quoins present. Dormer/chimney minor;
stone reads flat beige-grey and evidence remains sparse (NPS PDFs placeholders,
Historic Montana summary + photos via index) — label must travel with the model.

Footprint verification: Registry WKB: 85 m2, bbox 9.5x9.1 m, verified anchor; candidate max 0.8 m
outside (roof/fascia overhang), 9% of ground vertices >0.5 m out. No footprint
impossibility; footprint used as-is, as claimed.

**Verdict: PASS (borderline, mean exactly at bar; sparse-evidence label required)**
