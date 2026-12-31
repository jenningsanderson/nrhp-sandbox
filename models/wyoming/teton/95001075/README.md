---
nrhp_ref: '95001075'
name: Van Vleck House and Barn
state: wyoming
county: Teton
city: Jackson
address: 135 E. Broadway
gers_id: 9f5633d2-7a19-413b-ae1f-02b89bb69b87
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: 'one-of-several; barn-no-footprint: house split across two footprints
  (named Cafe Genevieve west + unnamed east log wing), no candidate is the barn 42
  yd south (next candidate is a 1790 m2 modern block), barn modelled at the nomination
  relative position with no GERS claimed, placement inferred/unverified'
footprint_evidence: candidate 9f5633d2 'Cafe Genevieve' (8.6 m from NRHP point, 118.9
  m2, OSM) 8.8x13.6 m west log house; candidate e4a5972f unnamed (9.5 m, 109.6 m2,
  height 3.83 m, OSM+Microsoft ML Buildings) 7.1x16.3 m east log wing 4.7 m east;
  documented house 36x60 ft L-shaped, barn 29'9"x27'8" 42 yd behind at 130 E. Deloney
lon: -110.7601898
lat: 43.4797591
eave_height_m: 3.3
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001075.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001075.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001075
sculpt: sculpt.py
anchor:
  lon: -110.7601898
  lat: 43.4797591
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json)
  version: 1
  wkb: 01030000000100000005000000abc2b00da6b05bc0f9b770c56abd4540b01d8cd8a7b05bc005c24eb16abd4540277f9cd5a7b05bc0aeb607c666bd45403461a010a6b05bc03139ffc066bd4540abc2b00da6b05bc0f9b770c56abd4540
  bbox:
  - -110.7602445
  - 43.4796983
  - -110.7601351
  - 43.4798209
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
gers_ids:
- 9f5633d2-7a19-413b-ae1f-02b89bb69b87
- e4a5972f-b94d-4733-b259-f06cb75ca3a8
---

# 95001075 - Van Vleck House and Barn

Bespoke sculpting script `sculpt.py` (clean standalone final model; no arguments, writes `candidate.gltf` beside itself; `rounds/stage-5.gltf` is a byte-identical copy, sha256 `3433dee5dba1d5d9a6ecbb7ab15542bff6464464468d0a045bc7acb50e4dd1cb`; stages 1-3 retained in `rounds/`). Rendered fresh with `pipeline/manual/render_fit.py` (`render.png`, northeast: L-shaped house front/porch, barn south side and east gable behind; south view also checked during the fix) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE not touched. Status: **PENDING-REJUDGE**, publishable false. The barn's inferred placement and no-GERS flag are kept.

## Evidence (nomination Section 7 continuation sheets read; photos viewed)

Text+Photos fetched cache-first sequentially with pauses to the shared Wyoming NPS cache 2026-12-31 (no 429). House: small one-storey L-shaped log cabin, 36x60 ft overall, peeled horizontal logs with cement daubing, square-notched corners with cornerboards, brown stain, asymmetrical facade (two windows left of the four-panel front door, one right), 1/1 double-hung windows with plain moulding and lugsills, covered front porch/deck with log balusters, west deck, medium-pitch hip roof in brown asphalt shingles (front hip intersected by rear hip), crown-moulded soffit, two scroll metal ridge ornaments, two brick chimneys. Barn: 42 yd behind the house at 130 E. Deloney, 29'9"x27'8", two-storey wood-frame, narrow novelty siding, painted barn red, steep gable roof (wood shingles south, rolled asphalt north), rolling doors east/west, man doors, 6/6 windows east/south, hinged hay-loft doors except west, east hay window with pulley, central brick ridge chimney. Photos viewed: house north front/NW/NE/SE/SW/south, barn NE/NW/west.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[95001075]: two footprints used — 9f5633d2-7a19-413b-ae1f-02b89bb69b87 v1 named "Cafe Genevieve" (OpenStreetMap, 118.9 m2, score 31.4, 8.6 m from NRHP point), the west log house, and e4a5972f-b94d-4733-b259-f06cb75ca3a8 v3 unnamed (OpenStreetMap + Microsoft ML Buildings, 109.6 m2, height 3.83 m, score 30.5, 9.5 m), the east log wing/addition, its centre 12.6 m east and 3.6 m north of the house anchor. Stage 3 modelled the two footprints as separate parallel bars with a deck in the 4.7 m gap; stage 5 joins them into one documented L-shaped cabin (front leg across the north, rear leg at the west, ~36x60 ft bounding box inside the combined outlines), so parts of each outline are not filled. No candidate is the barn: the next candidate south (014dc909, 1790.1 m2) is a modern block, so the barn is modelled at the nomination's relative position, 42 yd (38 m) south of the house, at its documented 9.07x8.43 m size, with no GERS claimed and placement inferred/unverified. footprintProblem: `one-of-several; barn-no-footprint` (see front matter). Anchor is the house footprint ring vertex-mean, unverified.

