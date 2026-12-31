---
nrhp_ref: '93001186'
name: Consolidated Royalty Building
state: wyoming
county: Natrona
city: Casper
address: 137--141 S. Center St.
gers_id: 19ae4323-ff6c-4fcd-85a4-fcddbf32ce01
status: finished
held_reason: null
footprint_problem: wrong-shape
lon: -106.324798475
lat: 42.849340725
eave_height_m: 17.6
total_height_m: 18.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001186.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001186.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001186
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.324798475
  lat: 42.849340725
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000530e1c86c5945ac054083fccb96c45405b56067acd945ac06b4a0dc8b96c4540c7962f79cd945ac0aa60f998b46c4540f4eed984c5945ac0fd5e549cb46c4540530e1c86c5945ac054083fccb96c4540
  bbox:
  - -106.3250413
  - 42.8492614
  - -106.3245556
  - 42.8494201
publishable: true
---

# 93001186 - Consolidated Royalty Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself and copies it to `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, cmp/hash-verified; rounds/stage-1..3 unchanged). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW view; east back also rendered and checked) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary (NPS sufficient). Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-REJUDGE** (stage 3 HELD, mean 3.40), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos from shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (1989/1993 Collier: west front with new windows, front+south side, front+north side, south side light courts). 1917-18 Garbutt & Weidner five-story brick commercial/early-skyscraper, double-H plan, two recessed light courts each on north and south sides, red brick west facade (Center St), lighter brick elsewhere, concrete post-and-beam sides/back. Ground altered: artificial-stone infill, three non-original entries, modern metal canopy, secondary terra cotta cornice above. Upper facade windows three sets of three with a single between triples (11/floor, floors 2-5), plain brick surrounds, recessed-brick spandrels below floors 3-5, white/green terra cotta at elaborate projecting cornice (dentil + egg-and-dart) topped by terra cotta screen; flat roof with HVAC. North partly obscured by 2-story neighbour; circular metal fire-escape stairs middle of back (east; text says 'back or west', facade is west per photos/address).

## Match decision / footprintProblem evidence

Top candidate 19ae4323 accepted: Overture-named 'Consolidated Royalty Building' (name-sim 1.00, 5.3 m). But **wrong-shape**: outline is a solid 39.6x17.5 m rectangle, light courts not cut. Double-H modelled inside the envelope (three cross bars + central spine); court evidence/basis: envelope 39.6x17.5 m is footprint-exact, courts modelled 9.0 m long (u) x 6.55 m deep from each side with a 4.4 m spine, photo-estimated from the south light-court photo — no court dimensions in the nomination summary, so court geometry remains provisional and footprint fit capped until measured evidence appears. Adjacent Rialto footprint e1f85e4e south and unnamed strips rejected as neighbours. Anchor unverified.

## Stages

1 Massing: double-H bars+spine, flat roofs. 2 Openings: west 11-window rhythm floors 2-5, ground entries/storefronts, north/south/court/east window rows, fire-escape landings east. 3 Materials: canopy, secondary+main cornices, brackets, terra cotta screen crest, spandrels, stone infill band, rooftop HVAC. 4 Judge gate: HELD mean 3.40 (massing 4.0, openings 3.5, features 3.0, materials 3.0, footprint 3.0). 5 Fix: terra cotta screen rebuilt pierced (bottom/top rails + posts with open gaps around bars and spine court edges, not a solid cream band); spandrels recessed brick (wall material, near-flush, not near-black accent); rooftop HVAC shrunk (~3x3 m, 0.5-0.7 m tall) and lightened to trim; canopy thinned (0.12 m) and shallowed; lighter side/back/court brick differentiated from red west facade (roof bucket recoloured light brick [0.62,0.46,0.35], also flat-roof gravel tone, overlaid on north/south/east/court walls); east fire escape rebuilt as open landings/posts/rails (east render checked, no longer a solid black tower). Massing, 11-window facade rhythm and court geometry unchanged. Render (SW + east) viewed: pierced screen, differentiated side brick, small light HVAC; no massing/opening regression vs stage 3.

## Palette / heights

