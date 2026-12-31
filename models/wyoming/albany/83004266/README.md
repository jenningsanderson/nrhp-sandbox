---
nrhp_ref: '83004266'
name: St. Paulus Kirche
state: wyoming
county: Albany
city: Laramie
address: 602 Garfield
gers_id: ac159899-2530-47b5-9feb-873e6f03ff7b
status: finished
held_reason: null
lon: -105.589488
lat: 41.30964878
eave_height_m: 5.8
total_height_m: 16.2
footprintProblem: wrong-shape
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004266
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -105.589488
  lat: 41.30964878
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000002573d135b8655ac041b96ddfa3a744408e76dcf0bb655ac088090f3fa4a74440051d0824bc655ac0b3c23e4ba1a74440b45bcb64b8655ac0b43808dfa0a744402573d135b8655ac041b96ddfa3a74440
  bbox:
  - -105.5896082
  - 41.3095969
  - -105.5893683
  - 41.3096999
publishable: true
---

# 83004266 - St. Paulus Kirche

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round =
candidate, byte-identical verified). Renders are orthographic z-buffer views
matching the nomination photos (`render.png` NE cf. Photo 2, `render-nw.png`
NW cf. Photos 1/3), compared with the photos. No generic generator, no photo
textures, no Overpass. Index/county README are the coordinator's; not touched
here. Status: **HELD** (stage-3 judge mean 3.40), stage-5 fix round
**pending-rejudge**. Nomination Text+Photos PDFs fetched cache-first
sequentially with pauses from NPS pdfhost (200, no 429), Section 7 read,
photos viewed; Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7: 1.5-storey rectangular brick church at 6th and Garfield, square bell tower set into gable end on NW corner; lancet windows/doors, raised brick lancet heads ending in a cross, finished-stone sills, evenly spaced 3 on each side; double door at tower base with lancet transom/paired lancet tracery; circular stained glass on three tower sides in circular brick arch ending in a cross; gable-end circular window over grouping of three equal lancet windows; tower stepped/graded belt course, large lancet louvres above; tall witches-cap roof, simple cross, gablets on four sides joined to flared hipped corners; one-storey gabled brick east addition 1922, radiating brick arch basement door, paired lancet windows east.
- Photos 1-4,6,7 viewed: north facade tower right/west, 3 nave lancets, lower east addition left, tower door+steps, disc below louvre; west wall triple lancet + circular window; witches cap with gablets and cross.

## Match decision

Top candidate `ac159899` accepted: Overture name 'Saint Paul's United Church of Christ', 194.0 m2, 5.7 m from NRHP point, score 34.3. Footprint problem (wrong-shape): plain 19.1x10.2 m rectangle merging nave+tower+1922 addition, no internal breaks — internal divisions/heights taken from photos, modelled inside outline. Anchor unverified.

## Stages

1. Massing: nave block + gable roof, lower 1922 east addition, NW square tower, witches-cap pyramid with four gablets.
2. Openings/features: 3+3 nave lancets, west triple lancet + circular window, addition lancets/basement arch door, tower double door/transom/steps, circular stained glass N/W/E, lancet louvres N/W/E.
3. Materials/refinement: brick texture, stone foundation/sills, tower belt courses, brick chimneys, cross atop cap.
5. Judge fix round (below). Candidate = stage 5, pending-rejudge.

## Palette / heights

Red brick, dark roof/spire, blue-grey stained glass, pale stone trim. Nave eave 5.8 m ridge 9.3 m; addition eave 3.7 m ridge 6.0 m; tower 11.0 m, cap 15.4 m, cross 16.2 m (photo-proportioned).

## Gaps

- Raised brick lancet heads ending in crosses approximated by gothic openings; stained-glass tracery not modelled.
- Tower/addition internal breaks inferred within merged rectangular footprint.

## Stage 5 — fix round (2026-12-30, pending-rejudge)

Stage-3 judge (JUDGE.md, unedited): mean 3.40 HELD (4.0/3.0/3.5/3.5/3.0);
largest discrepancy fenestration fidelity. Fixes implemented by hand in
`sculpt.py`, largest first: (1) nave sides corrected to exactly three lancets
each (undocumented fourth south lancet removed); addition paired east lancets,
tower lancet louvres (slatted) and circular stained-glass discs rebuilt as
clean full lancet/disc geometry on all documented faces (tower N/W/E, west
triple lancet + gable circular window), as tiled protruding plates/triangles
with no overlapping backing fans — the stage-3 pinched triangles; wall
panelization fined to 0.75 m so openings stay legible in painter renders too.
(2) Tower double door readable: dark leaves with glazed upper/raised lower
panels, centre stile, lancet transom with paired tracery, six stone steps
with handrails; raised lancet heads with apex crosses and stone sills on
every lancet/disc. (3) Stone foundation band slimmed (0.85 -> 0.55 m, offset
0.10 -> 0.06), belt courses slimmed, witches-cap given a flared hipped skirt
and larger pale-trimmed gablets on four sides. Embedded FOOTPRINTS and the
footprint-ring vertex-mean anchor unchanged; wall texture still carries the
brick colour. Candidate = `rounds/stage-5.gltf` (byte-identical), stages 1-3
retained. Status **pending-rejudge**; verdict remains HELD until re-judged.

## Judge reviews

# Independent Judge — 83004266 St. Paulus Kirche, stage 3

