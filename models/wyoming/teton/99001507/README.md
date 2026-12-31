---
nrhp_ref: '99001507'
name: Wort Hotel
state: wyoming
county: Teton
city: Jackson
address: 50 N. Glenwood St.
gers_id: 9fa3689b-8fdd-48d0-a0fb-f04185ba46b5
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
footprint_evidence: top candidate 9fa3689b-8fdd-48d0-a0fb-f04185ba46b5 v2 named 'The
  Wort Hotel' (OpenStreetMap + Microsoft ML Buildings, 2353.4 m2, ML height 6.26 m,
  score 110.8, point-in-footprint, name-sim 0.83); identity firm but 41.4x56.6 m rectangle
  is the whole merged block, stage 5 modelled as continuous perimeter Tudor wings
  tight to all four street walls with the central infill suppressed to a low flat
  roof inside the outline
lon: -110.7633567
lat: 43.479961
eave_height_m: 7.2
total_height_m: 14.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001507
sculpt: sculpt.py
anchor:
  lon: -110.7633567
  lat: 43.479961
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000500000051ffb4acd6b05bc0255d33f966bd454021640fa3d6b05bc04c4343b577bd4540d537d5ffdeb05bc0463e54bf77bd45403b730f09dfb05bc01f58440367bd454051ffb4acd6b05bc0255d33f966bd4540
  bbox:
  - -110.763613
  - 43.479705
  - -110.7631004
  - 43.4802169
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001507 - Wort Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` and `rounds/stage-5.gltf`, byte-identical sha256 `b91617e499478710d3206bb882cb87381c0854622c4ea9d7b5648f45297f278b`; rounds/stage-1..3 preserved untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`, camera SSW matching the Broadway + Glenwood corner photo; NW/Deloney render also viewed) and visually compared with the nomination photos, re-viewed for stage 5. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **STAGE 5 PENDING RE-JUDGE** (stage-3 judge mean 2.40, footprint fit 2.0, too-big footprint held), publishable false.

## Evidence (nomination Section 7 continuation read; photos viewed)

Text+Photos fetched cache-first sequentially with pauses to the shared Wyoming NPS cache 2026-12-31 (200, no 429); Architectural Description continuation read, photos viewed (south main facade view NNE, SW corner, west side view north, north+west view SE, north+east gable/porte-cochere view south, Silver Dollar Bar/lobby interiors). Two stories above ground plus full basement at the SE corner of Broadway and Glenwood, rear facing Deloney Ave, alley east. Tudor/Swiss-Alpine eclectic: peaked roof line, gabled wall dormers, decorative half-timbers on second-story stucco, wood brackets at the break between second-floor stucco and first-floor brick; first floor orange-red brick with dark gray accent bricks, brick pilasters with cast-stone capitals on Broadway/Glenwood facades; synthetic slate roof, standing-seam metal on the Deloney side and lower Glenwood slope. Three wood-frame entry vestibules (two Broadway, one Glenwood) encase five original arched doorways; Glenwood main entry is a triple recessed sandstone arch with fanlight and sidelights, Broadway vestibules open to the Silver Dollar Bar; small diamond-paned leaded window on Broadway. Text notes the 1950 ground-floor protrusion and the 1980 fire rebuild in the original design, with the west upper facade extended over the protruding ground floor.

## Match decision / footprint_problem evidence

`wyoming-matches.json` records[99001507] top candidate `9fa3689b-8fdd-48d0-a0fb-f04185ba46b5` v2 named "The Wort Hotel" (OpenStreetMap + Microsoft ML Buildings, 2353.4 m2, ML height 6.26 m, score 110.8, point-in-footprint, name-similarity 0.83) -- identity firm. But the 41.4x56.6 m rectangle is the whole merged block (historic wings plus later infill/parking mass) and is too big for the 1941 roof spans seen in the photos, so stage 5 builds continuous perimeter Tudor wings tight to all four street walls (east wing added) under one continuous steep roof ring, with the central infill suppressed to a low flat roof with no street presence, not stretched to a single span. FOOTPRINTS/anchor preserved exactly; `too-big` and anchor-unverified stand. footprint_problem: `too-big` (single allowed value). Anchor is the footprint ring vertex-mean, unverified, never the NRHP point.

## Stages

