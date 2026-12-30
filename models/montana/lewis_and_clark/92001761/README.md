---
nrhp_ref: '92001761'
name: Porter Flats Apartments
state: montana
county: Lewis and Clark
city: Helena
address: 335 N. Ewing St.
gers_id: 4a76ff1a-51a6-43da-aa6a-9f4aabcab71f
status: finished
publishable: true
held_reason: null
lon: -112.03448055714286
lat: 46.58755542857143
eave_height_m: 5.32
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001761.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001761.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001761
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.03448055714286
  lat: 46.58755542857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000338f577b33025cc091a5c5cf354b4740f66a364536025cc072e206d7374b4740c6843d9237025cc02799e667344b474086b58c2f35025cc04bbdb89e324b4740f10f5b7a34025cc08cd42071344b47403f68870934025cc09eb5db2e344b4740338f577b33025cc091a5c5cf354b4740
  bbox:
  - -112.0346418
  - 46.5874823
  - -112.0343922
  - 46.5876416
  index_anchor_offset_m: 2.72
---

# 92001761 — Porter Flats Apartments (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/92001761.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "three-story building with common red brick veneer ... coursed stone foundation ... full daylight basement"
- "hipped roof, with gables that project over two matched octagonal bays"
- "central entry recessed between the octagonal bays ... wooden balconies are located on the second and third levels above the entry porch"
- "windows on the front face of each octagonal bay are paired ... segmental arches with drip moldings"
- "wide eaves with regularly-placed brackets"
- "Three windows on each floor are set in each side ... 1-over-1 sash"
- "addition to the back facade is sided with tin, impressed with a brick design"
- "back porch with a shed roof ... supported with chamfered columns"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/92001761 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001761.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001761.pdf

## Materials / palette

Red brick veneer (brick texture), coursed stone foundation (trim band; writer palette has no stone material), ribbed metal hipped roof (grey), dark sash. Trim cream in glTF; index notes trim painted blue 1989-91 — gap. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 10.3 m, total 12.3 m.
Eave 10.3/ridge 12.3 from 3 stories+daylight basement (index); Overture ML 5.32m rejected, flagged.

## Anchor

GERS `4a76ff1a-51a6-43da-aa6a-9f4aabcab71f`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0344806, 46.5875554 (`county index.yaml anchor`),
never the NRHP locator point. Local frame u at -27.7° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: main block + side/rear wing from footprint notch, daylight-basement band, two octagonal bay prisms proud of front, hipped roof + projecting bay gables.
2. **Iteration 2** (`iteration-2.png`): Openings/features: paired arched bay windows on 3 floors, recessed central entry + steps, stacked balcony slabs/columns, 3-per-floor side windows, rear addition windows and back porch.
3. **Iteration 3** (`iteration-3.png`): Refinement: balcony rails, eave brackets, drip-molding arch keystones, basement arched windows, vent pipes, porch columns.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- Garages (separate footprints) excluded.
- Historic vergeboard/finials/chimneys removed by nomination era, not modeled; vent pipes only.
- Trim colour cream (writer-fixed) vs blue in text.
- Rear addition extent follows footprint notch; interior apartment doors not modeled.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.

## Judge reviews

# JUDGE — 92001761 Porter Flats Apartments (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 4/3.5/4/4/4 = 3.90
- Largest fix (stage 4): Wing/rear 3-per-floor arched fenestration + entry sidelights added (stage 4).
- Final scores: 4/4/4/4/4 = 4.00
- Verdict: **PASS**
- Footprint: IoU 0.81, footprint coverage 1.00, overhang/porch over 42 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: 3-story red brick, hip+gables over octagonal bays, recessed entry, stacked balconies match photo/text; side windows segmental-arch approximated as arch.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/92001761 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001761.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001761.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
