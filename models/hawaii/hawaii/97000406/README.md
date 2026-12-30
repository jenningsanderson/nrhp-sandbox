---
nrhp_ref: '97000406'
name: A. J. Williamson House
state: hawaii
county: Hawaii
city: Hilo
address: 31 Halaulani Pl.
gers_id: 3b6aa140-6396-4bde-9413-8fa870e77577
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -155.0927653090909
lat: 19.733203890909092
eave_height_m: 5.6
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000406.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000406.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000406
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 9e281fb2-3f73-4f80-92dd-f4452e5ef1b5
  judge_agent: aa78388c-b528-442d-ab2e-ed74fe41e4d8
  fix_agent: 38ec9760-bff8-4020-ac6a-5475bba45c3c
  rejudge_agent: f6e98b4e-6892-47ac-bc27-a1009baccc75
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.0927653090909
  lat: 19.733203890909092
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000031804b5bf76263c036db2626b9bb3340f5053e50f86263c0640b9cc7bcbb33402ae8514cf96263c04ee6690aaebb3340ab76f28ef86263c0a24c593cabbb3340bc85bf70f86263c06ceba7ffacbb3340844df800f86263c067bede58abbb33407594de92f76263c01609b7c6b1bb3340e1eb10a4f76263c046e97706b2bb334031694249f76263c01f436c55b7bb33409fe57970f76263c09c78bdeab7bb334031804b5bf76263c036db2626b9bb3340
  bbox:
  - -155.0929319
  - 19.7330816
  - -155.0926863
  - 19.7333493
publishable: false
---

# 97000406 - A. J. Williamson House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

A. J. Williamson House (97000406), 31 Halaulani Pl, Hilo. Evidence: Craftsman/bungalow (1921),
basically one-story, 3184 sq ft, long rectangular plan, intersecting gables on triangular brackets,
coursed cut lava-rock foundation nearly one story high at front of sloping lot (battered, enlarged
under porch square columns, garage beneath porch), corrugated-metal roof, exposed rafters, vented
gable ends (two rectangular slat vents on front gable), horizontal boards at porch/gables, vertical
boards elsewhere, 1-over-1 casements, generous front porch/lanai (part enclosed 1957), angled
concrete entry stair, protruding entry bay with thin double doors. Maid's quarters (1941, L-shaped)
and carport are separate, not in footprint. Photos: front, side, interiors, rear (5) viewed.
Footprint 5.7 m from NRHP point, 433 m2 incl porch. Frame u at 63 deg, front = v- protrusion.
Anchor = ring vertex-mean. No args.

## Match decision / identity caveats

main house + lanai; maid quarters/carport separate; identity high (5.7 m, size). Overture footprint version 1 (hawaii-versions.json).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai features.
3. Materials/refinement: trim bands, awning/canopy/columns/steps, palette.

## Palette / heights

Eave 5.6 m, total 8.2 m. Lava foundation to ~2.2 m front, eave 5.6 m, cross-gable ridge 8.2 m.

## Gaps

See identity caveats above; undocumented rear/side fenestration is regular
inference, labelled as such for the judge. Photos digitized and viewed
for all five tranche-F buildings (see sculpt.py docstring).

## Stage 5 fix round (judge HELD, mean 3.00; re-judge pending)

Addressed judge's largest discrepancy first: roofs recomposed — cross gable
moved to the enclosed-lanai end bay (u=2.2..9.9, as in front photo), ridge
lowered to 7.4 m below the 7.9 m main ridge and ending at v=5.2 where it
dies into the main front slope (no triangle through the rear slope); porch
shed roof now only over the open lanai, subordinate to both gables. Lanai
built as bays: open section with recessed main wall, columns and rail;
enclosed section with horizontal-board bands and picture windows; entry bay
still protruding with sidelights. Angled entry stair re-aimed diagonally to
land at the deck/foundation edge. Foundation is stepped/battered lava-tone
accent with coursing lines and enlarged piers under porch columns (no longer
near-black); roof lightened to light corrugated metal. Added 1-over-1
casement muntins one-third from top, both cross-gable slat vents clear of
roof planes, triangular gable brackets, rafter tails; rear battens stop at a
stepped rear foundation. Total height updated to 7.9 m. Quality verdict
unchanged pending re-judge.

## Judge reviews

# Judge review — 97000406 A. J. Williamson House

Independent judge (did not sculpt). Evidence re-read: nomination
Section 7 (cached Text PDF) and Photos PDF (digitized, not text-only:
front, side, rear exterior views; interiors not relevant to the
model), `render.png`, plus 4-azimuth views re-rendered from
`candidate.gltf`, `sculpt.py`/`README.md` caveats. Note: the PNG
renderer ignores the wall base-color texture, so wall color was
judged from the sculpt palette plus roof/trim/accent in the glTF.

## Scores (0–5, pass = mean ≥ 3.5, none < 3, footprint ≥ 3)

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.00** |

