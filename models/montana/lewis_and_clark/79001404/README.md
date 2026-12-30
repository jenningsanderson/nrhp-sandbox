---
nrhp_ref: '79001404'
name: Hauser Mansion
state: montana
county: Lewis and Clark
city: Helena
address: 720 Madison Ave.
gers_id: 2edb67ba-7167-49d5-b21a-ebe6c2cd312f
status: finished
publishable: true
held_reason: null
lon: -112.04480313809525
lat: 46.595174295238095
eave_height_m: 5.6
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001404.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001404.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001404
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.04480313809525
  lat: 46.595174295238095
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000015000000c3ddb474e0025cc0f32103d42f4c4740049f3072e0025cc0c5d1b0732e4c4740a57fee70e0025cc054782ba62d4c47402edc5e77df025cc0a77686a92d4c47403afd4575df025cc0966df13a2c4c4740ca8f53cfdd025cc013ebf93f2c4c4740ca8f53cfdd025cc0494673092c4c4740d7129788dc025cc03104a50d2c4c47400c40fe2ddc025cc00729d3c32b4c47408ac0a26cdb025cc0cb80b3942c4c4740b33f506edb025cc0b9e177d32d4c47406c06b820db025cc04ea14ed42d4c47401f245525db025cc07c478d09314c4740fae879dcdc025cc0ffc98404314c47408fa850dddc025cc07cd1c375314c474065236b68de025cc093139271314c474005042967de025cc0942d37bd304c4740bd0c1016df025cc06aae89bb304c4740948d6214df025cc0dcdf34d82f4c4740e1f65f42e0025cc088e1d9d42f4c4740c3ddb474e0025cc0f32103d42f4c4740
  bbox:
  - -112.0449497
  - 46.5950856
  - -112.0446245
  - 46.5952594
  index_anchor_offset_m: 2.0
---

# 79001404 Hauser Mansion — sculpting candidate (rebuild from scratch, tranche A)

720 Madison Ave., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/79001404.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 1204 triangles, 181107 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/79001404.pdf` / `.cache-nrhp-photos/79001404.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "stately two-story red brick structure has a steep gable and hip roof containing an attic"
- "full basement of dressed granite partially raised above grade to allow for basement windows"
- "approximate square footage of the building is 3,000 square feet on each of the two floors"
- "building faces to the east on Madison Avenue. Access is gained by a flight of nine steps leading to the entry porch"
- "square turret on the southeast corner of the building and the porch is set between this turret and the rectangular projection of the front parlor located on the northeast"
- "Another wooden porch is located on the north side of the building alongside the front parlor and terminates in the dining room bay projection"
- "windows are wood double-hung units of 1/1 lights with squared heads"
- "tall windows of the front parlor on the east are in a group of three units. The center unit is wider"
- "windows on the second floor of the front facade are grouped in pairs of two. They have no transom lights but are set in arched openings"
- "group of four windows in the gable above the entry where there are two tall central windows having flanking smaller windows"
- "main entry has two large paneled oak doors with a rectangular stained glass transom"
- "stone window trim, brick mouldings, stained glass, leaded and frosted glass, and a steep wood shingled combination and gable roof"
- "crowned with ornate chimney pots"
- "one-story brick carriage house is loacted behind the house"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001404.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001404.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001404
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `2edb67ba-7167-49d5-b21a-ebe6c2cd312f`, confidence high, provisional False.
- Sculpt origin (anchor): lon -112.04480313809525, lat 46.595174295238095
  (county index.yaml anchor, footprint ring vertex-mean,
  verified=True, source cache:overture-montana.json).
- Footprint bbox metres E/N of anchor: x[-11.21, 13.66],
  y[-9.8, 9.41]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Main hip block, NE parlor gable projection, square SE turret pyramid cap, west wing, entry+north porches, dormers.
- Iteration 2 (openings/features/materials): Paired oak doors, parlor triple + basement triple, paired arched 2nd-floor, gable group of four, dormer windows.
- Iteration 3 (sculptor refinement): Nine-step entry flight (6 modeled), chimney pots/stacks, stone bands, turret arched window, balustrades.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- Single 1977 photo, bare trees heavily obscure facade/roof; fenestration of south/west/north elevations largely from text + footprint, counts inferred and labeled.
- No Overture height and no dimensions in text; eave 8.4 m / ridge 13.0 m / turret 12.6 m inferred from raised basement + 2 stories + attic and photo proportions.
- Footprint SE corner is chamfered in OSM although text says square turret; turret built square and proud, chamfer not reproduced. West footprint wing treated as rear kitchen/servants wing; separate 1-story carriage house behind not modeled (not in footprint).
- Stained/leaded glass flat accent; ornate chimney pots simplified to capped stacks; porch woodwork/balustrade simplified.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Turret cap eave frame + finial + corner quoins, entry-porch entablature/pediment with thicker columns, main/parlor ridge caps and hip-edge strips for roof-plane separation, granite-basement windows south. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.

## Judge reviews

# Judge — 79001404 Hauser Mansion

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: 2-story red brick, steep gable/hip attic roof, raised dressed-granite basement, square SE turret, entry porch between turret and NE parlor projection, north porch, parlor triple, paired arched second-floor, gable group of four, ornate chimney pots. Footprint 24.9x19.2 m; candidate 27.1x19.7x14.6 m (steps east, chimney pots).
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001404.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001404.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.0 / 3.0 / 2.5 / 2.0 / 3.5 (mean 2.80)
  - Final (iteration-4-judge): 3.0 / 3.0 / 3.5 / 4.0 / 3.5 (mean 3.40)
- Largest discrepancy: Red brick/granite rendered beige; square turret read as plain block, entry porch columns and chimney pots weak, roof one large slab.
- Fix applied: Stage 4: wall baseColorFactor (red brick) + light pattern; turret eave frame + SE quoin strip, chimney pots, accent entry-porch columns, accent raised-basement line. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — mean 3.40 < 3.5; return for turret cap/entry-porch strengthening and roof-plane separation**

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.0 / 3.5 / 4.0 / 3.5 (mean 3.50)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Turret cap/finial/quoins, entry-porch entablature, ridge/hip separation and red brick/granite base now read; openings still sparse/triangular in preview.
- Verdict: **PASS**
