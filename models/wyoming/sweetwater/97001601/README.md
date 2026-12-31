---
nrhp_ref: '97001601'
name: Slovenski Dom
state: wyoming
county: Sweetwater
city: Rock Springs
address: 513 Bridger Ave.
gers_id: a1e6c411-b1c4-4ea6-9e55-36912d4053b1
status: held
lon: -109.2211242
lat: 41.5914498
eave_height_m: 6.6
total_height_m: 10.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001601.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001601.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001601
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; oversize outline; nomination-scale hall centred on unverified
    anchor, setback assumed
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.2211242
  lat: 41.5914498
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000ed58b620254e5bc0fb1e9a1eb9cb4440c27174f0274e5bc006e1c09ab9cb4440685485ab284e5bc0d01a7222b0cb4440933bc7db254e5bc0c4584ba6afcb4440ed58b620254e5bc0fb1e9a1eb9cb4440
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; oversize outline; nomination-scale hall centred on unverified
  anchor, setback assumed
---

# 97001601 - Slovenski Dom

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script = stage 5). Rounds in `rounds/stage-1..3.gltf`
plus `stage-5.gltf`; candidate hash = stage-5 hash (verified, see below).
`render.png` re-rendered with `pipeline/render_gltf_png.py` (isometric,
front+side) and visually compared with the 1997 nomination photos
(front, NW, NE). No generic generator, no photo textures.
Status: **HELD stage-3 (mean 2.7) / stage-5 PENDING-REJUDGE**.

## Evidence

Section 7 + Photos PDF viewed. 1913 Slovenian National Home: 2-storey frame,
asbestos shingle siding over shiplap, T-lock asphalt gable roof, 2 brick
chimneys, 3-over-1 double-hung windows, banked front windows 2nd/attic,
painted 'Slovenski Dom' sign between floors, recessed gable-end porch with
square columns/carved capitals/flared cornice, 3 concrete steps, hall
54'6 x 41', stage north end, boarded north/stage windows + rear loading
opening, small exterior doors either side at north end with landings.

## Match decision / footprintProblem

Accepted named candidate 'Slovenski Dom' (score 49.0, 16.0 m).
footprintProblem: **too-big** — footprint 14.4x32.2 m (47x106 ft, 466 m2)
vs 41 ft hall width / 69 ft basement. Stage 5 rebuilds INSIDE it at
nomination scale, centred on the anchor: width 12.6 m (41 ft + walls),
length 21.9 m (69 ft basement interior + walls; also 54.5 ft hall +
~18 ft front-room depth). Anchor unverified; too-big flag retained until
re-judge finds footprint fit honestly >= 3.

## Stages

1 long gabled hall block; 2 porch/banked+side windows/doors; 3 sign band,
chimneys, siding courses. Stage-3 judge: HELD, mean 2.7
(massing 2.5, openings 2.5, features 3.0, materials 3.5, footprint 2.0);
largest discrepancy = oversize plan modelled literally.
5 (fix): nomination-scale plan (above); side fenestration reworked
(small front upper windows, 3 spaced tall hall windows, boarded stage
window, north side door + landing each side); rear = boarded loading
opening + boarded windows (invented 3-window grid removed); porch
recessed with square columns/capitals/bases + two-step flared cornice;
sign rebuilt as legible SLOVENSKI DOM pixel-letter geometry; chimneys
dark brick material, repositioned/rescaled; siding accent bands removed
(clapboard texture + corner boards/eave trim instead); eave/ridge
6.6/10.7 m re-proportioned to the corrected plan.

## Regression / detail check

Openings regular within each type (banked front rhythm, spaced hall
windows); no unevidenced complexity added; silhouette = single steep
gable, 2 chimneys, no dormers (none in evidence); boarded openings are
plain wall panels, not glazed windows. Render compared with front/NW/NE
photos: compact gable-front hall, porch/sign/banked windows read.

## Palette / heights

