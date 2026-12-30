---
nrhp_ref: 08001004
name: Platte County Courthouse
state: wyoming
county: Platte
city: Wheatland
address: 800 9th St.
gers_id: 7cf8d1d1-4dae-4bdc-983f-18c65377f0e8
status: finished
held_reason: null
lon: -104.95285879166666
lat: 42.055784075
eave_height_m: 9.5
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001004.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001004.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001004
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.95285879166666
  lat: 42.055784075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000d00000086dff2fdf93c5ac0f88d0af725074540b05ea0fff93c5ac04595ab6928074540b49c3a45fd3c5ac0c817a364280745408a1d8d43fd3c5ac0f88d0af7250745405a965412fe3c5ac0cf0e5df525074540d1f7640ffe3c5ac04e2844c021074540ccde0841fd3c5ac0e3e71ac121074540a25f5b3ffd3c5ac00eb5b7a51f07454068812cfaf93c5ac08b32c0aa1f074540c8a06efbf93c5ac0545b45da210745403f1c2444f93c5ac0e91a1cdb21074540c8ba1347f93c5ac08d4de1f72507454086dff2fdf93c5ac0f88d0af725074540
  bbox:
  - -104.9530073
  - 42.0556533
  - -104.952714
  - 42.0559208
publishable: true
---

# 08001004 - Platte County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures, Mapillary not used. Index/county README are the coordinator's; not
touched here. Status: **PENDING-JUDGE**.

## Evidence

Digitized Text PDF (59 pp., photos embedded pp.50-57; separate Photos PDF is a not-digitized placeholder). Section 7 read, photos viewed. 1917 Neo-Classical Revival, two-story tan brick/stone, cross plan 96'4\"x75', central 44x75 ft + N/S wings 26'2\"x53', west monumental portico (4 Ionic terra-cotta columns, pediment, dentil cornice, frieze 'PLATTE COUNTY COURT HOUSE', A.D. 1917 panel), triple west bays, paired N/S bays with centered pedimented entries, east pavilion semicircular window, central tin gable slightly above portico, flat tar/gravel wing roofs, brick parapet, tall SE chimney, stone foundation.

## Match decision

Top candidate accepted: point-in-footprint, Overture name exact 'Platte County Courthouse', score 115, outline is the documented cross plan (24.3x29.6 m vs 22.9x29.3 m). 1977 one-story Law Enforcement Center addition on east garden level is not in this footprint and not modelled (flagged).

## Stages

1. Massing: footprint-locked masses + roof form (see sculpt.py STAGE1).
2. Openings/features: doors/windows/identity features (STAGE2).
3. Materials/refinement: trim, bands, palette details (STAGE3). Candidate = stage 3.

## Palette / heights

Tan brick, cream terra-cotta/stone trim, grey tin/flat roofs. Eave/parapet 9.5-10.1 m, pediment 10.9 m, central gable 11.1 m, chimney 12.0 m (photo proportion).

## Gaps

- Heights photo-estimated, not documented. Sign/date lettering as relief ticks, not text. Basement windows simplified.

## Stage 5 — judge fix round (2026-12-30, pending re-judge)

Independent judge (stage 3, mean 3.0, HELD; see JUDGE.md) largest
discrepancy: west portico never shown in render + oversized central
gable. Stage-5 fixes, candidate = stage 5 (`rounds/stage-5.gltf`),
status **pending-rejudge** (not self-judged):

- Render re-done from west/southwest showing the monumental portico:
  four Ionic columns enlarged (r 0.42→0.5), halved end columns with brick
  pilasters added, dentil row under the inscribed frieze, steps flanked
  by lamppost walls with lamps; pediment now stone/trim.
- Central tin gable lowered/inset: ridge 11.1→10.7 m, eave 9.85 m,
  inset from parapet, gently sloping, only slightly above portico;
  flat tar/gravel wing roofs panelised behind a pronounced cornice
  (off 0.30) and brick parapet (off 0.20) with cap.
- Bay counts corrected to Section 7: triple west wing bays, paired east
  and N/S side bays, joined pair over side entries (was single wide
  windows); narrow sashes carry no extra mullions (regression guard —
  first stage-5 render read as bars, taken back out). East pavilion
  semicircular window now an arched window set in the wall with
  terra-cotta arch/keystone/sill (was protruding full disc).
- SE chimney raised 12.0→13.2 m, widened; stone foundation band
  pronounced and basement windows added on sides, legible as windows.
- 1977 east Law Enforcement Center addition remains explicitly
  unmodelled/outside footprint; anchor still unverified.

## Judge reviews

# Independent judge — 08001004 Platte County Courthouse (stage 3)

