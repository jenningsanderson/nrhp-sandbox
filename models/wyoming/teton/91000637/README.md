---
nrhp_ref: '91000637'
name: Lake Hotel
state: wyoming
county: Teton
city: Yellowstone National Park (YELL)
address: North side of Lake Yellowstone St.
gers_id: 4bae4796-29ff-468e-8cb8-15af014eba8d
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: named candidate 4bae4796 'Lake Yellowstone Hotel' (3.1 m from
  NRHP point, 5032.5 m2, height 4.75 m disregarded, OSM+Microsoft ML Buildings, name-sim
  0.62) bbox 220.7x77.8 m vs documented ~700 ft (213 m) facade; outline tracks solarium/porte-cochere
  projections, kitchen wing north and angled East Wing
lon: -110.4004442
lat: 44.5498921
eave_height_m: 11.0
total_height_m: 19.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000637.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000637.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000637
sculpt: sculpt.py
anchor:
  lon: -110.4004442
  lat: 44.5498921
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json)
  version: 2
  wkb: 0103000000010000003300000016b88663a7995bc0436beae170464640c1262147a9995bc05bdbca0171464640680cce3ba9995bc07f130a117046464068f228f0a9995bc07f130a117046464050c76306aa995bc0690bbe1f6d464640c69569eaab995bc0817b9e3f6d464640ae6aa400ac995bc0a68b039e6a464640fb1b599eac995bc09a53138e6a46464096253acbac995bc06db30ccc6546464030a24852ad995bc06db30ccc654646400c0ee5faad995bc0d883a4aa6446464000321933ae995bc09253e009624646407291d673ad995bc0da7ba7b860464640975c209caa995bc099ba2bbb6046464008bcdddca9995bc099ba2bbb604646400ed8d5e4a9995bc0a0f364485f464640ce39d3dfa6995bc09a92510a5f4646403a4ceabaa6995bc09f1b3ff960464640f903d48aa5995bc0f2eb87d8604646400553cdaca5995bc0d18371265c4646407009c03fa5995bc0b442eca75a4646406a6391cba4995bc0f64b1f155a4646409a609390a3995bc0dedb3ef559464640189c1c99a2995bc00d7448c55a46464030c7e182a2995bc0ac730cc85e46464025afce31a0995bc0be82d9a95e464640d2b0732ea0995bc0b83b6bb75d464640970e8c729f995bc06b42ffa95d464640eaf5dd639f995bc0dc73aac65c464640db5a159799995bc0d18371265c464640cf0b1c7599995bc0dbc35e286046464030794d5997995bc0dbc35e28604646408377a85c97995bc0b24ae9995e464640ef4d78ae94995bc0ca0281295e46464037e6d07d94995bc0f2333f4860464640411d458c8d995bc0ac730cc85e4646402f9ee6898c995bc0ff4355a75e46464088f7771181995bc0ddbb61365c464640a0af0fa180995bc0f2333f4860464640c07053a893995bc0cd936b0a644646402bf05f6a95995bc079c3222b6446464018c1b5c997995bc0b5dbd37a6446464071db08d597995bc0a9eb9ada63464640cdb458e59d995bc085fb123b6446464026cfabf09d995bc091eb4bdb6446464095d7a5a1a1995bc09d233ceb6446464007aa903ca1995bc077cb1f1d684646409a609390a3995bc09b73f04c684646404779419fa3995bc05b1a097e65464640bc9d3358a7995bc079ebfcdb6546464016b88663a7995bc0436beae170464640
  bbox:
  - -110.4012573
  - 44.5496203
  - -110.3984759
  - 44.5503237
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
publishable: false
---

# 91000637 - Lake Hotel

Bespoke sculpting script `sculpt.py` (clean standalone final model; no arguments, writes `candidate.gltf` beside itself; `rounds/stage-5.gltf` is a byte-identical copy, sha256 `3e10df53af4b1c3abbcd5250d0f40ab95343514a98c69175968127f052390a9e`; stages 1-3 retained in `rounds/`). Rendered fresh with `pipeline/manual/render_fit.py` (`render.png`, southwest/south facade; north elevation also rendered and checked during the fix) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE not touched. Status: **PENDING-REJUDGE**, publishable false.

## Evidence (nomination Section 7 + continuation sheets read; photos viewed)