**Verdict: HELD** (mean below 3.5).

## What matches

- Basically one-story long house on a near-one-story lava-rock
  foundation at the front, intersecting gables, generous front
  lanai with square columns, protruding entry with thin double doors
  and full-length sidelights, garage opening beneath the porch,
  gable slat vents, entry steps. The front azimuth is recognizably
  this house, and maid's quarters/carport are correctly excluded.

## Largest discrepancy

Roof composition and lanai construction. In the front photo the
prominent cross gable is at one end of the house over the enclosed
lanai bay, with the main gable running behind; in the model the
cross gable (u=-5…6) is centred on a 28 m main block and its planes,
the main gable, and the porch shed roof intersect as overlapping
slabs — from the rear azimuth a pale gable triangle pokes through
the main roof slope, and from the side the cross-gable ridge
(8.2 m, above the main ridge) reads as a separate pyramid. The
lanai is modelled as a solid-walled box (walls to 5.0 m) with
columns and rails applied in front of the solid wall, so the
open/enclosed porch depth in the photos is faked rather than built.

## Regression / detail pass

- Window regularity: openings are regular; front lanai windows are
  large dark rectangles without the 1-over-1 casement muntin
  (horizontal, one-third from top) or the picture-window/sliding
  bay rhythm in the text; rear windows are invented regular
  inference (7 across) and vertical battens run to the ground on
  the rear, where the foundation should step down with the slope.
- Silhouette details: only one of the two front gable slat vents
  reads (the other is swallowed by the porch/cross-gable roof
  planes); triangular brackets are generic bracket rows, not the
  prominent triangular gable brackets; entry stair is straight and
  centred, not the documented angled concrete stair matching the
  angled front door, and in some azimuths it floats detached from
  the foundation. Exposed rafter ends are not modelled.
- Materials: foundation accent is near-black uniform, vs coursed cut
  lava rock (grey-brown, battered, enlarged under porch columns);
  roof is grey-green vs light corrugated metal in the photos;
  horizontal porch/gable boards vs vertical boards elsewhere is not
  differentiated (battens are light trim everywhere).

## Footprint / identity caveats

Identity high (5.7 m from NRHP point, size), but the footprint is
433 m² including porch vs 3,184 sq ft (296 m²) house in the text,
and the model is two big rectangles (main 28 × 10.6 m + lanai
22.2 × 6.2 m) approximating an irregular polygon; steps project
beyond it. Anchor unverified.

## Specific fix instructions (next round)

1. Recompose the roofs: move the cross gable to the lanai end bay
   as photographed, lower it to intersect the main gable cleanly
   (valley lines, no triangle poking through the rear slope), and
   make the porch shed roof subordinate to both.
2. Build the lanai as open/enclosed bays: recessed wall, real
   columns carrying the porch roof, enclosed section with horizontal
   siding and picture windows; keep the entry bay protruding.
3. Angle the entry stair to match the door, land it on the lava
   foundation, and batter/enlarge the foundation under the porch
   columns in a coursed lava tone (not near-black).
4. Add casement muntins, both gable vents clear of roof planes,
   triangular gable brackets, and rafter tails; stop rear battens
   at a stepped foundation.

## Re-Judge (independent, stage-5 fix; did not sculpt or fix)

Evidence re-read: Section 7 continuation (digitized Text PDF, not
not-digitized) and Photos PDF (front, side, rear exteriors; interiors
ignored); `render.png`, 4-azimuth re-renders of `candidate.gltf`
(= stage-5, hash-verified) and of `rounds/stage-3.gltf`. Palette: wall
0.84/0.82/0.76, roof light corrugated 0.66/0.68/0.64, lava accent
0.40/0.34/0.28.

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.30** |

**Verdict: HELD** (mean < 3.5).

Fixes verified: cross gable moved to the enclosed-lanai end bay, ridge
lowered below the main ridge and dying into the front slope (no pale
triangle through the rear slope, cf. stage-3); porch shed subordinate
over the open lanai only; lanai built as open bays (recessed wall,
columns, rail) + enclosed horizontal-board section with picture
windows, entry bay still protruding; angled stair lands at the
foundation; both slat vents clear of roof planes; triangular brackets,
rafter tails, 1-over-1 muntins present; rear battens stop at the
stepped foundation. No window-regularity regression vs stage-3.

Largest remaining discrepancy: roof planes still intersect as
overlapping slabs around the cross-gable/porch-shed junction (visible
in front and side azimuths), and the foundation reads as dark
horizontal banding rather than coursed, battered cut lava rock enlarged
under the porch columns — the near-black stage-3 foundation is improved
in tone but the coursing lines over-darken it. Secondary: rear
fenestration invented, footprint (433 m2 incl. porch vs 296 m2 text)
still approximated by two rectangles. Next fix: clean valley geometry
at the roof junction and lighten/soften foundation coursing.