Independent judge, not the sculptor. Judged from Section 7 + nomination
photos embedded in the Text PDF (separate Photos PDF not digitized) against
`render.png` (stage-3 candidate); sculpt geometry/code not inspected.
Shattered/triangulated window shading is treated as a render artifact, not
scored as geometry. Pass bar (SKILL.md): mean ≥ 3.5, no category < 3,
footprint fit ≥ 3.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 3.0 | Cross plan and two-storey mass read, but the central tin gable is far too dominant/steep in the render, sloping over much of the building; Section 7/photos show a gently sloping central gable only slightly above the portico, with flat tar/gravel wing roofs behind a pronounced parapet. |
| Openings | 2.5 | Paired side windows and a side entry are present, but triple west bays vs paired east bays cannot be verified from this rear/side viewpoint; the east semicircular window reads as a protruding dark half-disc rather than a terra-cotta-arched window in the pavilion, and basement windows read as pale triangles. |
| Features | 2.0 | The identity feature — west monumental portico with four Ionic terra-cotta columns, pediment, dentil cornice and inscribed frieze — is not visible in the render at all, so it cannot be credited. Dentil cornice/parapet are weak and the tall SE chimney is too short/small. |
| Materials | 3.5 | Tan brick, cream terra-cotta/stone trim and grey roofs are broadly right; brick/stone/terra-cotta distinctions and galvanized-iron cornice are not legible. |
| Footprint | 4.0 | Point-in-footprint, exact Overture name, outline is the documented cross plan at close to documented dimensions. 1977 east Law Enforcement Center addition is outside the footprint and unmodelled (flagged, non-original). Anchor unverified. |

Mean: 3.0 / 5.

Verdict: HELD

Identity flag: Identity confirmed (exact name, point-in-footprint, cross-plan
dimensions converge); anchor unverified. No wrong-building flag.

## Largest discrepancy

The render never shows the west facade, so the monumental Ionic portico that
makes this building identifiable is unverified, while the oversized central
gable roof contradicts the documented shallow central roof over flat wing
roofs with parapet.

## Fixes

1. Re-render from the west/southwest photo viewpoint showing the portico; if columns/pediment/frieze are absent or undersized, build them to Section 7 (four Ionic columns, halved end columns with brick pilasters, dentil cornice, inscribed frieze panel, steps with lamppost walls).
2. Reduce central gable pitch/height to gently sloping and only slightly above the portico; restore flat wing roofs behind a continuous pronounced cornice and brick parapet.
3. Fix the east pavilion semicircular window to sit in the wall with terra-cotta arch/keystone/sill; verify triple-west vs paired-east/side bay counts and the joined pair over side entries.
4. Raise the SE chimney to documented tall proportions; make stone foundation/basement windows legible as windows, not pale triangles.
5. Keep the 1977 addition explicitly flagged as unmodelled in the package; verify anchor before re-judge.

## Re-judge (stage 5)

Independent judge, not the sculptor/fixer. Judged from cached Section 7/photos embedded in Text PDF, README, prior JUDGE.md, stage-5 render.png (west portico + south side) and sculpt.py (render triangulation/shards not scored as geometry). Verified candidate.gltf is byte-identical to rounds/stage-5.gltf (md5 3ef850f09ff4832e5f54540d23803d01).

Identity flag: correct — exact Overture name, point-in-footprint, cross-plan dimensions converge; anchor unverified. 1977 east Law Enforcement Center addition is outside footprint/unmodelled and explicitly flagged; it is a non-original addition, not a principal contributing resource, so it does not alone block passing the historic courthouse.

| Category | Score /5 |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 4.0 |
| Mean | 3.6 |

Verdict: PASS

Pass-bar assessment: mean 3.6 >=3.5, no category <3, footprint 4.0 >=3 — pass bar met, ship with honest quality noted.

## Largest remaining discrepancy

Central tin gable, though lowered to ridge 10.7 m in sculpt.py, still reads as a broad grey roof plane dominating the wing flat roofs; frieze inscription/date are ticks not legible lettering, Ionic capitals are token, and east semicircular pavilion window is not visible in this viewpoint (code places it in-wall with arch/keystone/sill).

Stage-3 comparison: clearly improved (3.0 to 3.6), no regression. Prior fixes: (1) west portico render/columns/pediment/dentils/frieze/steps/lamppost walls — addressed, four columns + halved end columns visible; (2) gable lowered/inset, flat wing roofs/parapet/cornice — mostly addressed, gable still visually heavy; (3) east semicircular window in wall, triple-west/paired side bays — addressed in code/render for west/south, east unverified visually; (4) SE chimney raised to 13.2 m, stone plinth/basement windows legible — addressed (chimney now arguably tall, photo-proportioned); (5) 1977 addition flagged — yes; anchor verification — not addressed.

Regression/detail check: paired/triple bay rhythm regular, windows uniform paired sash, no overlapping openings; silhouette pediment/chimney/parapet evidence-based, no invented dormers/signage beyond frieze ticks; dentils/capitals are documented detail, not unevidenced complexity.

Next fixes: none required for pass; optional polish — soften gable colour/pitch read, legible frieze lettering, east/rear render, verify anchor and chimney height.