Text+Photos fetched cache-first sequentially with pauses to the shared Wyoming NPS cache 2026-12-31 (no 429). Section 7: three-and-a-half-storey Colonial Revival hotel facing south over Lake Yellowstone, ~700 ft facade, gabled and flat roofs east-west; 1891 main block with shallow pavilions, 1903 full-height Roman Ionic porticoes (four fluted columns, entablature, equilateral pediment, lunette, third-floor balconies) and first east wing with a third portico; 1922-23 flat-roofed East Wing angling southeast, 25 bays of alternating wide/narrow windows, semicircular three-storey Tuscan portico, continuous beltcourse, pent roof; 1928 one-storey semi-octagonal Solarium and two-storey semi-octagonal Dining Room/West Wing; one-storey porte cochere on square columns; two-storey kitchen wing north, semi-octagonal lobby extension, gabled north wing, tall brick lobby chimney. Bright yellow narrow clapboard, white trim, black sash, wood-shingle roofs, plate-glass first floor, 18/18 upper sash, bull's-eye windows on the old East Wing, pedimented dormers. Photos viewed: dining portico from the south and the facade from the southwest; the remaining nomination photos are interiors.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[91000637] top candidate 4bae4796-29ff-468e-8cb8-15af014eba8d v2 named "Lake Yellowstone Hotel" (OpenStreetMap + Microsoft ML Buildings, 5032.5 m2, score 52.5, 3.1 m from NRHP point) — identity firm by name, position and plan; bbox 220.7x77.8 m against the documented 213 m facade, and the outline's projections/recesses track solarium, porte cochere, kitchen wing and the angled East Wing. Its 4.75 m height attribute is disregarded against the documented 3.5 storeys. footprintProblem: `none` (the single merged outline is the one hotel). Anchor is the footprint ring vertex-mean, unverified. Portico/solarium/porte-cochere subdivision inside the merged outline follows Section 7 order west-to-east and is approximate where the outline merges them.

## Stages

1 Massing: dining/west wing, kitchen wing stepping north, 1891 main block and old East Wing gabled ranges, north lobby semi-octagon and north wing, solarium, porte cochere, angled flat-roofed East Wing with semicircular portico, three Ionic porticoes with pediments and terraces. 2 Openings/features: south-facade bay rhythm on all ranges, dining bay windows, balconies and lunettes at the porticoes, bull's-eye windows, solarium glass, dormers, 25 alternating East Wing bays, rear/kitchen sash, brick lobby chimney. 3 Materials: white entablature/cornice and skirt bands, East Wing cornice and beltcourse along the angled facade, solarium/porte-cochere entablatures, terrace balustrades, cornice lintels, brackets. 4 Judge gate: independent judge FAIL, mean 3.20; largest discrepancies were undersized/flattened portico pediments, lunettes and balconies, the East Wing's plain dark slab crown and thin floating Tuscan portico, illegible solarium/dining semi-octagons, and muted olive-mustard colour. 5 Fix: taller portico pediments (17.8 m) with yellow tympana, white rake trim, enlarged lunettes and deeper balconies; East Wing white entablature, parapet, wood-shingle pent roof, strengthened beltcourse and exaggerated alternating wide/narrow bays on south, east and north faces, semicircular Tuscan portico given a massed entablature ring, terrace, two columns and two pilasters per Section 7; solarium five plate-glass planes and dining projecting bay windows glazed; brighter yellow wall texture with white trim; larger first-floor plate glass, larger pedimented dormers, taller lobby chimney (19.4 m), square-column porte cochere. Renders viewed south and north: porticoes/lunettes, solarium glass, East Wing crown/beltcourse/bays and north bays read against the photos and Section 7. Not re-judged.

## Palette / heights

Bright yellow clapboard (wall texture carries the colour), white Colonial Revival trim, dark wood-shingle roofs, near-black sash. Heights estimated from photos/storey count (none documented): eave 11.0 m, gable ridges 14.2-15.0 m, portico pediments 17.8 m, chimney 19.4 m.

## Gaps

Single-building listing; nothing else to model. Interior contributing spaces, fire escapes, service-area detail and exact portico bay positions inside the merged outline are simplified/approximate. No Mapillary needed; NPS text/photos were sufficient.

## Judge reviews

# 91000637 — Lake Hotel — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 (incl. continuation sheets) and photos in the Wyoming
NPS cache (dining portico from the south, facade from the southwest; the
rest are interiors), and compared `render.png` (southwest/south facade)
against them.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`9e551aa640ae9b0c638abcd9603de9686aae2511c75f37edfb64179d56b154ae`, both).
`sculpt.py` `FOOTPRINTS` carries `4bae4796-29ff-468e-8cb8-15af014eba8d` v2.
footprintProblem: `none`.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.20** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **Identity features are present but undersized/flattened (largest
   fix).** The three Roman Ionic porticoes, solarium, porte cochere and
   angled East Wing are all in the right west-to-east order, but the
   portico pediments read low and wide against the tall equilateral
   pediment, four fluted columns, lunette and third-floor balconies in
   Photo 1; balconies/lunette are a black dot at this scale. Raise the
   pediments, make lunette and balconies legible, keep four columns.
