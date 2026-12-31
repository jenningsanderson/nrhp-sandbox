---
nrhp_ref: '87000790'
name: US Post Office--Evanston Main
state: wyoming
county: Uinta
city: Evanston
address: 221 Tenth St.
gers_id: 85403614-cfb3-4685-97a7-05dbfcf8a6e2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; merged main block/loading platform footprint; split estimated,
  anchor unverified
lon: -110.96621775999999
lat: 41.26704674
eave_height_m: 13.2
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000790.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000790.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000790
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; merged main block/loading platform footprint; split estimated,
    anchor unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -110.96621775999999
  lat: 41.26704674
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000f3a6c75bd3bd5bc0b3f0f5b52ea24440d9df23acd7bd5bc033d1d67734a24440fbd7a83ddbbd5bc00c981b672ea24440dffeb7edd6bd5bc08cb73aa528a24440f3a6c75bd3bd5bc0b3f0f5b52ea24440
  bbox:
  - -110.9665064
  - 41.2668654
  - -110.9660253
  - 41.2672262
publishable: false
---

# 87000790 - US Post Office--Evanston Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered (`render.png`,
render from south-west front + NW side (Photo 2 corner viewpoint)) and compared with the nomination/substitute photos.
No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence

Section 7 + continuation sheets + Photos viewed (SW front, corner view to north): 1908 Beaux-Arts federal courthouse/post office, James Knox Taylor; monumental three-story dressed sandstone on raised granite base/platform, five-bayed symmetrical front, massive square piers delineating three-bay centre and single-bay end wings, semicircular-arched first-floor bays with centred double entry (fanlight, shouldered architrave, keystone ledge, six granite steps, square granite buttresses with cast-iron lamps), large windows extending through second and third stories over centre bays (flat arches, triple keystones, triglyphs flanking recessed panels, nine-light sash), end wings with pedimented second-story and paired flat-arched third-story windows, plain frieze, projecting cornice on scrolled brackets, solid parapet, built-up tar roof; side facades similar, single central bay, NW (Tenth St) entry bay; rear five bays, enclosed buff-brick loading platform with three loading bays and metal marquee.

## Match decision

Top candidate `85403614` accepted: point-in-footprint, Overture name 'Evanston Main Post Office', score 90, 814 m2, 27.7 x 29.5 m grid rectangle. Footprint merges main block + rear loading platform (split estimated: platform u 7.0..11.1). Anchor unverified.

## Stages

1. Massing: raised granite base, three-story sandstone block, parapet/flat roof, enclosed rear loading platform.
2. Openings/features: five-bay front (arched ground, tall centre upper, pedimented/paired end wings), side bays with NW entry, rear windows, loading doors, entry steps.
3. Materials/refinement: massive piers, frieze/cornice/belt bands, cornice brackets, pediment hints, granite buttresses/lamps; ashlar sandstone. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Dressed sandstone (ashlar), granite base/steps, dark sash, tar roof. Parapet 13.2 m, cap 13.9 m, platform 5.2 m.

## Gaps

- Main-block/platform split inside merged rectangle estimated.
- Height from photo proportion (Overture height 8.85 m is a roof-mean, below parapet).
- Eagle/inscription frieze lettering not modelled.

## Stage 5 — judge fix round (2026-12-30, pending re-judge)

Independent judge (stage 3, mean 3.1, HELD; see JUDGE.md) largest
discrepancy: loss of monumental vertical articulation. Stage-5 fixes,
candidate = stage 5 (`rounds/stage-5.gltf`), status **pending-rejudge**
(not self-judged; scores above unchanged until re-judge):

- Piers widened 1.1→1.7 m and projected 0.45→0.75 m proud, with base/cap
  blocks, front and sides; cornice/frieze band offset 0.22→0.45 m with
  enlarged brackets on front + both sides and triglyph blocks over piers.
- Granite base/plinth, buttresses and lamp bases in dark-grey granite
  material distinct from sandstone; buttresses enlarged, lamps taller
  with heads, flanking the six entry steps; entry sidelights + transom.
- Rear loading platform separated as lower buff-brick volume with own
  parapet and metal marquee on posts over its three loading bays;
  main-block/platform split (u=7.0 in merged footprint) remains estimated.
- End-wing windows now paired narrow both upper floors with pedimented
  second-storey lintels; centre tall windows given nine-light (3×3) bars;
  side-facade upper windows paired narrow vertical.
- Flat roof panelised into tiles (single quad painter-sorted over the
  facade in renders). Regression check vs stage 3: bay rhythm/counts
  unchanged (5 front, 3/side, 5 rear), no openings removed; render
  re-done from Photo 2 corner (SW front + NW side) at low elevation.
- Anchor/footprint split still unverified against latest Overture —
  coordinator item, not changed this round.

## Judge reviews

# Independent judge — 87000790 US Post Office--Evanston Main (stage 3)

