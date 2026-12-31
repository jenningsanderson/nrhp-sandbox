---
nrhp_ref: '100011061'
name: Ellen G. Walker Shop
state: wyoming
county: Teton
city: Jackson
address: 81 S King Street
gers_id: e9a97d7c-5e11-419d-b756-dbcccd1570b3
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged-second-building
footprint_evidence: top candidate e9a97d7c-5e11-419d-b756-dbcccd1570b3 v1 (OSM, 230.1
  m2 L, 0.5 m from NRHP point, score 39.5) shared with Coe Cabin 100011063 at 85 S
  King Street; modelled cabin is its northern strip (12.5x6.5 m) against documented
  13.7x6.4 m incl. porch, southern remainder is the neighbouring cabin; rectangular
  candidate to the north (Shades Cafe side) rejected
lon: -110.760873
lat: 43.478694366666666
eave_height_m: 2.95
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011061
sculpt: sculpt.py
anchor:
  lon: -110.760873
  lat: 43.478694366666666
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 010300000001000000070000001dcc26c0b0b05bc010f9783249bd4540b0c7444ab3b05bc0e679cb3049bd4540b0c7444ab3b05bc0d690138145bd4540cefa9463b2b05bc06b50ea8145bd4540cefa9463b2b05bc067e1a1de42bd45401dcc26c0b0b05bc0fca078df42bd45401dcc26c0b0b05bc010f9783249bd4540
  bbox:
  - -110.760943
  - 43.4786032
  - -110.760788
  - 43.4787963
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

# 100011061 - Ellen G. Walker Shop

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256 `0907f0f31fe222616b55945032e945b672b310c544d61d21b88e6bce62804b49`; rounds/stage-1..3 preserved untouched). Rendered with `pipeline/manual/render_fit.py` (`render.png`, NE (east front + north side)) and visually compared with the evidence below. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **STAGE 5 PENDING RE-JUDGE** (stage-3 judge mean 3.10 held), publishable false.

## Evidence (NPS nomination not digitized; substitute survey read, photos viewed)

NPS Text/Photos pdfhost returned a placeholder image 2026-12-31 (not digitized; not cached as a PDF). Substitute: Wyoming Cultural Properties Form for Ellen Walker's Smart Shoppe (cached as `100011061-survey.pdf` in the shared Wyoming NPS cache; Longfield 2009 east/north/west/south photos viewed): one-story gabled cabin of dressed, oiled 10-inch saddle-notched logs on a continuous poured concrete foundation, shallow-pitched metal roof over nine east-west purlins, two masses (front two-thirds, rear one-third, exterior notching at the division), east gable-end porch 5 ft deep (post-relocation) with main entry door and two picture windows, decorative truss-like gable end, north elevation two doors, west elevation one central door, south elevation boarded former windows; 13.7 m long x 6.4 m wide, west side of King Street between Shades Cafe (north) and Sweetwater Restaurant (south), moved from Glenwood Street c.1985.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[100011061]: top candidate e9a97d7c-5e11-419d-b756-dbcccd1570b3 v1 (OpenStreetMap, 230.1 m2 L-shaped outline, 0.5 m from the NRHP point, score 39.5) is shared with Coe Cabin 100011063 at 85 S King Street. The modelled cabin is the northern strip of that outline (12.5 m east-west x 6.5 m north-south, against the documented 13.7x6.4 m including porch); the southern remainder is the neighbouring cabin and is not modelled. The rectangular candidate to the north is the Shades Cafe side and is rejected. footprintProblem: `merged-second-building` (single allowed value). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: front two-thirds + rear one-third log masses in the northern strip only, shallow metal gable ridge east-west, east porch deck and posts. 2 Openings/features: east porch entry and two picture windows, north doors, west central door, south boarded windows, decorative gable truss (abstracted), porch steps. 3 Materials: log-course bands (clapboard texture carries the oiled-log colour), concrete foundation band, nine purlin ends at the east gable (central purlin longest), notching/corner blocks. Rendered NE (east front + north side, matching the survey photos) and viewed: log shop cabin, porch, picture windows and truss read.
 4 Judge gate: mean 3.10 held (massing 3.5, openings 3.5, features 3.0, materials 3.0, footprint 2.5). 5 Fix: east decorative truss enlarged in light log tone (tie beam, king post, stepped diagonal braces) with larger log-tone purlin ends (central longest) and log-tone porch posts; shopfront window divisions brightened with pale trim; corner/notching log crowns reduced in projection and matched to wall tone; north doors de-emphasised to log-tone panels with trim heads, reconciling the survey text (two doors) with the largely blank 2009 north photo — positions remain unverified. Modelled strip stays 12.5x6.4 m inside the merged outline (documented 13.7x6.4 m incl. porch cannot fit the outline); FOOTPRINTS/anchor unchanged, footprintProblem `merged-second-building` stands.

## Palette / heights

Oiled brown log walls (texture carries colour), grey metal roof, dark glazing. Eave 2.95 m, ridge 5.0 m, photo-estimated.

## Gaps / unmodelled complex members

Southern remainder of the merged footprint (Coe Cabin) not modelled here; interior, fence, signage/flag and adjacent cafe deck not modelled. No Mapillary used (panoramas found were >150 m away).

## Judge reviews