## Stages

1 Massing: west log house with hip roof and covered north porch inside its outline, east log wing with low hip, deck in the gap, red barn south at the documented offset with steep gable. 2 Openings/features: asymmetrical house facade and panelled door, 1/1 windows on house/wing, two brick house chimneys; barn rolling/man/hay-loft doors, 6/6 windows, hay pulley arm, ridge chimney. 3 Materials: log coursing and cornerboards, porch/deck rails, soffit bands, scroll ridge ornaments, novelty-siding lines and floor band on the barn. 4 Judge gate: independent judge FAIL, mean 2.50; largest discrepancies were the house reading as two parallel bars rather than one L-shaped cabin with legible porch/facade, near-flat hip roofs with oversized chimneys, the barn's blank south side with a window glyph on the roof slope, and monotone materials. 5 Fix: one L-shaped cabin with full-width covered front porch, log-baluster rails and asymmetrical facade (two windows left of the four-panel wood door, one right, door no longer red); medium-pitch intersecting front/rear hips, smaller brick chimneys, scroll ornaments kept; barn south 6/6 window, small later window and hay-loft door placed on the wall below the eave (roof glyph removed), hay doors east/north/south and none west, east hay window with pulley, X-braced rolling doors; pale cement-daubing bands, cornerboards and stronger novelty-siding contrast. Render viewed: single L log cabin with porch and the red barn's south/east faces read against the photos. Not re-judged.

## Palette / heights

Brown-stained logs with pale cement daubing (wall texture carries the log colour), brown asphalt hip roofs, barn-red novelty siding (accent material), dark openings, pale trim/cornerboards. Heights estimated from photos (none documented): house eave 3.3 m, hip ridges 5.65 m; barn eave 5.6 m, ridge 9.0 m.

## Gaps

Barn placement inferred from the nomination offset only (no footprint; the modern block south may occupy its site); east wing's exact historic role (addition vs separate building) is not settled by the nomination; interior unmodelled. No Mapillary used.

## Judge reviews

