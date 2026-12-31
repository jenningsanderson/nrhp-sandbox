---
nrhp_ref: 08001304
name: Hyart Theater
state: wyoming
county: Big Horn
city: Lovell
address: 251 E. Main St.
gers_id: 97aa1de3-5f6c-4613-80a2-5e7d4d7c1f63
status: held
lon: -108.38806735
lat: 44.83791353
eave_height_m: 7.1
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001304
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.38806735
  lat: 44.83791353
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000b1524145d5185bc08cfa7f304b6b464085db9035d9185bc0cebbfb2d4b6b4640a93e462fd9185bc0602f5e3d386b464082ebe5d2d3185bc0b42db940386b464076cafed4d3185bc063a6a3d23e6b4640fe34a440d5185bc0cee6ccd13e6b4640b1524145d5185bc08cfa7f304b6b4640
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
---

# 08001304 - Hyart Theater

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix; no stage-4, judge gate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD at stage 3; stage 5 PENDING-REJUDGE**.

## Evidence

Section 7: two-storey brick/structural-tile theatre (1950), flat vinyl roof, faces south; rhyolite-brick lower 12 ft of facade, marquee over angled entrance (3 glass double doors, 6 transoms), east storefront office (plate glass + door, poster frame), upper pink sheet-metal panels with 8 casements behind turquoise lattice, west sheet-metal pylon with neon palette + HYART; east wall office entrance + 6 upper windows, fire doors E/W, one-storey brick shop/garage north. Photos (front, front+side E/W, side, rear in Text PDF) viewed: tall blank brick auditorium sides, lower rear annex, pylon ~2x facade height.

## Match decision

Point-in-footprint, Overture name 'Hyart Theater', score 111.7 — accepted. L footprint = theatre block + east office wing; rear annex modelled inside north end (footprint does not separate it).

## Stages

1. Massing/roof form rooted in the Overture footprint.
2. Openings/features per evidence above.
3. Materials/refinement (trim, bands, parapet/coping, surface courses).
   Candidate = stage 5, PENDING-REJUDGE.

## Stage 5 judge fix (pending re-judge)

East annex lowered to one storey (3.6 m); turquoise DIAGONAL diamond lattice, pink panel band and 8 casements confined to main theatre facade; six second-storey windows moved to main east wall above annex; rhyolite lower 12 ft variegated stone blocks; pylon rebuilt as narrow sheet-metal blade (~14.0 m, ~2x facade) with vertical HYART over palette disc; angled entrance recess with 3 double doors + 6 transoms, poster frames, stair door, marquee fascia lettering/returns; north shop/garage expressed as lower rear mass, fire doors and rear chimney kept. Regression check: lattice/casement rhythm regular, no openings on low annex upper level. Pink band uses roof material (4-material palette); flat vinyl roofs are trim.

## Palette / heights

Facade/auditorium eave 7.1 m (Overture height 7.07 m); sheet-metal pylon to ~13.6 m (photo proportion, unverified).

## Gaps

Pylon height/lattice diagonal pattern approximated; angled entrance modelled flat on facade; rhyolite/pink colours from text (photos B/W); annex extent estimated from rear photo.

## Judge reviews

# Judge — 08001304 Hyart Theater (stage 3)

Independent judge, not the sculptor. Evidence: Section 7 (two-storey brick/
structural-tile theatre, flat vinyl roof, south facade, lower 12 ft rhyolite,
marquee over angled entrance with 3 glass double doors + 6 transoms, east
storefront office, upper pink sheet-metal panels with 8 casements behind
turquoise lattice, west sheet-metal pylon with neon palette + HYART, east-wall
office entrance + 6 upper windows, one-storey brick shop/garage north) and
exterior photos in the Text PDF (front, front/east side, rear). White
triangular shards in the render are render artifacts, not geometry.

Identity flag: IDENTITY CORRECT — point-in-footprint, Overture name
'Hyart Theater'; the long auditorium block + south facade composition is the
right building. The east-side massing split inside the footprint is wrong
(see below), which is a modelling error, not a wrong-building match.

| Category | Score /5 |
|---|---|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 2.5 |
| Footprint | 4.0 |
| **Mean** | **3.0** |

Verdict: HELD

Pass bar (mean >= 3.5, no category < 3, footprint >= 3) is not met.

