---
nrhp_ref: '81000610'
name: East Side School
state: wyoming
county: Albany
city: Laramie
address: 1948 Grand Avenue (Off U.S. 30)
gers_id: 72f53bb4-65e4-47ef-8c30-35fd5bfc267d
status: held
lon: -105.58786748
lat: 41.30922737
eave_height_m: 12.5
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000610.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000610.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000610
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprintProblem: merged outline, wings approximated inside it, courtyard kept open;
  wing heights vary, Overture 7.37 m is an average.
sculpt: sculpt.py
anchor:
  lon: -105.58786748
  lat: 41.30922737
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 3
  footprint_wkb_hex: 0103000000020000000c0000002310afeb97655ac072ed5575a0a744409940b6d1a5655ac0d11d6915a2a74440a5bdc117a6655ac05cd19cab9ca74440da401592a7655ac0b602f9c89ca74440fde54988a8655ac0fa48a5338ba7444036b5c766a2655ac0b9a1ce818aa74440eed75361a2655ac0723788d68aa744400a664cc19a655ac0a8dab80f8aa74440a64aef7698655ac00d8cbcac89a7444077b2e5a697655ac0c3a27d079aa744405307793d98655ac07cdc12149aa744402310afeb97655ac072ed5575a0a7444015000000bae1d28ca0655ac0a318c51792a74440ef4d1df5a1655ac0e507533992a74440e3fe23d3a1655ac01f2e39ee94a744409533cae9a1655ac007ec6af294a74440b3637ec9a1655ac018377f5d97a744401871a6aea1655ac059f8fa5a97a74440c5443987a1655ac0ab60af0b9aa74440797f1711a0655ac0dbb639df99a7444031a2a30ba0655ac03a1b97169aa74440c795c4a39e655ac0106ed7f099a7444085d448a69e655ac0b70e69af99a74440390f27309d655ac0e15f048d99a744402d1c52569d655ac06578a2da96a74440eb2cc4349d655ac07dba70d696a74440cdfc0f559d655ac04f289f7994a7444021297d7c9d655ac00d67237c94a74440a9de75919d655ac0743804d891a74440afdd2c149f655ac0bb2c81ef91a74440a3bc45169f655ac08042e2c391a74440e360808ea0655ac02c7299e491a74440bae1d28ca0655ac0a318c51792a74440
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
---

# 81000610 - East Side School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script builds stage 5 exactly, candidate ==
`rounds/stage-5.gltf`, byte-identical). Rounds in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement,
texture + wall colour from stage 3), `stage-5.gltf` (judge fixes). Rendered `render.png`. No generic
generator, no photo textures, no Overpass. Index/county README are the
coordinator's; not touched here. Status: **HELD at stage 3, stage-5 fixes applied, PENDING RE-JUDGE**.

## Evidence

Nomination Section 7 + Photos 1-11 viewed: 1878 3-storey block remodelled 1928 Gothic-Tudor (flat roof, full-height plaster panels, perpendicular window panels), 1928 L addition (battlements, crenellated parapets, simulated towers, Tudor-arch entrance with ogee stone panels + flanking buttressed towers, auditorium/gym), 1939 south/west additions, courtyard, brick + stone trim/coping, flat built-up roofs.

## Match decision

Footprint 72f53bb4 'Laramie Plains Civic Center' (rehabilitated use), 5,538 m2 merged complex with courtyard hole, 6.3 m from point, polygon overlap 0.98 - accepted as whole 1878/1928/1939 complex. footprintProblem: merged outline, wings approximated inside it, courtyard kept open; wing heights vary, Overture 7.37 m is an average.

## Stages

1 massing: four wings round courtyard, parapets, entrance tower + turrets, NW tower block. 2 openings: perpendicular window panels all outer + courtyard faces, auditorium gothic windows, Tudor-arch entrances. 3 materials: stone coping/crenellation, spandrel bands, ogee entrance panel, buttresses, plinth, steps. Candidate = stage 5 (see below), PENDING RE-JUDGE.

## Stage 5

5 judge fixes (HELD 3.00): main entrance explicit - recessed double doors under stepped four-centred Tudor arch, ogee stone panel series, deep stone cornice, large perpendicular window panel above under its own arch, flanking buttressed towers with stepped sloping copings, quoins, crenellated caps (`render-entrance.png`); perpendicular panels regularised bay by bay (boxed frame, 3 vertical lights, floor transoms) on outer and courtyard faces; 1878 east block full-height plaster panels with brick piers vs 1928 north brick-surround/plaster-spandrel reversal; wing heights varied (N 12.5, E 12.9, S 10.4, W 8.8 m) plus raised auditorium block and E/W crenellation. Candidate = stage 5, PENDING RE-JUDGE.

## Palette / heights

Dark red brick, light stone trim, dark glass/roof. Wings 8.8-12.9 m, auditorium block 14.75 m, entrance tower 15.2 m.

## Gaps

Per-wing bay counts/heights approximated from photos; Per-wing heights/bay counts still approximated; courtyard elevations plainer than photographed.

## Judge reviews

# Judge review — 81000610 East Side School

Independent judge: did not sculpt this model; touched only this `JUDGE.md`.
Evidence re-read: nomination Section 7 (NPS text PDF) and building README
evidence/match notes; stage-3 `render.png` viewed. No Overpass used.
Candidate verified byte-identical to stage 3:
`candidate.gltf` == `rounds/stage-3.gltf`
(sha256 2844c0be0e1903b42e8bda86bf6f4c9be93a6c31e21baeed0484d15a3eb07fbe).

