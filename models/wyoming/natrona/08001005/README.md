---
nrhp_ref: 08001005
name: Grant Street Grocery and Market
state: wyoming
county: Natrona
city: Casper
address: 815 S. Grant St.
gers_id: 96f03135-d067-4fa6-90d2-95bc37d7d1c7
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: wyoming-matches.json named candidate 96f03135-d067-4fa6-90d2-95bc37d7d1c7
  v1 (OpenStreetMap), dist 0.5 m, name-sim 1.00, 236.4 m2, a 19.0x12.4 m rotated rectangle
  at Grant St./Divine Ave. covering the 1921 store block (stage 5 full depth to store;
  rear additions beyond outline omitted, not carved from store)
lon: -106.3188656
lat: 42.842135
eave_height_m: 3.66
total_height_m: 5.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001005.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001005.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001005
sculpt: sculpt.py
anchor:
  lon: -106.3188656
  lat: 42.842135
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json)
  version: 1
  wkb: 0103000000010000000500000061d7400466945ac074cfba46cb6b45402970575469945ac00e2cec0ece6b4540821145926a945ac01b423ae1ca6b4540b9782e4267945ac082e50819c86b454061d7400466945ac074cfba46cb6b4540
  bbox:
  - -106.3190046
  - 42.842044
  - -106.3187266
  - 42.8422259