Red-brown brick west facade [0.46,0.27,0.20], lighter brick sides/back/courts [0.62,0.46,0.35] (roof bucket, also flat-roof gravel tone), pale terra cotta trim/screen, dark glazing. Note render wall-texture wash pales the facade; colours scored as coded. Heights photo-estimated: cornice 17.6 m, screen 18.5 m.

## Gaps / unmodelled complex members

Egg-and-dart/dentil approximated; terra cotta screen pierced pattern approximated (posts/rails, not exact tracery); circular stair as open stacked landings; court dimensions provisional (basis above); interior marble out of scope. No Mapillary needed.

## Judge reviews

# Judge review — 93001186 Consolidated Royalty Building (Natrona County, WY)

Independent judge: a separate agent who did not sculpt this model, judging
stage 3 critically against the README's nomination Section 7 summary and
photo list, `sculpt.py`, `render.png` (SW), and `rounds/`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
candidate.gltf == rounds/stage-3.gltf verified identical (sha256
de92880d045aa4ea832fe7f9735520fc632639d6e8cd14f658d39063a01dfde8, cmp clean).
Pale wall wash in render is a render artifact; coded red-brown brick
[0.46,0.27,0.20] scored as coded.

| Category | Score |
|---|---:|
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 3.0 |
| **Mean** | **3.40** |

Verdict: **HELD** — pass-bar assessment: fails narrowly (mean 3.40 < 3.5;
no category < 3; footprint 3.0 meets its floor). Ship with honest quality
noted; one fix round should clear it.

## Evidence checked

README Section 7 summary + 1989/1993 Collier photo list (west front, front+
south side, front+north side, south side light courts): 1917-18 five-story
brick early-skyscraper, double-H plan with two recessed light courts each on
north and south sides, red brick west facade, lighter brick elsewhere,
concrete post-and-beam sides/back; ground altered with artificial-stone
infill, three non-original entries, modern metal canopy, secondary terra
cotta cornice; upper facade 11 windows/floor floors 2-5 (three triples with
singles between), recessed-brick spandrels below floors 3-5, white/green
terra cotta projecting cornice topped by terra cotta screen, flat roof with
HVAC, circular metal fire-escape stairs middle of east back.

## Identity check

Identity confirmed: chosen GERS 19ae4323-ff6c-4fcd-85a4-fcddbf32ce01 is
Overture-named 'Consolidated Royalty Building' (name-sim 1.00) at
137--141 S. Center St., envelope 39.6x17.5 m. But the outline is a solid
rectangle with light courts not cut; the double-H is modelled inside the
envelope with court depth/width photo-estimated and provisional. Envelope
fit is exact, court geometry unverified — hence footprint 3.0, not higher.
Anchor unverified.
footprintProblem: `wrong-shape` (single allowed value).

## Largest discrepancy

Stage-3 feature/material treatment of the facade crown and spandrels: the
terra cotta screen is a solid cream band (no screen pattern), spandrels are
near-black accent rectangles instead of recessed brick, and three oversized
black HVAC slabs dominate the roof in render. Secondary: lighter side/back
brick not differentiated from red facade brick (single wall material);
canopy is a heavy black slab; circular fire escape is stacked landings on
the unrendered east back; court/spine window rows are regularised inventions
within the documented plan.

## Regression / detail check

Stage 1 -> 2 -> 3: double-H bars+spine and flat roofs retained, light
courts read clearly in SW render; stage 2 adds the 11-window facade rhythm
floors 2-5, ground entries, court/side/east rows (regular rectangular sash
stay regular, no panelization shards, no invented arches); stage 3 adds
canopy, cornices, screen crest, spandrels, stone infill, HVAC without
massing regression, but with the over-complications counted above (HVAC
slabs, black spandrels). Silhouette vs photos: five-story flat-roofed block
with court notches and cornice/screen crest — correct in kind.

## Specific fixes for next round

1. Recolour spandrels recessed brick; give the screen crest a pierced/
   patterned treatment or thinner profile; shrink/lighten HVAC boxes.
2. Differentiate lighter side/back brick from red facade brick.
3. Thin the canopy; verify court depth/width against the south-side photo
   measurements and record the basis, to lift footprint above 3.0.