## Identity

Accepted as the whole complex. Nomination: all of Block 212, Laramie
(1948 Grand Avenue); 1878 three-storey block remodelled in 1928 to
Gothic-Tudor (flat roof, full-height plaster panels simulating perpendicular
window panels), 1928 L-shaped addition with imitated battlements, crenellated
parapets, simulated towers, Tudor-arch main entrance with ogee stone panels
flanked by buttressed towers, auditorium/gymnasium, and 1939 additions.
README match: footprint GERS 72f53bb4-65e4-47ef-8c30-35fd5bfc267d
("Laramie Plains Civic Center", the rehabilitated use), 5,538 m2 merged
complex with courtyard hole, 6.3 m from point, polygon overlap 0.98.

Single allowed footprintProblem: merged outline, wings approximated inside it, courtyard kept open; wing heights vary, Overture 7.37 m is an average.

## Scores (stage 3)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features / identity details | 2.5 |
| Materials / colour | 3.0 |
| Footprint fit | 3.0 |

Mean: 3.00

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint >= 3;
ship-everything — shipped with quality noted, iterate while improving).

Render correctly keeps the courtyard open inside four flat-roofed brick wings
with crenellated parapet suggestion and an entrance-tower mass. But the
defining Gothic-Tudor identity is barely legible: the Tudor-arch entrance,
ogee stone panels and flanking buttressed towers do not read at this scale,
window panels are sparse/irregular rather than the documented perpendicular
vertical-light panels, the 1878 full-height plaster panels (brick/plaster
reversal between 1878 and 1928 work) are not differentiated — all wings read
as uniform brick — and wing heights look near-uniform despite the documented
variation.

## Largest remaining discrepancy

Identity features: the 1928 main-entrance composition (recessed doors under a
four-centred Tudor arch, ogee stone panel series, flanking buttressed towers)
and the perpendicular window-panel system are the nomination's distinctive
features, yet neither is recognisable in the stage-3 render; uniform brick
also erases the documented plaster-panel treatment.

Fixes for next round (not applied by judge): model/render the main entrance
elevation explicitly (Tudor arch, ogee panels, stone cornice, buttressed
towers with sloping copings); regularise perpendicular window panels bay by
bay on outer and courtyard faces; differentiate 1878 plaster panels from 1928
brick-surround panels; vary wing heights/parapets per the photos including
auditorium massing; re-judge.

## Independent stage-5 re-judge

Independent re-judge: did not sculpt or fix this model; appended only this
section to `JUDGE.md`. Evidence: repo `SKILL.md`/`README.md` judge rules,
this file's stage-3 verdict/fix list, building README stage-5 notes,
`render.png` + `render-entrance.png`, and nomination Section 7/photos from
the shared NPS cache (no fetch needed, no Overpass). Candidate verified
byte-identical to stage 5: `candidate.gltf` == `rounds/stage-5.gltf`
(sha256 1cdd4c7226e79b6e79ed716425ba8d5291d1d617474a23be110a5bf9d923efc0).

### Identity / footprintProblem

Identity accepted as the whole complex, unchanged: East Side School, 1948
Grand Avenue, Laramie; 1878 three-storey block remodelled in 1928 to
Gothic-Tudor with full-height plaster panels simulating perpendicular window
panels, 1928 L-shaped addition with imitated battlements, crenellated
parapets, simulated towers, Tudor-arch main entrance with ogee stone panels
flanked by buttressed towers, auditorium/gymnasium, and 1939 additions
around a courtyard. Footprint GERS 72f53bb4-65e4-47ef-8c30-35fd5bfc267d
("Laramie Plains Civic Center") remains the merged whole-complex outline
with the courtyard hole kept open.

footprintProblem: `too-big` (single allowed value). It is a merged complex
outline (5,538 m2) inside which the wings are approximated; wing heights
vary and the Overture height is only an average, so footprint fit is capped
until the outline is split/verified wing by wing.

### Scores (stage 5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features / identity details | 3.0 |
| Materials / colour | 3.0 |
| Footprint fit | 3.0 |

Mean: 3.10

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint >= 3;
held on mean). Ship-everything: shipped with quality noted; iterate up to
10 rounds while improving, do not withhold for scoring below the bar.

Stage-5 fixes land only partly at render scale: four flat-roofed wings keep
the courtyard open, wing heights now vary, crenellation bumps and an
entrance/tower mass are present, and tall perpendicular window strips are
more regular on outer and courtyard faces. But the defining entrance
composition — recessed doors under a four-centred Tudor arch, ogee stone
panel series, stone cornice, large panel above, flanking buttressed towers
with sloping copings — is still not legible in either render (it sits tiny
at the edge of `render-entrance.png`), the window panels read as narrow
sparse strips against the broad multi-light panels dominating the nomination
photos, and all wings still read as near-uniform red brick: the 1878
full-height plaster panels vs 1928 brick-surround/plaster-spandrel reversal
is not visible. Regression/detail check: a pale triangular roof patch at
the entrance/auditorium corner in `render-entrance.png` reads as a geometry
artifact against the documented flat built-up roofs and should be checked
next round; no other silhouette detail is credited beyond what renders show.

### Largest remaining discrepancy

Gothic-Tudor identity legibility: the Tudor-arch/ogee-panel/buttressed-tower
entrance and the broad perpendicular window-panel system with its
brick/plaster reversal — the nomination's distinctive features — remain
unrecognisable at render scale despite the stage-5 work.