publishable: true
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08001005 - Grant Street Grocery and Market

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-5.gltf`, byte-identical; stages 1-3 preserved unchanged in `rounds/`, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW/front view) and visually compared with the nomination facade photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD, stage-5 fix awaiting re-judge**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text PDF from shared Wyoming NPS cache; Section 7 read, embedded photos pp.17-24 viewed (SW facade straight-on and oblique, south side), plus cached Wikimedia exterior. 1921 one-story tan-stucco frame store on concrete foundation at Grant St./Divine Ave. SW primary facade (text: west): stepped parapet hiding a gable roof, 16 ft front parapet stepping to 12 ft on sides, painted name panel, ribbon windows 7+4+7 lites above a white/brown aluminum awning, recessed centered entry (two panel doors, one-lite transoms), flanking display windows, four burgundy panels ~5.5 ft high each side with windows above in aluminum frames, dark-brown end pilasters with cornice and stylized urns. North side: tan stucco, pilasters 11-12 ft apart, two openings (AC unit; 3-lite hopper). South side: dark-brown painted brick chimney near facade, 10 ft aluminum cooling unit, swamp cooler, boarded window at east end. Rear (east): jumbled additions — wood-panel and lap-siding shed-roof additions painted dark brown, 3 ft recessed doorway, barred 1/1 windows, tan-stucco addition, final 18x25 ft side-gable asphalt-shingle addition with metal door; adjacent house excluded from nomination.

## Match decision / footprintProblem evidence

Named candidate is exact (see front matter). Stage 3 subdivided it into store + rear-addition strip; the judge showed that compresses the store (north pilasters 11-12 ft apart and the south chimney/cooling sequence need the full depth). Stage 5 gives the original store the full 12.4 m footprint depth and omits the rear additions, which lie beyond the named outline — they are not funded from the store's depth and are stated as omitted rather than modelled past the footprint on no outline evidence. footprintProblem: `none` (single value). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: main block to 12 ft, stepped front parapet to 16 ft+, hidden gable roof, three rear additions (two shed, one side-gable). 2 Openings/features: entry/transoms, display windows, burgundy panels + upper windows, 7+4+7 ribbon groups, awning, pilasters/urns, north windows/pilasters, south chimney/cooling unit/boarded window, rear doors/windows. 3 Materials: sign panel, parapet coping, side coping band, concrete foundation, awning header, panel mullions. Render viewed against facade photo: stepped parapet, sign band, ribbon glazing, awning and dark end pilasters read; renderer's texture-average wash greys the tan stucco (glTF baseColorFactor is the stucco tone).

## Palette / heights

Tan stucco, dark brown trim/pilasters/additions, burgundy panels, dark glazing. Heights documented: side parapet 3.66 m (12 ft), front parapet 4.88 m (16 ft); stepped centre/urns photo-estimated to 5.35 m.

## Gaps / unmodelled complex members

Sign lettering not modelled (toned panel with incised ticks only, not claimed as lettering); rear additions beyond the named outline omitted at stage 5 (see above); cooler/AC detail simplified; interior out of scope.

## Stage 5 fix (judge 3.10 HELD)

Store rebuilt at full footprint depth (19.0 x 12.4 m): north pilasters now three at 3.6 m (11.8 ft) spacing with the two openings between them on the store's north wall; south sequence chimney -> 10 ft cooling unit -> swamp cooler -> boarded east window (with boards) runs along the full south wall; rear door and barred windows sit on the store's rear wall. Rear additions omitted (beyond outline, stated above) instead of carved from the store. Lower facade layers separated: display windows flank the entry clear of the four burgundy panels each side, panels split to a real `burgundy` material in `sculpt.py:_finish()` (low roof-slot triangles), windows above panels retained. Ribbon glazing rebuilt as individual 7+4+7 lites with mullion gaps; entry visibly recessed behind dark jambs/header; awning sloped and striped white/brown with fascia; gable roof lowered (ridge 3.90 m) behind the stepped parapet; urns softened to drum+neck+cap; sign panel toned with incised ticks and coping no longer cuts across it; side/rear coping band no longer crosses the ribbon glazing. footprintProblem stays `none` (single value); anchor unchanged ring vertex-mean, unverified. Render re-done (SW) and viewed: burgundy panels, display glass, striped awning and ribbon lites read separately.

## Judge reviews

# Judge review — 08001005 Grant Street Grocery and Market

Independent judge: a separate agent who did not sculpt this model.
Stage judged: stage 3. Verified `candidate.gltf` == `rounds/stage-3.gltf`
by SHA-256: `b6de623c5e3af51076b7b0dd16d5447732c6070fcd47ff4d1a69423e9f7222ac`
(both files).

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: HELD means below the pass bar and needing another
fix round; it is not withheld from shipping, and its quality is recorded
honestly as below.

## Evidence checked

- Nomination Section 7 in the shared Wyoming NPS cache
  (`08001005.txt` / `08001005-Text.pdf`): one-story tan-stucco frame store
  on a concrete foundation; parapet hiding a gable roof, stepping from
  16 ft at the front to 12 ft on the sides; recessed centred entrance with
  two panel doors and one-lite transoms; flanking display windows; four
  burgundy panels about 5.5 ft high on each side with windows above them
  in aluminium frames; white-and-brown aluminium awning; ribbon windows
  of 7 + 4 + 7 lites above the awning; dark-brown end pilasters with
  cornice and stylized urns; painted name on the parapet; north side with
  three pilasters 11–12 ft apart and two window openings; south side with
  dark-brown brick chimney, 10 ft aluminium cooling unit, swamp cooler and
  boarded east window; jumbled rear (east) additions including a final
  18 × 25 ft side-gable addition, with the adjacent house excluded.
- Cached nomination photo sheet (`08001005-sheet.jpg`, front straight-on
  and oblique, side views) and cached Wikimedia exterior: stepped
  parapet, sign panel, ribbon glazing, awning, end pilasters with urns,
  and the side wall running back to lower rear additions.
- `README.md`, `sculpt.py`, `render.png`, and the candidate glTF
  materials/bounds. The renderer's grey wash over the tan stucco was not
  scored; the glTF wall factor `[0.74, 0.66, 0.53]` is the stucco tone.

## Identity

Identity is firm, not provisional. The named candidate in
`wyoming-matches.json` is GERS `96f03135-d067-4fa6-90d2-95bc37d7d1c7`
v1 (OpenStreetMap), name-similarity 1.00 for "Grant Street Grocery and
Market", 0.5 m from the NRHP point, 236.4 m², a 19.0 × 12.4 m rotated
rectangle at 815 S. Grant St., Casper. Name, address, position and the
facade form in the photos all converge on this outline.

- footprintProblem: `none` (single value)

The outline itself fits. What does not fit is the internal allocation:
the sculpt subdivides the 12.4 m depth into an 8.0 m original store plus
a 4.4 m rear-addition strip, yet places the three documented north-side
pilasters (11–12 ft apart, spanning 22–24 ft before margins) across
both zones, and the south cooling unit likewise crosses the supposed
store/addition line. A 19.0 × 12.4 m rectangle is the size of the main
store block; the documented rear additions, ending in an 18 × 25 ft
side-gable block abutting the excluded house, cannot also live inside
it at full size. The model therefore compresses the store's depth to
make room for additions the footprint does not contain.

## Scores (0–5)

| Category | Score | Basis |
|---|---:|---|
| Massing | 3.0 | Stepped parapet to documented 16/12 ft, hidden gable and lower rear masses read; but store depth is compressed (above) and the dark gable roof shows above/behind the parapet more than in the photos. |
| Openings | 3.0 | Centred entry/transoms, display windows, 7+4+7 ribbon groups, north/south/rear openings all present; ribbon lite counts do not read as individual lites, and the burgundy panels overlap/occlude the flanking display windows so the lower facade merges into one dark band. |
| Features | 3.0 | Awning, end pilasters with urns, sign panel, chimney, cooling unit and coping present; awning is a flat unstriped slab, sign panel is blank, urns read as dark cones/spikes, entry is not visibly recessed. |
| Materials | 3.0 | Tan stucco, dark-brown trim/pilasters/additions and concrete foundation are right; the burgundy panels are built in the brown "roof" material, so no burgundy appears, and the white/brown awning striping is absent. |
| Footprint | 3.5 | Named outline is exact in position, size and rotation and is fully occupied; docked for the store/rear-addition subdivision inside it contradicting the documented pilaster spacing and addition sizes. |
| **Mean** | **3.10** | |

**Verdict: HELD** — mean 3.10 is below the 3.5 pass bar (no category is
below 3 and footprint fit is 3.5, so the mean alone fails it). Under
ship-everything this ships as a held, below-bar model needing another
fix round, not as a pass.

## Largest remaining discrepancy

The depth budget: by carving rear additions out of the named footprint,
the main store is modelled about 8 m deep while its own documented
north pilasters (three at 11–12 ft spacing) and south-side chimney /
10 ft cooling unit / swamp cooler sequence need the full 12.4 m. The
facade consequently sits on a shallower block than the nomination
describes, and the rear additions are squeezed into a strip far smaller
than the documented final 18 × 25 ft addition.

## Fixes for next round

1. Give the original store the full footprint depth (pilasters, chimney
   and cooling unit then sit on the store's side walls as documented);
   model rear additions only as far as evidence beyond the outline
   supports, labelled as extending past the footprint, or omit/shrink
   them with that stated — do not fund them from the store's depth.
2. Separate the lower-facade layers: display windows flanking the entry
   must not be overlapped by the four burgundy panels each side; give
   the panels an actual burgundy material.
3. Make the ribbon windows read as 7 + 4 + 7 lites (mullions), recess
   the entry visibly, and slope/stripe the awning white-and-brown.
4. Lower/hide the gable roof behind the stepped parapet as in the
   photos; soften the urn cones toward the photographed finial profile;
   letter or at least tone the sign panel so it reads as the name panel
   rather than a blank band, and keep the coping from cutting across it.

Judge did not sculpt and touched only this `JUDGE.md`.

## Re-judge (stage 5)

Independent re-judge: a separate agent who did not sculpt or fix this
model. Verified `candidate.gltf` == `rounds/stage-5.gltf` by SHA-256:
`b85b46f72fceb6ca7f30e2beacd6b2f6141f7ed777bc1efc883d1390dee9e873`
(both files).

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: the verdict records quality honestly; HELD would
mean below the pass bar and needing another fix round, not withheld
from shipping.

### Evidence checked

- Nomination evidence as recorded in the stage-3 review above and the
  building README (Section 7 read, facade/side photos viewed by the
  sculptor and stage-3 judge): 1921 one-story tan-stucco store, stepped
  parapet 16 ft front / 12 ft sides hiding a gable roof, recessed
  centred entry with transoms, flanking display windows, four burgundy
  panels each side with windows above, white/brown awning, 7+4+7 ribbon
  lites, dark end pilasters with urns, painted name panel; north
  pilasters 11-12 ft apart with two openings; south chimney, 10 ft
  cooling unit, swamp cooler and boarded east window; jumbled rear
  additions ending in an 18x25 ft side-gable block, adjacent house
  excluded.
- Stage-5 `render.png` (SW/front) viewed, plus `sculpt.py` and the
  candidate glTF materials/bounds. The renderer's grey wash over the
  tan stucco was not scored; the glTF wall factor `[0.74, 0.66, 0.53]`
  is the stucco tone, and a real `burgundy` material
  `[0.38, 0.09, 0.14]` now exists.

### Identity

Identity remains firm. The named candidate is GERS
`96f03135-d067-4fa6-90d2-95bc37d7d1c7` v1 (OpenStreetMap),
name-similarity 1.00, 0.5 m from the NRHP point, 236.4 m2, a
19.0x12.4 m rotated rectangle at 815 S. Grant St., Casper. Stage 5
gives the original store the full footprint depth and omits the rear
additions, which lie beyond the named outline, instead of carving
them from the store.

- footprintProblem: `none` (single value)

### Scores (0-5)

| Category | Score | Basis |
|---|---:|---|
| Massing | 3.5 | Full-depth store block, stepped 16/12 ft parapet and lowered gable (ridge 3.90 m) now match the documented store; docked because the documented rear additions are omitted entirely and the dark roof plane still reads prominently behind the parapet in the render. |
| Openings | 3.5 | Ribbon glazing now reads as individual 7+4+7 lites, display windows sit clear of the four burgundy panels each side, entry is visibly recessed, and north pilasters at 3.6 m spacing with two openings plus the south chimney/cooling/swamp-cooler/boarded-window sequence run over the full depth; docked because the sign ticks read as a row of small openings above the ribbon and the entry transoms are largely obscured in the render. |
| Features | 3.5 | Sloped white/brown striped awning with fascia, softened drum/neck/cap urns, end pilasters, toned sign panel with coping clear of it, chimney and cooling units all present; sign lettering itself is not modelled (ticks only, honestly stated). |
| Materials | 4.0 | Tan stucco, dark-brown trim/pilasters, real burgundy panels, striped awning and concrete foundation all read; renderer wash not scored against the stucco factor. |
| Footprint | 4.0 | Exact named outline, fully occupied by the store at full depth, so pilaster spacing and the south-side sequence now fit as documented; docked for the omitted beyond-outline rear additions and the unverified ring-vertex-mean anchor. |
| **Mean** | **3.70** | |

**Verdict: PASS** — mean 3.70 meets the >= 3.5 pass bar, no category
is below 3, and footprint fit is 4.0 (>= 3). Under ship-everything
this ships as a passing model with the omission below recorded
honestly.

## Largest remaining discrepancy

The documented rear (east) additions — shed-roof wood-panel/lap-siding
additions, recessed doorway, barred windows and the final 18x25 ft
side-gable block — are absent. Omitting them is the honest choice
given they lie beyond the named outline and stage 3 showed they
cannot be funded from the store's depth, but the complex as nominated
is therefore incomplete at the rear; modelling them would need
outline evidence beyond the named footprint.

### Regression check (stage 3 -> stage 5)

No facade regression: burgundy panels, display glass, ribbon lites,
striped awning and recessed entry all read better than stage 3, and
the side walls gained their documented full-depth rhythm. The one
deliberate loss is the stage-3 rear-addition masses, removed because
they compressed the store; that trade is scored under Massing and
Footprint above, not hidden. Windows stay regular, urns no longer
read as spikes, and no over-complication was introduced.

Re-judge did not sculpt or fix and touched only this `JUDGE.md`.
