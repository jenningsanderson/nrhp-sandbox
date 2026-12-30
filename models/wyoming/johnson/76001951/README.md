---
nrhp_ref: '76001951'
name: Johnson County Courthouse
state: wyoming
county: Johnson
city: Buffalo
address: 76 N. Main
gers_id: f8b7c2d7-1f32-462f-81d2-9e270fe4ecbc
status: held
lon: -106.6996401875
lat: 44.34778465
eave_height_m: 8.1
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001951.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001951.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001951
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.6996401875
  lat: 44.34778465
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000009000000f0de5163c2ac5ac0f8d79711832c464007f07101c3ac5ac002fedfc7872c464070912001c8ac5ac038e9c770862c464058665b17c8ac5ac07f958d18872c46407b1ffde5c9ac5ac020d50b99862c4640fea4901ac9ac5ac07dc2233b802c46409a2a734ec7ac5ac0ca45c6b4802c464070d9d770c7ac5ac0ed0104bd812c4640f0de5163c2ac5ac0f8d79711832c4640
  bbox:
  - -106.6998229
  - 44.3476633
  - -106.6993645
  - 44.3478937
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
---

# 76001951 - Johnson County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (no 429);
Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

Section 7 read; Photo 1 (southeast: east front + south side) viewed, Photo 3 interior. 1884 two-story red brick Italianate, stilted-arch windows with pronounced keystones, console cornice, white border under eaves, rising-sun emblem high above recessed east doorway, bell tower removed, situated above street level, cemented foundation. Photo: paired tall arched windows both floors on front and south side, bracketed white cornice, low hip roof, small central front pediment/gablet.

## Match decision

Top candidate f8b7c2d7-1f32-462f-81d2-9e270fe4ecbc 'Johnson County Courthouse' v2 accepted: exact name, point-in-footprint, score 115.0. In the 10-degree local frame the outline is a clean main block (u -4..20.9, v -7.8..8.6) plus wider west annex/jail wing (u -12.9..-4, v -11.4..10.6) modelled lower; footprintProblem: none beyond annex height estimated (not in photo). Anchor unverified.

## Stages

1. Massing: two-story main block + low hip roof, west annex + hip roof. 2. Openings: paired arched windows front/south/north/annex, recessed door + arched transom. 3. Materials/refinement: white console cornice + brackets, foundation band, rising-sun disc/rays, front pediment, steps, chimney. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Red brick, dark low hip roofs, white cornice/trim, dark glazing. Eave 8.1 m (Overture height), ridge 9.8 m, annex eave 7.4 m.

## Gaps

- Annex elevation/height not in evidence photo; north windows regularized; rising-sun emblem approximated as disc + rays.
- Anchor unverified (footprint ring vertex-mean).

## Stage 5 fix round (pending re-judge)

East front composition fixed: recessed doorway centred on the facade (v=0.4) with white surround piers/lintel, arched transom and wider steps; rising-sun emblem enlarged and raised high above the door with radial rays, proud of the cornice; roof-edge bump replaced with a central WHITE pediment/gablet breaking the eaves, aligned over the door (top 9.9 m). White console cornice/border strengthened as a continuous band with brackets on east/south/north; stilted-arch windows keep pronounced keystones and their regular paired rhythm (no added irregularity; north windows not regularized beyond stage 3). West annex/jail wing lowered (eave 7.4 -> 6.6 m) so the two-storey main block dominates. Regression check: massing, bay counts and south paired rhythm unchanged.

Candidate = stage 5 (`rounds/stage-5.gltf`, identical to `candidate.gltf`); render.png re-rendered from the nomination photo viewpoint. Awaiting independent re-judge; stage-3 HELD scores in JUDGE.md stand until then.

## Judge reviews

# Independent Judge — 76001951 Johnson County Courthouse (stage 3)

Judge: independent, not sculptor, very critical. Evidence: nomination Section 7 + Photo 1 (southeast: east front + south side) in NPS cache; stage-3 `render.png`. Triangulation/render artifacts not scored as geometry. Pass bar (SKILL.md): mean ≥3.5, no category <3, footprint ≥3.

| Category | Score /5 |
|---|---:|
| Massing/Roof | 3.5 |
| Openings/Bays | 3.5 |
| Features | 3.0 |
| Materials/Color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.4** |

