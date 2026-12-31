---
nrhp_ref: '86001536'
name: Old Main
state: wyoming
county: Albany
city: Laramie
address: University of Wyoming campus, Ninth St. and Ivinson Ave.
gers_id: 6b1d12fe-9c07-46f9-b3f4-450ee8812973
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: named candidate 6b1d12fe 'Old Main' (33.3 m from NRHP point, 839.3
  m2, height 13.43 m, OSM+Microsoft ML Buildings, polygon-overlap 1.00, name-sim 1.00)
  bbox 23.1x48.1 m vs documented 168 ft (51.2 m) wide; west-front projections/hyphen
  recesses track the outline
lon: -105.5839718
lat: 41.3123322
eave_height_m: 13.5
total_height_m: 19.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001536.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001536.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001536
sculpt: sculpt.py
anchor:
  lon: -105.5839718
  lat: 41.3123322
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000025000000227024d060655ac01d55f25602a8444087ab5ed960655ac02346747401a844403468e89f60655ac0d694bfd600a844408dc756e160655ac0ad5dc94400a84440bd62fcea60655ac0715fbd40ffa7444081ee265360655ac0b9252834ffa744406fc8505f60655ac0a84aa5e9fda7444022b53f0661655ac0f54311f7fda74440638dc41561655ac0c092ab58fca744400a2bba9a61655ac04f4d9363fca74440aa2281ab61655ac05c2f979efaa7444063a4cd2761655ac0cd74af93faa74440a57c523761655ac0c847e6ecf8a74440a5c409a760655ac0a4cd27e1f8a7444075406daf60655ac02e41a1f9f7a74440f247ac2061655ac0283cb203f8a74440da05de2461655ac0e7f0ff99f7a74440e654d74661655ac03aef5a9df7a744408d518d4d61655ac0a54929e8f6a744402eed2f1661655ac0b23f9afbf5a7444057c8016061655ac0a01c6041f5a74440bc033c6961655ac0124e0b5ef4a74440be26b5615e655ac012f2e615f4a74440d04c8b555e655ac0e2dddb3ef5a74440d0f0660d5e655ac03be12538f5a74440f4531c075e655ac0ca5356d3f5a74440ffe7305f5e655ac09acfb9dbf5a7444059eb7a585e655ac0763b5684f6a74440b83b6bb75d655ac0ffc23c75f6a744408fa5b4a35d655ac05117844df8a74440c4e9245b5d655ac0ab1ace46f8a744409b255c235d655ac07237e38ffda74440895baa775d655ac0aef36f97fda74440ee68d25c5d655ac01870e01f00a84440596144ec5d655ac065694c2d00a84440656b22d85d655ac0b2b8a40f02a84440227024d060655ac01d55f25602a84440
  bbox:
  - -105.5840863
  - 41.3121364
  - -105.5838097
  - 41.3125714
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001536 - Old Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` unchanged and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, NW/west front; SE/east-rear view also rendered and checked) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE** (stage 5 fix round after HELD 3.30), publishable false.

## Evidence (nomination Section 7 + continuation sheets read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 and its continuation sheets read, photos viewed (west front and north side looking SE, west facade looking NE, south and north facades, east rear facade, rear fire escape). Massive 2-1/2 story (four-story with high basement) rock-faced buff/reddish sandstone building, 168 ft wide x 63 ft high, Palladian plan: square central block, rectangular hyphens attached north and south, rectangular wings beyond each hyphen, bilaterally symmetrical, recessed and advanced facade planes; three-story central pavilion projecting on the west front with round-arch main entry (keystone, voussoirs, medallions, inscribed panel), large upper window with paired pilasters -- the original octagonal tower and spire were removed in 1916 and are NOT modelled, as the nomination-era building lacks them; stepped intersecting arches over the filled-in hyphen secondary entries, Tudor arches uniting second-story window groups, turquoise metal casement windows in the original openings, continuous dressed-stone sill/lintel bands, beveled watertable, prominent bracketed metal cornice, mansard roof with brown asphalt shingles over the main block and intersecting hips over hyphens and wings, pinnacled gables and dormers in the half story, chimneys. Lawns/trees are site features, not modelled.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[86001536] top candidate 6b1d12fe-9c07-46f9-b3f4-450ee8812973 v2 named "Old Main" (OpenStreetMap + Microsoft ML Buildings, 839.3 m2, height 13.43 m, score 61.7, polygon-overlap 1.00, name-sim 1.00) -- identity firm by name, overlap and plan; bbox 23.1x48.1 m against the documented 51.2 m width, and the outline's west projections/recesses track pavilion, hyphens and wings. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: central block, recessed hyphens, advanced north/south wings, projecting central pavilion, mansard/hip roofs, pinnacled wing gables with finials. 2 Openings/features: round-arch pavilion entry with steps, medallions and large upper window; west-front basement/first/second-story windows with Tudor-arch second story, filled hyphen entries with stepped arches above; east rear window rhythm and rear entry; north/south end windows; half-story dormers both slopes; chimneys. 3 Materials: watertable, sill/lintel and cornice bands, pavilion pilasters and brackets, wing corner quoin strips. Render (NW, west front + north side, matching the looking-SE nomination photo) viewed: Palladian massing, pavilion, arched turquoise windows and pinnacled gables read against the photos; stone texture carries the buff sandstone colour.

## Stage 5 (judge fix round)

Per JUDGE.md fixes: true bell mansard over the central block (top 17.7 m) with steeper intersecting hips over hyphens/wings (17.1 m) instead of one shallow hip lid on every block; pinnacled front wing gables enlarged with corner pinnacles and pinnacled end gables added per the south/north facade photos; half-story dormers enlarged (2.0x2.35 m), four on the west slope and five on the east; the central cone finial removed -- the octagonal tower/spire removed in 1916 remains deliberately NOT modelled and the pavilion gable is plain. Stonework strengthened: coursing lines, deeper beveled watertable, thicker sill/lintel bands, bracketed cornice front and rear, alternating wing quoins front and rear. Casements desaturated to a grey-turquoise metal tone and narrowed; Tudor-arch group bands with discs over the second-story groups; pavilion entry given voussoir wedges, keystone and inscribed panel. Rear depth extended toward the outline (central rear v=-12.4, wings -12.7, hyphens -10.4; outline rear reaches v=-13.55) and the rear fire escape modelled (platforms, rails, stair flights). Width reconciliation: modelled width remains 48.0 m, matching the 48.1 m outline bbox and explicitly inset from the documented 168 ft (51.2 m) rather than stretched beyond the footprint. Embedded FOOTPRINTS and ring-vertex-mean anchor unchanged. Pending re-judge.

## Palette / heights

Stage 5: buff/reddish rock-faced sandstone walls (stone texture carries the colour), brown asphalt mansard/hip roofs, desaturated grey-turquoise metal casement accent (per Section 7), pale dressed-stone trim. Heights: documented total 63 ft = 19.2 m (pinnacles); eave 13.5 m, mansard top 17.7 m estimated from photos/footprint height 13.43 m.

## Gaps / unmodelled complex members

Single-building listing; nothing else to model. Rear fire escape modelled at stage 5 in simplified form; inscribed panel/medallion lettering abstracted (panel + discs, no lettering); dormer count per slope inferred from photos. No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# JUDGE — 86001536 Old Main (Albany County, WY)

Independent judge (did not sculpt), stage 3, 2026-12-30. Evidence:
nomination Section 7 + continuation sheets and Photos viewed from
NPS cache (`86001536-Text.pdf` / `86001536-Photos.pdf`, sheet incl.
west front/north side, west facade, south and north facades, east
rear and fire escape), `render.png`, README and `sculpt.py` inspected
for hidden elevations. No sculpt/README edits; only this JUDGE.md
written. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything: HELD = below bar / iterate, not withheld.

Hash verified: `candidate.gltf` = `rounds/stage-3.gltf`,
sha256 `fe03ed5b514d1435a0b34d045e98312635e4aec729d3873fdbd7675808379c18`.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.0 | 3.0 | 3.5 | 3.30 | **HELD** |

## Identity / footprintProblem

Identity firm: named candidate `6b1d12fe-9c07-46f9-b3f4-450ee8812973`
"Old Main", polygon-overlap 1.00, name-sim 1.00, height 13.43 m,
33.3 m from NRHP point; west-front projections/hyphen recesses track
the outline. footprintProblem: `none` — single-building listing.
Caveat: outline bbox 23.1 x 48.1 m vs documented 168 ft (51.2 m)
width; modelled width is 48 m and total depth incl. pavilion ~20.9 m,
so the model sits inset from the documented width and the outline
depth. Anchor ring-vertex-mean, unverified.

## Evidence summary

Section 7: massive 2-1/2 story (four-story with high basement)
rock-faced buff/reddish sandstone, 168 ft wide x 63 ft high,
Palladian plan — square central block, rectangular hyphens north and
south, rectangular wings beyond each hyphen, bilateral symmetry,
recessed/advanced facade planes; three-story central pavilion on the
west front with round-arch main entry (keystone, voussoirs,
medallions, inscribed panel) and large upper window with paired
pilasters; original octagonal tower/spire removed 1916 and correctly
NOT modelled; stepped intersecting arches over filled hyphen
entries, Tudor arches uniting second-story window groups, turquoise
metal casements, continuous sill/lintel bands, beveled watertable,
prominent bracketed metal cornice, mansard roof (brown asphalt) over
main block with intersecting hips over hyphens/wings, pinnacled
gables and dormers in the half story, chimneys. Render (NW) shows
Palladian massing, projecting pavilion, arched turquoise windows and
pinnacled wing gables.

## Largest remaining discrepancy

Roof and stonework do not carry the building: every block gets the
same low hip roof, so the documented mansard over the main block
with intersecting hips over hyphens/wings reads as one shallow hip
lid, pinnacled gables/dormers are token cones and small dormers, and
the rock-faced coursed sandstone is flat uniform tan with thin trim
bands — the bracketed cornice, watertable, quoins and dressed-stone
bands barely register against the photos. Turquoise casements are
oversaturated tall slabs; Tudor-arch groupings and the pavilion's
arch/keystone/medallion detail are abstracted to discs and a plain
arch, and a central cone finial appears where the removed tower
should leave the pavilion gable plain.

## Specific fixes (next round, in order)

1. Roof: true mansard profile over the central block, intersecting
   hips over hyphens/wings at photo pitch; pinnacled gables and
   half-story dormers at photo scale/count on both slopes; remove
   or evidence the central cone finial.
2. Stone: rock-faced coursing/colour variation (buff/reddish),
   stronger watertable, sill/lintel bands, bracketed cornice with
   readable brackets, wing quoins.
3. Openings: desaturate turquoise to metal-casement tone, regular
   rectangular/arch heads per floor, Tudor-arch groupings legible,
   pavilion entry arch with keystone/voussoirs and inscribed panel
   proportioned to photos.
4. Reconcile width/depth with documented 51.2 m / outline bbox or
   record the inset explicitly; add rear fire escape or keep it
   recorded as unmodelled; re-render west-front and east-rear photo
   viewpoints.

## Re-judge (stage 5)

Independent re-judge (did not sculpt), 2026-12-31. Audit first:
`candidate.gltf` == `rounds/stage-5.gltf`, byte-identical, sha256
`8e203ec93ee3c521379b2bfd9716c1369b511e778fb42997a0aac688c3d79a53`.
Evidence: nomination Section 7 + continuation sheets re-read this
pass from NPS Text PDF (168 ft wide x 63 ft high, Palladian plan —
square central block, rectangular hyphens north/south, rectangular
wings beyond, bilateral symmetry, recessed/advanced planes; buff/
reddish rock-faced sandstone in courses, beveled dressed watertable,
continuous sill/lintel bands; three-story central pavilion with
round-arch entry, keystone, radiating voussoirs, medallions,
inscribed panel and large upper window with paired pilasters;
octagonal tower/spire removed 1916; stepped intersecting arches
over filled hyphen entries; four Tudor arches uniting second-story
window groups; turquoise metal casements in original openings;
pinnacled gables/dormers in the half story, prominent bracketed
metal cornice, mansard roof with brown asphalt shingles over the
main block and intersecting hips over hyphens/wings, chimneys).
Photos not extractable here, so no new photo claim is made. Also
`render.png` (NW/west front) viewed, `sculpt.py` and README
inspected for hidden elevations (east rear, fire escape) and
stage-5 changes. Pass bar: mean >= 3.5, no category < 3, footprint
fit >= 3. Ship-everything: shipped either way, verdict recorded
honestly.

Identity / footprintProblem: identity firm — named candidate
`6b1d12fe-9c07-46f9-b3f4-450ee8812973` "Old Main", polygon-overlap
1.00, name-sim 1.00, height 13.43 m, 33.3 m from NRHP point;
west-front projections/hyphen recesses track the outline.
footprintProblem: `none` (single allowed value; single-building
listing). Modelled width 48.0 m matches the 48.1 m outline bbox and
is explicitly inset from the documented 168 ft (51.2 m) rather than
stretched beyond the footprint; rear depth extended toward the
outline at stage 5. Anchor is the footprint ring vertex-mean,
unverified, never the NRHP point.

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 4.0 | 3.5 | 3.5 | 3.5 | 3.5 | 3.60 | **PASS** |

What improved: true bell mansard over the central block (top
17.7 m) with steeper intersecting hips over hyphens/wings (17.1 m)
replaces the single shallow hip lid; pinnacled front wing gables
enlarged with corner pinnacles and pinnacled end gables added;
half-story dormers enlarged on both slopes; central cone finial
removed — the tower/spire removed in 1916 remains deliberately not
modelled and the pavilion gable is plain, the correct silhouette;
stone coursing, deeper watertable, thicker sill/lintel bands,
bracketed cornice front/rear and alternating wing quoins now read
in the render; pavilion entry has voussoir wedges, keystone and
inscribed panel; rear fire escape modelled in code.

Largest remaining discrepancy: stonework and casements still carry
less than the photos — walls are flat uniform tan with coursing
lines rather than rock-faced buff/reddish variation, casements
remain tall, strongly teal slabs, Tudor-arch groupings and
medallion/inscription detail are abstracted to bands, discs and a
plain panel with no lettering, and dormer/pinnacle detail is still
small against the roof mass. These cap features/materials at 3.5
but do not drop any category below the bar.

Regression check (stage 3 -> 5): no regression or
over-complication — Palladian massing, pavilion and window rhythm
unchanged and regular, cone removal is a correction, rear-depth
extension moves toward the outline as intended. Publishable at
3.60; further rounds would target stone colour variation and
casement tone/proportion.