Pale grey-beige shingle siding, dark asphalt roof, white trim, dark brick
chimneys. Heights by photo proportion on corrected plan.

## Gaps / unmodelled

Sign letters are block pixel geometry (legible, not painted script);
interior hall/stage unmodelled; exact side-window counts regularised
from photos; placement centred in oversize footprint is approximate.

## Judge reviews

# 97001601 Slovenski Dom — Stage 3 Judge Review

Independent judge: I am not the sculptor; this is a separate critical review of the stage-3 candidate against cached nomination Section 7 and photos, README, render.png, and sculpt.py. Verified `candidate.gltf` is byte-identical to `rounds/stage-3.gltf` (md5 4dd34e5d61b9a7460f15ae1899fd3629). Render triangulation/X-panel lines were not counted as geometry.

## Evidence summary
Section 7/photos: 1913 Slovenian National Home, two-storey frame hall on concrete foundation/full basement, asbestos shingle siding over shiplap, T-lock asphalt gable roof, two brick chimneys, 3-over-1 double-hung windows, banked front windows on second/third floors, painted 'Slovenski Dom' sign between floors, recessed gable-end porch with square columns/carved capitals/flared cornice. Main hall is 54'6" x 41', stage at the north end, basement 69 ft long; small exterior doors at either side of the north end. Photos show a compact gable-front hall, not an exceptionally long barn-like block, with sparser side fenestration: small upper windows toward the front and taller hall windows spaced along the side.

Identity flag: correct
footprintProblem: too-big

The named candidate at 513 Bridger Ave. supports identity, but the footprint modelled literally is 14.4x32.2 m (47x106 ft, 466 m2) against a 41 ft hall width and a 69 ft basement length — oversize in both plan dimensions. A merged/oversize footprint must not be passed on component appearance.

| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 2.5 |
| Features | 3.0 |
| Materials | 3.5 |
| Footprint | 2.0 |
| Mean | 2.7 |

Verdict: HELD

Pass-bar assessment: fails — mean 2.7 < 3.5, Massing/Openings/Footprint < 3, and footprint 2.0 < 3.

## Largest discrepancy
Plan scale/proportion: modelling the oversize ML outline literally makes the hall too wide and far too long, so the gable front, roof span, side-wall rhythm and porch all read stretched compared with the nomination dimensions and photos. This is a footprint-fit failure first, not a detailing failure.

## Other discrepancies
- Side elevations have seven uniform tall windows per side (1.5–4.6 m) plus a north door; photos/text support a more varied pattern of front-room small windows, tall hall windows, boarded north/stage windows and north-end side doors.
- Front banked windows are present but the porch is a protruding recess block with only two thin columns, token capitals and a slab cornice; the recessed porch depth, column count/spacing and flared cornice do not match the front photo.
- Sign is a blank accent band with tick letters, not legible 'Slovenski Dom' painted lettering between floors.
- Chimneys are pale wall-coloured blocks rather than brick, and their heights/positions are approximate; siding courses are four accent bands rather than shingle siding, though pale grey-beige/dark asphalt/white trim palette is plausible.
- Rear elevation is invented with three tall windows; north stage/loading opening and boarded windows are absent.
- Eave/ridge heights are photo-proportioned from the oversize plan, compounding the stretched silhouette.

## Fixes
1. Rebuild inside the footprint at nomination scale: about 12.5 m hall width and a length reconciled from 54'6" hall + foyer/front rooms + stage and 69 ft basement, documenting the derivation; keep too-big held status until footprint fit is honestly >=3.
2. Rework side fenestration from photos: small front upper windows, spaced tall hall windows, boarded north/stage openings, and north-end side doors with steps/landings.
3. Deepen/recess the front porch, correct square columns/capitals/flared cornice, and make the painted sign legible as geometry/lettering.
4. Make chimneys brick, refine shingle siding/eave trim, and correct rear/north elevation instead of a regularised three-window wall.
5. Re-render front, front+side and side views matching the 1997 nomination photos for re-judging.