# 95001075 — Van Vleck House and Barn — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 (incl. continuation sheets) and photos in the Wyoming
NPS cache (house north/NW/NE/SE/south, barn NE/NW/west), and compared
`render.png` (northeast: house/wing front, barn behind) against them.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`597cea8407765ea5e69f2de959bb5bb69bc971fbba89d11512aab53a9ab98276`, both).
`sculpt.py` `FOOTPRINTS` carries `9f5633d2-7a19-413b-ae1f-02b89bb69b87` v1
and `e4a5972f-b94d-4733-b259-f06cb75ca3a8` v3; the barn has no GERS.
footprintProblem: `one-of-several; barn-no-footprint` (barn placement
inferred from the nomination's 42 yd offset, unverified).

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 2.5 |
| Openings / bays | 2.5 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 2.0 |
| **Mean** | **2.50** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **House reads as two parallel bars, not one L-shaped cabin (largest
   fix).** Documented: one-storey L-shaped log house, 36×60 ft, front
   hip intersected by a rear hip, covered front porch/deck across the
   facade. The two footprints are modelled as separate long bars with
   a gap, the foreground east bar dominating; the L plan, the
   asymmetrical facade (two windows left of the four-panel door, one
   right) and the full-width porch are not legible — the porch is a
   small appendage at the far end. Join the bars into the documented
   L (deck in the gap is not enough), restore the facade rhythm and
   porch with log balusters across the front.
2. **Hip roofs too flat.** Medium-pitch hip in brown asphalt shingles
   in text and photos; both render roofs are near-flat dark slabs.
   Raise pitch, show front/rear hip intersection, crown-moulded
   soffit; shrink the two oversized red chimney stacks to brick
   chimneys straddling the ridge, keep the scroll ridge ornaments.
3. **Barn: blank long side and a window on the roof.** The steep
   gable, barn-red novelty siding, rolling/man doors on the gable end
   and central ridge chimney read correctly, but the visible long
   (south) side is blank where Section 7/photos have a 6/6 window,
   hinged hay-loft door and small later window — and a white window
   glyph sits on the roof slope. Move that window to the wall, add
   the documented south openings and east hay window/pulley; check
   hay-loft doors on all sides except west.
4. **Materials monotone.** Brown-stained logs with cement daubing and
   cornerboards, brown shingle roofs and barn red are the right
   palette, but the render is near-uniform dark brown/red: daubing,
   cornerboards and novelty-siding lines barely read, and the front
   door reads red. Lighten daubing/trim contrast; door is wood with
   four panels and a window.
5. **Footprint/placement honesty is correct but weak:** house split
   across two footprints, barn at the inferred 42 yd (38 m) offset
   with no GERS claimed. Keep the flags; do not present the barn
   position as verified. Re-render from the north front and the
   barn's east/west ends to check facade and rolling doors.

---

# 95001075 — Van Vleck House and Barn — Independent Stage-5 Re-judge

Independent critical judge (did not sculpt). Read repo `SKILL.md`, building
`README.md` and prior stage-3 judge above, nomination Section 7 continuation
sheets and photos in the Wyoming NPS cache (house north/NW/NE/SE/SW/south,
barn NE/NW/west), and compared `render.png` (northeast: house front/porch,
barn south side and east gable behind) against them.

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`3433dee5dba1d5d9a6ecbb7ab15542bff6464464468d0a045bc7acb50e4dd1cb`, both).
`sculpt.py` `FOOTPRINTS` carries `9f5633d2-7a19-413b-ae1f-02b89bb69b87` v1
and `e4a5972f-b94d-4733-b259-f06cb75ca3a8` v3; the barn has no GERS.
footprintProblem: `one-of-several; barn-no-footprint` — **barn placement is
inferred from the nomination's 42 yd offset only and is NOT verified; do not
present it as verified.**

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.00** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 6+).**

## Evidence / largest fixes

1. **House still reads as one long rectangular bar, not an L (largest fix).**
   Joining the two footprints removed the stage-3 parallel-bars gap, but the
   render is a single long hip-roofed rectangle: the documented L-shaped
   36x60 ft plan, front hip intersected by a rear hip, and rear leg are not
   legible, and the covered front porch is swallowed by one oversized hip
   plane. Break the roof/plan into front and rear legs with intersecting
   hips and a distinct porch overhang. Re-render from above/north to prove
   the L.
2. **Facade rhythm/door illegible.** The asymmetrical facade (two windows
   left of the four-panel wood door, one right) cannot be read: the render
   shows a row of similar dark windows and no identifiable door, and the
   porch rail reads as thin white railing, not 4-inch log balusters with a
   2x6 clap rail. Make the door panelled/legible, restore 2-left/1-right
   rhythm, thicken/darken balusters.
3. **Barn improved, details still off.** Steep gable, barn-red novelty
   siding, south 6/6 + small window, east X-braced rolling door and ridge
   chimney now read, and the roof-slope window glyph is gone. But the white
   floor band/cornerboards are over-prominent against the photos, hay-loft
   doors/east hay window with pulley are barely legible, and the chimney is
   a small red stub. Tone trim down, enlarge hay doors/pulley, size the
   brick chimney up.
4. **Materials are the gain:** brown-stained logs with pale cement daubing,
   brown asphalt hips and barn red now separate clearly. House chimneys and
   scroll ridge ornaments are present but tiny/red; make chimneys brick-
   proportioned and ornaments dark metal.
5. **Footprint/placement honesty correct but weak (caps the verdict):**
   house split across two footprints with parts of each outline unfilled,
   barn at the inferred 42 yd (38 m) offset with no GERS claimed. Keep all
   flags; barn placement must not be presented as verified.