## Largest discrepancy

The east office wing is raised to 6.4 m — nearly the 7.1 m main facade — and
the turquoise lattice, pink-panel band and 8 casements are stretched across
the full 25.9 m modelled facade including that wing. In the front photo the
lattice/pink upper facade belongs to the main theatre front only, with a low
one-storey brick annex to its east; the model erases that low annex, inflates
the facade width, and puts second-storey casements and six east-wall upper
windows on a wing that should read as low. This distorts the building's
defining front composition more than any detail omission.

Other discrepancies: lattice is an orthogonal grid, not the large diagonal
diamond lattice in the photos; upper panels are brick-coloured, not pink;
rhyolite lower band reads as flat cream; pylon is a wide brick box to the
ground with a small disc and letter ticks, not a narrow sheet-metal blade
with vertical HYART over a palette; angled entrance is flat, marquee is a
plain slab without lettering/return; north shop/garage annex is modelled
inside the main walls so the rear one-storey annex in the rear photo is not
expressed; plaque, poster frames and planter are absent or token.

## Fixes

1. Lower the east wing to one storey (photo proportion) and confine lattice,
   pink panels and the 8 casements to the main theatre facade width; move the
   six second-storey east windows to the main block's east wall.
2. Rebuild the lattice as diagonal diamond members in turquoise over a
   distinctly pink panel band; make the lower 12 ft rhyolite a variegated
   stone tone, not cream trim.
3. Rebuild the pylon as a narrow sheet-metal blade at the west facade end,
   palette disc below legible vertical HYART lettering, height checked
   against the front photo (~twice facade height).
4. Model the angled entrance recess with 3 double doors + 6 transoms, west
   angled wall with 2 poster frames + stair door, and a marquee with fascia
   lettering/returns over it.
5. Express the north one-storey shop/garage annex as a lower rear mass with
   its rear windows, and keep fire doors E/W and the rear chimney from the
   rear photo.

## Re-judge (stage 5)

Independent judge, not the sculptor/fixer. Judged from cached Section 7/photos, README, prior JUDGE.md, stage-5 render.png and sculpt.py (triangulation/wireframe shards on brick/roof are render artifacts, not scored). Verified candidate.gltf is byte-identical to rounds/stage-5.gltf (md5 997049115e1bab2a1d576511edc0adb2).

Identity flag: correct — point-in-footprint, Overture name 'Hyart Theater'; east/north annex splits inside footprint estimated, anchor unverified.

| Category | Score /5 |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 4.0 |
| Mean | 3.3 |

Verdict: HELD

Pass-bar assessment: mean 3.3 <3.5, so fails despite no category <3 and footprint 4.0 >=3.

## Largest remaining discrepancy

The defining south facade is compressed/illegible in the top-down render: pink band + diagonal lattice read, but angled entrance, 3 double doors/6 transoms, marquee lettering/returns, rhyolite lower 12 ft, poster frames and pylon HYART/palette cannot be verified at this scale/angle; pale flat roof plane dominates and does not read as flat vinyl roof. Pylon is now a narrow blade but its lettering/palette order/scale remain token in render.

Stage-3 comparison: improved (3.0 to 3.3), not regressed. Prior fixes: (1) east annex lowered to 3.6 m, lattice/pink/8 casements confined to main facade, six east windows on main wall — addressed; (2) diagonal diamond lattice over pink, variegated rhyolite — lattice/pink addressed, rhyolite still weak/illegible; (3) narrow pylon blade ~14 m, vertical HYART over palette — addressed in code, token in render; (4) angled recess/doors/transoms/poster frames/stair door/marquee — in code, entrance still essentially flat and unverified visually; (5) north shop/garage lower rear mass, fire doors/chimney — addressed.

Regression/detail check: 8-casement/lattice rhythm regular, no upper openings invented on low annex, bay rhythm preserved; silhouette pylon/annexes evidence-based, no dormers; signage present as ticks, not legible HYART — detail shortfall, not unevidenced complexity.

Next fixes if HELD: re-render low south-east/south-west facade viewpoint at larger facade scale; make marquee fascia/returns, angled recess, rhyolite coursing and pylon HYART/palette legible; darken/neutralise flat vinyl roof vs pink band; verify pylon height and annex extents against photos.