Verdict: HELD

## Largest discrepancy
Closest of this batch, but the east front is wrong where it matters: Photo 1/Section 7 show a centred recessed doorway, rising-sun emblem high above it, white bracketed/console cornice, and a small central white pediment/gablet breaking the eaves. In the render the door sits toward a corner of the narrow east face, the pediment is a tiny dark-red bump at the roof edge, and the rising sun is a small low motif — so the documented front composition does not read. The west annex/jail wing at near-main height also sprawls the massing beyond the imposing two-storey block in the photo.

Identity flag: OK with reservations — paired stilted-arch windows, red brick, white cornice ticks and low hip roof do identify the 1884 Italianate courthouse; front-centre composition must be fixed before PASS.

## Fixes (numbered, in priority order)
1. Centre the recessed east doorway on the east facade, with arched transom, steps, and the rising-sun emblem high above it at documented scale/position.
2. Replace the roof-edge bump with the central white pediment/gablet shown in Photo 1, aligned over the door.
3. Strengthen the white console/bracket cornice and white border under the eaves as a continuous band (Section 7), with pronounced keystones on stilted-arch windows.
4. Verify annex/jail-wing height and fenestration against evidence; lower/subordinate it if unsupported so the main block dominates. Do not regularize north windows without noting it.
5. Check paired-window bay rhythm/count on south and east elevations against Photo 1 (regularity is good — keep it; no added irregularity).
6. Re-render from Photo 1 viewpoint (southeast) for re-judge; a front fix alone could lift this over the bar.

## Re-judge (stage 5)

Independent judge (not the sculptor/fixer), very critical. Evidence: repo SKILL.md judge loop, README, prior JUDGE.md, stage-5 `render.png`, `sculpt.py`, cached NPS Photo 1 / Section 7 summary. `candidate.gltf` verified byte-identical to `rounds/stage-5.gltf` (sha256 26fe1a4d...). Render triangulation/shard lines not scored as geometry; the chunky white cornice/foundation blocks and roof wedge are geometry in `sculpt.py`, so they are scored.

Identity flag: correct (exact-named, point-in-footprint courthouse; west annex/jail wing included but its elevation/height remain estimated, anchor unverified).

| Category | Score /5 |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 3.5 |
| Mean | 3.4 |

Verdict: HELD

Pass-bar assessment: mean 3.4 < 3.5 fails; no category <3 and footprint 3.5 >=3 pass those limbs. Ship with honest quality noted; do not record as PASS.

## Largest remaining discrepancy
The central white pediment/gablet is now a large solid wedge sitting on the front roof slope, whereas Photo 1 shows a comparatively small, set-back triangular white gable face breaking the eaves over the centred door. The rising-sun emblem reads as a spoked wheel/disc on the facade rather than a high emblem integrated above the doorway, and the lowered annex still sprawls as a second near-equal hip-roofed block, diluting the imposing two-storey main block.

Comparison vs stage 3 (mean 3.4, HELD): improved in front composition, regressed in pediment scale/form; net mean unchanged at 3.4. Prior fixes: (1) centred recessed door/transom/steps — addressed; rising sun raised/enlarged — partly addressed, form still wheel-like. (2) white pediment aligned over door — attempted but overscaled/wedge-like, not addressed in form. (3) continuous white console cornice/border + keystones — addressed in presence, brackets remain chunky blocks. (4) annex subordinated 7.4->6.6 m — partly addressed, still visually sprawling and unverified. (5) paired bay rhythm kept — addressed. (6) southeast re-render — addressed.

Regression/detail check: opening regularity and paired south/east bay rhythm are good and not over-complicated; no invented dormers/chimney silhouette problem beyond a small chimney. Detail failures are the pediment silhouette, wheel-like sun, and blocky cornice/foundation banding — complexity/scale without photo support. No signage is documented/modelled.

Concrete next fixes: shrink and set back the pediment to a thin triangular white gable face with dark roof cheeks aligned over the door; flatten/reduce the sun emblem and place it high in the wall field (not proud like a wheel); slim cornice brackets/foundation band; verify annex height/fenestration from further evidence or subordinate its roof further; re-render southeast and straight east.