4. Render east back to judge the fire-escape landings against evidence.

## Re-judge (stage 5)

Independent re-judge: a separate agent who did not sculpt or fix this
model, judging stage 5 against the NPS nomination text/photos in the
shared Wyoming cache (Section 7 and the 1989/1993 Collier photo
sheet: west front, front+south side, front+north side, south side
light courts), README, `sculpt.py`, and `render.png` (SW; east back
checked in code, not rendered). candidate.gltf ==
rounds/stage-5.gltf verified by sha256
b319bf4de129e4537d47de19ee9bb63162d451fbff2aae920e72e4cd3d5200f0
(both files; stage 3 remains
de92880d045aa4ea832fe7f9735520fc632639d6e8cd14f658d39063a01dfde8).
Pale wall wash on the west facade in the render is a render
artifact; coded red-brown brick [0.46,0.27,0.20] scored as coded.

Evidence: 1917-18 five-story brick early-skyscraper, double-H plan
with two recessed light courts each on the north and south sides,
red brick west facade with lighter brick elsewhere and concrete
post-and-beam sides/back; ground floor altered with artificial-stone
infill, three non-original entries, modern metal canopy and a
secondary terra cotta cornice; upper facade 11 windows per floor on
floors 2-5 (three triples with singles between), recessed-brick
spandrels below floors 3-5, white/green terra cotta projecting
cornice (dentil and egg-and-dart) topped by a terra cotta screen,
flat roof with HVAC, circular metal fire-escape stairs at the middle
of the east back.

Identity: confirmed. GERS 19ae4323-ff6c-4fcd-85a4-fcddbf32ce01 is
Overture-named 'Consolidated Royalty Building' at 137--141 S. Center
St., envelope 39.6x17.5 m, but the outline is a solid rectangle with
the light courts not cut; the double-H is modelled inside the
envelope with court geometry (9.0 m long, 6.55 m deep, 4.4 m spine)
photo-estimated and provisional, with no court dimensions in the
nomination. Envelope fit is exact, court geometry unverified, so
footprint stays at 3.0. Anchor unverified.
footprintProblem: `wrong-shape` (single allowed value).

| Category | Score |
|---|---:|
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 3.0 |
| **Mean** | **3.60** |

Verdict: PASS — pass-bar assessment (mean >= 3.5, no category < 3,
footprint >= 3; ship-everything, quality noted honestly): mean 3.60
>= 3.5, every category >= 3, footprint 3.0 meets its floor exactly.
The pass is narrow and rests on the provisional court geometry
holding footprint at, not above, 3.0.

## Largest remaining discrepancy

The provisional light-court geometry inside the wrong-shape solid
rectangle: court depth/width are photo-estimated with no measured
basis in the nomination, which caps footprint at 3.0. Largest
modelling discrepancy: the pierced screen now reads as a regular
posts-and-rails rooftop railing run around every bar and spine edge
rather than the ornate terra cotta tracery crest in the photos, and
the concrete post-and-beam articulation of the sides/back is still
not differentiated from the lighter brick; the east fire escape is
open stacked landings/posts/rails in code, not the documented
circular stair, and remains unrendered.

Regression check vs stage 3 (HELD, mean 3.40): no regression.
Double-H bars+spine, flat roofs, court notches and the 11-window
facade rhythm on floors 2-5 are unchanged (regular rectangular sash
stay regular, no panelization shards, no invented arches; silhouette
still a five-story flat-roofed block with court notches and a
cornice/screen crest, no spire/statue-type error), and the overall
bounding box shrinks only slightly (canopy shallowed, HVAC lowered).
Stage 5 fixes the stage-3 faults: screen rebuilt pierced (rails and
posts with open gaps, no solid cream band), spandrels recessed brick
in the wall material near-flush instead of near-black accent, HVAC
shrunk to ~3x3 m and lightened to trim, canopy thinned to 0.12 m and
shallowed, and lighter side/back/court brick [0.62,0.46,0.35]
differentiated from the red west facade in code. Scores move
features 3.0->3.5 and materials 3.0->3.5; massing, openings and
footprint unchanged.