2. **East Wing crown and semicircular portico.** Section 7: full
   entablature with widely projecting cornice, parapet and wood-shingle
   pent roof, continuous beltcourse, 25 alternating wide/narrow bays,
   semicircular three-storey Tuscan portico. The render's wing is a
   plain dark flat slab with faint beltcourse, uniform black slit
   windows, and the portico is a thin floating disc on stilts. Add the
   white entablature/parapet/pent roof, strengthen the beltcourse and
   alternating bay widths, and give the semicircular portico a real
   entablature and terrace.
3. **Solarium and Dining/West Wing not legible as semi-octagons.** The
   one-storey semi-octagonal glass solarium west of the central
   portico reads as a small solid lean-to; the two-storey semi-octagonal
   dining wing at the west end is a plain dark-roofed block without its
   projecting bay windows. Model both semi-octagonal plans with
   plate-glass/sidelight/transom openings.
4. **Colour muted.** Documented bright yellow narrow clapboard with
   white Colonial Revival trim; the render is olive-mustard with
   grey-beige pediments/trim. Brighten the yellow, whiten the trim;
   dark wood-shingle roofs are correct.
5. **Smaller items:** first-floor plate glass should read larger than
   the 18/18 upper sash (currently uniform slits); dormers are gold
   specks, not pedimented dormers; the lobby chimney is a black stub,
   not the tall brick stack extending well above the roof; porte
   cochere canopy is over-long and stilt-like versus square columns.
   North/kitchen elevations are not verifiable from this render —
   re-render north and check.
6. Footprint is the strongest part: 220.7×77.8 m bbox against the
   documented ~700 ft (213 m) facade, projections tracking solarium,
   porte cochere and the angled East Wing. Keep.

---

# 91000637 — Lake Hotel — Independent Stage-5 Re-judge

Independent critical judge (did not sculpt). Read repo `SKILL.md`, building
`README.md` and prior stage-3 judge above, nomination Section 7 incl.
continuation sheets and photos in the Wyoming NPS cache (dining portico and
facade exteriors; rest interiors), and compared `render.png`
(southwest/south facade) against them.

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`3e10df53af4b1c3abbcd5250d0f40ab95343514a98c69175968127f052390a9e`, both).
`sculpt.py` `FOOTPRINTS` carries `4bae4796-29ff-468e-8cb8-15af014eba8d` v2.
footprintProblem: `none`.

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.30** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 6+).**

## Evidence / largest fixes

1. **Porticoes taller but lunette/balconies wrong scale (largest fix).** The
   three Roman Ionic porticoes now stand at a credible height in the right
   west-to-east order, but each lunette is an oversized black disc against
   the small semicircular lunette with radial muntins in Photo 1, columns
   read thin, and third-floor balconies remain illegible. Shrink/lighten
   lunettes, thicken columns, make balconies read.
2. **East Wing identity still faint.** White entablature/parapet, pent roof
   and beltcourse were added, yet at render scale the wing is still a long
   dark-crowned slab with near-uniform slit windows; the documented
   25 alternating wide/narrow bays and the semicircular three-storey Tuscan
   portico (here a tiny white nub) do not read. Exaggerate bay-width
   alternation and the semicircular portico's mass/columns/terrace further.
3. **Solarium/dining semi-octagons and porte cochere weak.** Solarium glass
   is present but reads as a dark solid block, the two-storey semi-octagonal
   dining wing's projecting bay windows are not legible, and the porte
   cochere is a long pale canopy on stilts rather than square columns under
   a full entablature. Facet/glaze both semi-octagons; square up the
   porte-cochere columns and shorten its visual span.
4. **Colour still muted.** Documented bright yellow narrow clapboard with
   white Colonial Revival trim; render remains mustard-olive with beige-grey
   trim/pediment tympana. Brighten yellow, whiten trim; dark wood-shingle
   roofs and taller brick lobby chimney are correct and should be kept.
5. **Openings/bays:** first-floor plate glass, dormers and bull's-eyes are
   present but small/uniform against Section 7 (plate glass vs 18/18 upper
   sash, pedimented dormers). Enlarge plate glass and dormers.
6. **Footprint remains the strength:** 220.7x77.8 m bbox vs documented
   ~700 ft (213 m) facade, projections tracking solarium, porte cochere,
   kitchen wing and angled East Wing. Keep; internal subdivision of the
   merged outline stays approximate.