Independent judge, not the sculptor. Judged from Section 7 + nomination
photos in the NPS cache against `render.png` (stage-3 candidate); sculpt
geometry/code not inspected. Shattered/triangulated window shading in the
render is treated as a render artifact, not scored as geometry, but it does
limit what openings can be verified. Pass bar (SKILL.md): mean ≥ 3.5, no
category < 3, footprint fit ≥ 3.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 3.0 | Three-storey block, parapet and flat tar roof present, but the merged main-block/loading-platform rectangle makes the block read as one deep slab; raised granite base/platform is barely legible and the rear enclosed loading platform does not read as a separate lower volume. |
| Openings | 3.0 | Five-bay front is discernible: semicircular-arched ground floor, tall centre windows through floors 2–3, paired end-wing windows. Nine-light subdivision, fanlight/sidelights, pedimented second-storey end-wing windows and side-facade narrow vertical windows are not legible at render scale. |
| Features | 2.5 | Massive square piers, plain frieze, projecting bracketed cornice, triglyphs/keystones, granite buttresses and cast-iron lamps are too flush/small to carry the Beaux-Arts identity; entry steps read, lamps/buttresses effectively do not. |
| Materials | 3.5 | Tan dressed sandstone and dark built-up roof are right in hue; granite base/steps are not materially distinct from sandstone and ashlar coursing is weak. |
| Footprint | 3.0 | Point-in-footprint with matching Overture name, but footprint merges main block + rear loading platform and the split is estimated; anchor unverified. |

Mean: 3.1 / 5.

Verdict: HELD

Identity flag: Identity confirmed (name/point-in-footprint converge); anchor
unverified and main-block/platform split unverified. Not a wrong-building
flag.

## Largest discrepancy

Loss of monumental vertical articulation. Section 7 and the photos are
dominated by massive piers rising from the granite base to a projecting
bracketed cornice/frieze over a raised base; the render reads as a generic
tan three-storey block with a dominant dark flat roof and flush openings.

## Fixes

1. Deepen/project the massive front and side piers and the cornice/frieze band so the three-bay centre vs single-bay end wings read in silhouette; add legible cornice brackets.
2. Raise/emphasise the granite base and entry platform, with granite materially darker/greyer than sandstone; enlarge square buttresses and lamps flanking the six steps.
3. Separate the rear enclosed buff-brick loading platform as a visibly lower volume with its three loading bays and metal marquee; document the estimated split.
4. Make end-wing pedimented second-storey and paired third-storey windows, centre nine-light subdivision, and side narrow vertical windows legible; re-render from the Photo 2 corner at a less top-down angle.
5. Verify anchor/footprint split against the latest Overture footprint before re-judge.

## Re-judge (stage 5)

Independent judge, not the sculptor/fixer. Judged from cached Section 7/photos, README, prior JUDGE.md, stage-5 render.png and sculpt.py (to separate geometry from render triangulation/shards, which were not scored). Verified candidate.gltf is byte-identical to rounds/stage-5.gltf (md5 622c61def47ffcccfda371c0aee39638).

Identity flag: correct — name/point-in-footprint converge; merged main-block/rear loading-platform footprint, split estimated, anchor unverified (not wrong-building, but footprint uncertainty flagged separately).

| Category | Score /5 |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 3.0 |
| Mean | 3.3 |

Verdict: HELD

Pass-bar assessment: mean 3.3 < 3.5, so fails despite no category <3 and footprint =3.

## Largest remaining discrepancy

Monumental articulation is improved but still under-scaled: piers read as shallow pilasters rather than massive square piers, frieze is blank (no eagle/inscription), triglyphs/keystones/pediments are token ticks, and the dark flat roof still dominates the corner render. Rear buff-brick loading platform/marquee is in sculpt.py but not verifiable in this render and its split remains estimated.

Stage-3 comparison: improved (3.1 to 3.3), not regressed. Prior fixes: (1) piers/cornice/brackets — partially addressed, projection increased but still weak in silhouette; (2) granite base/buttresses/lamps/steps — addressed materially (dark granite distinct, lamps/buttresses legible though small); (3) rear platform separation/marquee — addressed in code, unverified visually, split still estimated; (4) end-wing paired/pedimented, centre nine-light bars, side paired windows, Photo 2 render — addressed and legible; (5) anchor/footprint verification — not addressed.

Regression/detail check: opening regularity and 5-front/3-side bay rhythm preserved, no overlapping/irregular windows; silhouette parapet/cornice correct, no invented dormers/chimneys/signage beyond token frieze; added brackets/triglyphs are evidence-based, not complexity without evidence. Sidelights/transom present.

Next fixes if HELD: deepen piers/cornice further with base/cap shadow gaps; add legible frieze inscription/eagle relief and larger keystones/triglyphs; lighten granite from near-black; render rear three-quarter view proving loading platform/marquee; verify anchor and main/platform split against latest Overture.