## Re-judge (stage 5)

Independent critical re-judge (not the sculptor/fixer) against SKILL.md judge
loop, README, sculpt.py, render.png, and cached nomination Section 7/photos.
Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf`
(md5 57a43eff69d1185b42f8d7d1b39dd4e5). Render triangulation/X-panel lines
were not counted as geometry or window muntins.

Identity flag: correct
footprintProblem: too-big

The named candidate at 513 Bridger Ave. supports identity, and the model is
now built at nomination scale (12.6 x 21.9 m) inside the 14.4 x 32.2 m
Overture outline. That fixes the building's own proportions but not its
rooting: it is centred on an unverified anchor inside an oversize outline,
so its front wall sits roughly 5 m inside the outline's front edge if that
edge is the true street frontage, and its along-length position could be
off by metres. A correct-size building floating centred in a too-big
footprint is not yet an honestly rooted footprint fit.

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 3.0 |

Verdict: HELD

Pass-bar assessment: fails — mean 3.0 < 3.5 and footprint 2.5 < 3, though
no other category is below 3. The too-big flag is retained.

## Largest remaining discrepancy

Placement within the oversize footprint: the nomination-scale hall is
centred in a 32.2 m outline with an unverified anchor, so where the
building actually sits on its lot — especially the gable front's setback
from Bridger Ave. and the rear wall's position — is assumed, not evidenced.
Until the front/rear alignment is verified against the outline, address
frontage, or imagery, footprint fit cannot honestly reach 3, however much
better the building itself now reads.

Improved vs stage 3: yes, mean 2.7 → 3.0; no category regressed. Per-fix:
(1) nomination-scale plan — done and effective: width/length, roof span and
side-wall rhythm now match the 41 ft hall / 69 ft basement derivation and
the compact gable-front photos; placement inside the outline remains the
open half of this fix. (2) side fenestration — done: small front upper
windows, three spaced tall hall windows, boarded stage panel and north-end
side door with landing each side replace the seven uniform windows; counts
are regularised and the small upper windows read slightly tall. (3) porch
and sign — partial: square columns with capitals/bases and a two-step
flared cornice are present, but the porch still reads as a shallow
protruding entablature rather than a recessed bay (door recess barely
legible in render), and the pixel-letter SLOVENSKI DOM sign is present in
geometry yet too small/thin to read as the large painted sign in the front
photo. (4) chimneys/siding/rear — partial: rear invented window grid is
gone (boarded loading opening + boarded windows, correct in kind), but
chimneys use the dark roof material so brick does not read, they rise only
~0.75 m above the ridge versus the taller stacks in photos, and shingle
siding courses do not read — walls are flat pale beige with corner boards,
roof browner than the dark asphalt in photos. (5) re-render — front+side
isometric only; no straight front or side view matching the nomination
photos was supplied, so sign legibility and porch recess could not be
verified head-on.

Regression/detail check: no regression — openings are regular within each
type (banked front 5 + outer pair, attic pair in code, spaced hall
windows), no unevidenced complexity was added, boarded openings are plain
panels not glazed windows, and the silhouette is a single steep gable with
two chimneys and no dormers/finials, matching the photos. Detail gaps:
3-over-1 sash pattern does not read, attic pair collapses to one visible
window at render angle, sign lettering is token-scale.

Next fixes if HELD: (1) verify placement — align the model to evidenced
frontage/outline edges (which end of the oversize outline is real, front
setback from Bridger Ave.) instead of centring, and record the evidence;
only then can footprint fit be re-scored. (2) Enlarge/thicken the sign
lettering to photo scale and deepen the porch recess so the double door
reads behind the columns. (3) Give chimneys a distinct brick material and
photo-proportioned height above ridge; darken roof toward asphalt grey and
make shingle siding courses read. (4) Supply straight front and side
renders matching the 1997 photos for the next re-judge.