1 Massing: three Tudor wings to 7.0 m eave with steep pitched roofs to 12.0 m ridge, lower hip-roofed east-central infill, Glenwood and two Broadway entry vestibules, south sign gable bay, two west stone gabled bays. 2 Openings/features: ground and upper window rhythm on all facades, gabled wall dormers on west/south/north slopes, arched vestibule entries, diamond-paned window, bay windows. 3 Materials: cream stucco upper story proud of the brick ground floor, dark half-timber strips and bands, brackets at the stucco/brick break, brick pilasters with stone capitals, stone vestibule facing, sign disc with abstract lettering bars, stone-bay facing. 4 Judge gate: mean 2.40 held (massing 2.5, openings 2.5, features 2.5, materials 2.5, footprint 2.0); disjoint wings/notched infill, roof and dormers undersized, stucco not dominant, entries/stone bays illegible, windows small/irregular. 5 Fix: continuous street walls on all four sides (east wing added, wings tight to the outline walls, central infill suppressed to a low flat roof); one continuous steep perimeter roof ring, ridge raised 12.0 to 14.4 m (eave 7.2 m); upper story rebuilt as actual cream-stucco volume proud of the brick with applied dark half-timber pattern at regular rhythm, bands and brackets, so stucco dominates as documented; tall gabled wall dormers (2.75 m gablets) breaking the eave in regular rhythm on Broadway/Glenwood/Deloney; vestibules enlarged and glazed (Glenwood triple arch, two Broadway double-arch), stone bays given full-height gabled stone volume with coursing bands, sign gable raised with disc/lettering; windows enlarged and regularised (ground 2.2 m with stone sills/headers, upper 1.8 m, even 6 m bays, pilasters moved between bays). Renders viewed SSW (continuous Broadway/Glenwood facades, stucco dominant, dormers/vestibules/stone bays legible) and NW (Deloney facade checked).

## Palette / heights

Orange-red brick ground floor (brick texture), dominant cream stucco upper with dark half-timber pattern, dark slate roof, dark window/timber accent, pale cast-stone trim/stone bays. ML height 6.26 m; eave 7.2 m and ridge 14.4 m estimated from photos (two stories plus very steep roof).

## Gaps / unmodelled complex members

Central infill is suppressed to a low flat roof inside the merged outline (porte-cochere opening on Deloney not separately modelled); its exact historic-vs-later split is not documented in Section 7. Sign lettering abstracted (disc + bars), fanlight/sidelight detail abstracted to arched entries, dark accent-brick pattern and standing-seam metal roof sections not separately modelled, interiors not modelled. No Mapillary used; NPS photos sufficient.

## Judge reviews

# 99001507 — Wort Hotel — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Architectural Description (Section 7 continuation) and photos in
the Wyoming NPS cache (Broadway/Glenwood main facades, Glenwood stone bays,
Deloney rear with sign gable and porte-cochère), and compared `render.png`
(SSW: Broadway + Glenwood) against them.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`3e068b6fe83c67ac55e9b3e8b6ac8cb63c964e37a0de121a49d7320f9b4b8a4d`, both).
`sculpt.py` `FOOTPRINTS` carries `9fa3689b-8fdd-48d0-a0fb-f04185ba46b5` v2.
footprintProblem: `too-big`.

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 2.5 |
| Openings / bays | 2.5 |
| Features | 2.5 |
| Materials / color | 2.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.40** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **Too-big merged footprint drives a fragmented form (largest fix).**
   Identity firm (named "The Wort Hotel", point-in-footprint, score 110.8)
   but the 41.4×56.6 m / 2,353.4 m² rectangle is the whole merged block.
   Modelling Tudor wings plus lower east-central infill inside it is the
   right instinct, yet the render reads as disjoint L-shaped wings with a
   notched courtyard/infill roof, where photos show continuous street
   facades under one dominant steep peaked roof. Tighten wings to the
   Broadway/Glenwood/Deloney street walls, suppress the infill mass from
   street views, keep anchor unverified and `too-big` flagged.
2. **Roof / dormer identity undersized.** Photos: very steep synthetic-slate
   roof, tall gabled wall dormers breaking the eave in a regular rhythm,
   tall half-timbered sign gable. Render roof is low and broken, dormers
   are tiny ticks, sign bay is a flat cream panel. Raise ridge/pitch
   (eave 7.0 m / ridge 12.0 m reads low against the 56 m length), enlarge
   wall dormers to photo scale and regularise their bay rhythm.