# 100011061 — Ellen G. Walker Shop — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building
`README.md`, and the substitute Wyoming Cultural Properties Form in the
Wyoming NPS cache (`100011061-survey.pdf`; Longfield 2009 east/north/west/
south photos), NPS nomination not digitized, and compared `render.png`
(NE: east front + north side) against the survey photos.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`6aec2566da2ab47ba7da1e8db33bc7dc539d0ad820a4574c30c8c5d73347a151`, both).
`sculpt.py` `FOOTPRINTS` carries `e9a97d7c-5e11-419d-b756-dbcccd1570b3` v1.
footprintProblem: `merged-second-building` (README value; L-shaped outline
shared with Coe Cabin 100011063).

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.10** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **Footprint fit 2.5 — merged outline, strip placement estimated
   (largest fix).** The 230.1 m² L outline is shared with Coe Cabin; the
   modelled northern strip (12.5×6.5 m) is close to documented
   13.7×6.4 m including porch, which is the right call, but exact strip
   position/length within the merged outline is unverified. Verify against
   the King Street frontage/neighbouring cabin and keep the flag until then.
2. **East gable identity too dark/small.** Survey photo: prominent
   decorative truss-like gable in light oiled logs, nine purlin ends,
   full-width porch on log posts, bright multi-pane shopfront windows
   flanking the entry. In the render the truss is a small dark abstract,
   purlin ends are illegible dark tabs, porch posts are near-black and the
   shopfront reads as dark glazing. Lighten/enlarge truss and purlins
   (central longest), use log-tone posts, brighten window divisions.
3. **Log crowns over-exaggerated.** Corner/notching blocks render as
   oversized near-black stacks, heavier than the dressed saddle-notched
   logs in the north/south photos. Reduce crown projection and match the
   oiled-log wall tone.
4. **North doors vs photo:** model has two north doors per survey text;
   the 2009 north photo shows a largely blank log wall behind the café
   deck. Confirm door positions/count from the survey narrative before
   keeping both at full prominence. West central door and south boarded
   windows are not visible from this render — re-render W/S to verify.
5. Massing is recognisable and correct in type: one-story two-mass log
   cabin, shallow east–west metal gable, east porch with steps, concrete
   foundation. Grey metal roof and log walls read; keep with fixes above.

---

# Independent Stage-5 Re-judge — 2026-12-31

Independent critical re-judge (did not sculpt). Read repo `SKILL.md`,
building `README.md`, prior stage-3 judge above, and the substitute
Wyoming Cultural Properties Form evidence in the Wyoming NPS cache
(`100011061-sheet.jpg`, Longfield 2009 east/north/west/south photos;
NPS nomination not digitized), and compared `render.png` (NE: east
front + north side) against the survey photos.

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`0907f0f31fe222616b55945032e945b672b310c544d61d21b88e6bce62804b49`, both;
stage-3 hash differs). footprintProblem: `merged-second-building`
(task label: wrong-shape / merged outline; L-shaped outline shared with
Coe Cabin 100011063).

## Scores (0–5)

| Category | Stage 3 | Stage 5 |
|---|---:|---:|
| Massing / roof | 3.5 | 3.5 |
| Openings / bays | 3.5 | 3.0 |
| Features | 3.0 | 3.0 |
| Materials / color | 3.0 | 3.5 |
| Footprint fit | 2.5 | 2.5 |
| **Mean** | **3.10** | **3.10** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint
≥3); ship with quality noted, iterate. Footprint fit alone blocks a
pass.**

## Evidence / largest fixes

1. **Footprint fit 2.5 — merged outline, unchanged (largest fix).**
   Stage 5 did not and could not change this: the 230.1 m² L outline is
   shared with Coe Cabin, the modelled northern strip (12.5×6.4 m)
   remains short of the documented 13.7×6.4 m including porch, and exact
   strip position within the merged outline is unverified. Verify
   against the King Street frontage/neighbouring cabin and keep the
   `merged-second-building` flag until then. Do not pass on appearance
   alone while placement is estimated.
2. **East gable identity improved but still under-reads.** Shopfront
   window divisions are brighter with pale trim and porch posts are now
   log-tone, but the decorative truss — in the 2009 east photo a
   prominent light-oiled-log A-frame with nine purlin ends — still reads
   as a small dark abstract under the eave, purlin ends as small tabs,
   with one block reading as stray on the roof plane. Enlarge/lighten
   the truss to photo prominence; keep central purlin longest.
3. **Log crowns/materials fixed.** Corner/notching crowns are reduced
   and matched to the oiled-log wall tone; north log courses are regular
   and the grey shallow metal roof, concrete foundation and east porch
   with steps read correctly. Porch deck reads pale/concrete rather
   than the photo's wood deck — minor.
4. **North doors de-emphasised — ambiguity recorded, legibility lost.**
   The two north doors are now flush log-tone panels with trim heads,
   reconciling survey text (two doors) with the largely blank 2009
   north photo, but they no longer read as doors and their positions
   remain unverified. West central door and south boarded windows are
   not visible from this render.

## Regression check

Materials improved (crowns/wall tone, shopfront trim), but openings
regressed in legibility: de-emphasising the north doors trades a
documented feature for blank panels, offsetting the east-front gains —
hence the unchanged mean. No irregular-window or added-complexity
regression; bay rhythm on the north wall is regular. Massing (one-story
two-mass log cabin, shallow east–west metal gable, east porch) remains
recognisable and correct in type.