Independent judge; did not sculpt. Evidence: README Section 7 summary
(nomination Text/Photos PDFs linked there), `render.png` viewed enlarged.
Candidate verified byte-identical to `rounds/stage-3.gltf`
(sha256 6a87f5086a70f21857c5e874aee087307f863a5d8041918733129d613e5641f5).
No Overpass used. Ship-everything: verdict records quality, not withholding.

Identity: confirmed — brick nave, NW square tower with witches-cap and
cross, lower 1922 east addition, lancet fenestration match the nomination.
Single allowed footprintProblem: plain 19.1x10.2 m rectangle merging nave,
NW tower and 1922 east addition with no internal breaks; internal
divisions/heights inferred from photos inside that outline. No second
footprint problem counted.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 4.0 | Nave gable, lower east addition, NW tower and tall cap read correctly with plausible heights. |
| Openings | 3.0 | Lancets present and legible, but render shows four on the visible nave side vs three per side in Section 7; addition paired lancets and tower louvre are pinched/mangled, circular stained glass not legible. |
| Features | 3.5 | Cross, small cap gablets, chimneys and belt-course intent present; raised brick lancet heads ending in crosses, tracery, tower double door/steps not readable in render. |
| Materials | 3.5 | Red brick, dark roof/cap, blue-grey glass and pale stone foundation/trim are right in palette; foundation band is chunky and surfaces flat. |
| Footprint | 3.0 | Stays within merged rectangle; tower/addition breaks are inferred, so fit is plausible but unverifiable from the outline alone. |
| **Mean** | **3.40** | |

**Verdict: HELD** — bar is mean >= 3.5, no category < 3, footprint >= 3.
No category below 3 and footprint = 3, but mean 3.40 < 3.5.

## Largest remaining discrepancy

Fenestration fidelity: the visible nave side carries four lancets where
Section 7 says three evenly spaced per side, and several openings
(addition pair, tower louvre/circular window) render as pinched triangles
rather than lancet/circular forms — the signature Gothic detail is the
weakest part of an otherwise convincing massing.

Fixes for next round:
1. Correct nave sides to exactly three lancets each; rebuild addition
   paired lancets and tower louvres/circular windows as clean, full
   lancet/disc geometry on all documented faces (N/W/E tower, west triple
   + circular window).
2. Make tower double door with lancet transom and steps, and raised brick
   lancet heads, readable at render scale.
3. Slim the stone foundation band and strengthen cap gablets/flared
   hipped corners.

## Re-judge (stage 5)

Independent re-judge; did not sculpt. Evidence read/seen: nomination
Section 7 in the NPS Text PDF (fetched paced, HTTP 200, no 429) and
nomination Photos 1-3 viewed (north elevation with three nave lancets,
tower door/steps and lower east addition; west triple lancet with
circular window above; tower louvres, circular windows, steep
witches-cap with white-trimmed gablets and cross); README stage-5 notes;
`render.png` (NE) and `render-nw.png` (NW) viewed. Candidate verified
byte-identical to `rounds/stage-5.gltf`
(sha256 2a35a7ad032f72e4094b75af66022a527676b5ca07af551303487ec23c022944).
No Overpass used. Ship-everything: verdict records quality, not withholding.

Identity: confirmed — 1.5-storey brick nave, NW square tower with
witches-cap and cross, lower 1922 east addition and lancet fenestration
match the nomination at 602 Garfield.
Single allowed footprintProblem: `wrong-shape` — plain 19.1x10.2 m
rectangle merging nave, NW tower and 1922 east addition with no internal
breaks; internal divisions/heights inferred from photos inside that
outline. No second footprint problem counted.

| Category | Score /5 | Basis |
|---|---:|---|
| Massing | 4.0 | Nave gable, lower east addition, NW tower and cap read correctly; cap remains broader and less steep than the photographed spire. |
| Openings | 3.5 | Exactly three nave lancets per side now, west triple lancet + circular window, paired addition lancets, slatted tower louvres and circular tower windows all legible; pale triangular lancet heads/crosses are exaggerated and disc glazing reads as a cross mullion, not stained glass. |
| Features | 4.0 | Tower double door with lancet transom/tracery, stone steps with handrails, belt courses, cap gablets, cross and chimneys now readable; gablets are flat pale triangles rather than roofed gablets joined to flared hipped corners. |
| Materials | 3.5 | Red brick, dark roof/cap, blue-grey glass and slimmed pale stone foundation/sills are right in palette; brickwork is flat and untextured at render scale. |
| Footprint | 3.0 | Stays within the merged rectangle; tower/addition breaks remain inferred, so fit is plausible but unverifiable from the outline alone. |
| **Mean** | **3.60** | |

**Verdict: PASS** — bar is mean >= 3.5, no category < 3, footprint >= 3;
mean 3.60, lowest category 3.0, footprint 3.0. Ship-everything noted.

Largest remaining discrepancy: the witches-cap — in the photos it is a
tall, steep, narrow spire with small white-trimmed gablets at its base,
while the model cap is a broader, shorter pyramid whose gablets read as
flat pale triangles pasted on the slopes; the exaggerated pale lancet
heads are the secondary tell.

Regression vs stage 3: none. Stage-3 mean 3.40 HELD
(4.0/3.0/3.5/3.5/3.0) → stage-5 mean 3.60 PASS (4.0/3.5/4.0/3.5/3.0):
the undocumented fourth nave lancet is gone, pinched openings are clean
lancet/disc geometry, the tower door/steps are readable, and the
foundation band is slimmed; massing, materials and footprint unchanged.