3. **Materials inverted in dominance.** Documented/photos: orange-red brick
   first floor, *cream stucco* second story with dark decorative
   half-timbers and brackets at the break, brick pilasters with cast-stone
   capitals. Render upper story is mostly dark red-brown with thin timber
   strips, so the building reads all-brick. Make stucco the dominant upper
   surface, half-timbers as applied dark pattern, pilasters/capitals
   legible on Broadway/Glenwood; dark accent-brick pattern may stay
   abstracted.
4. **Entries / stone bays not legible.** Three wood-frame glazed vestibules
   (two Broadway, one Glenwood triple sandstone arch with fanlight/
   sidelights) and the two Glenwood stone gabled bays are identity
   features; render shows small arched sheds and flat cream slabs. Enlarge
   vestibules with glazing and arched entries, give stone bays real gabled
   stone volume. Diamond-paned leaded window on Broadway not verifiable
   in render.
5. **Openings:** window rhythm exists on all facades but windows are small,
   dark and irregular vs the large 5×4 Broadway / 3×5 corner multi-light
   windows in photos. Enlarge and regularise; false 2×3 muntins may be
   suggested. Deloney standing-seam metal roof and plainer rear facade are
   not verifiable from this render — re-render NW and check.

---

# 99001507 — Wort Hotel — Independent Stage-5 Re-judge

Independent critical re-judge (did not sculpt). Read repo `SKILL.md`, building
`README.md`, prior stage-3 judge above, nomination Architectural Description
(Section 7 continuation) and photos in the Wyoming NPS cache (Broadway/
Glenwood main facades and corner, Glenwood stone bays, Deloney rear), and
compared `render.png` (SSW: Broadway + Glenwood) against them.

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`b91617e499478710d3206bb882cb87381c0854622c4ea9d7b5648f45297f278b`, both).
`sculpt.py` `FOOTPRINTS` carries `9fa3689b-8fdd-48d0-a0fb-f04185ba46b5` v2,
unchanged. footprintProblem: `too-big`.

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.10** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 6+).**

## Evidence / largest fixes

1. **Too-big footprint mitigated, not solved (largest fix).** Continuous
   street walls on all four sides with central infill suppressed is a real
   improvement over the stage-3 disjoint wings, and identity is firm (named
   "The Wort Hotel", point-in-footprint, score 110.8). But the model still
   fills the whole 41.4×56.6 m merged block: the perimeter roof ring reads
   from SSW as one solid mega-pitched roof over the entire block, the
   suppressed flat infill is invisible, and the historic-vs-later split is
   undocumented. Keep `too-big` and anchor-unverified flagged; footprint fit
   capped below the pass bar until the footprint is split/rematched.
2. **Massing/roof identity much closer, no regression.** Dominant steep roof,
   tall gabled wall dormers breaking the eave in regular rhythm, and
   continuous Broadway/Glenwood facades now match the corner photo.
   Dormer gablets are still plain dark ticks at this distance vs the
   half-timbered dormer faces in the photos.
3. **Materials dominance corrected.** Cream stucco upper story now dominates
   over the orange-red brick ground floor with dark half-timber pattern,
   bands and brackets, as documented. Half-timbering is sparser and more
   regular-grid than the dense Tudor pattern in the photos; brick pilasters
   with cast-stone capitals and dark accent-brick pattern barely read.
4. **Entries/bays legible but stone bays wrong material.** Glazed arched
   vestibules (Glenwood triple arch, two Broadway) now read. The two
   Glenwood stone gabled bays render as cream stucco volumes, not grey stone
   with coursing as in the Glenwood photo; the tall half-timbered sign gable
   with disc/lettering is not legible in this render.
5. **Openings regularised, still undersized.** Even bay rhythm is correct and
   no irregular-window regression, but ground-floor windows are sparse/small
   vs the large 5×4 Broadway and 3×5 corner multi-light windows, upper
   windows mostly reduce to dormer slots, and the small diamond-paned leaded
   window on Broadway is not verifiable. Deloney standing-seam metal roof,
   plainer rear facade and porte-cochère are not verifiable from this SSW
   render — include the NW render in the package.
