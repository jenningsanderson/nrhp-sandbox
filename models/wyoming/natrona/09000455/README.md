---
nrhp_ref: 09000455
name: Odd Fellows Building
state: wyoming
county: Natrona
city: Casper
address: 136 S. Wolcott St.
gers_id: d8516e3a-2a9d-42ca-90cb-2d22e9acd9e9
status: finished
held_reason: null
footprint_problem: too-big
footprint_evidence: wyoming-matches.json named candidate d8516e3a-2a9d-42ca-90cb-2d22e9acd9e9
  v1 (OpenStreetMap), name-sim 1.00 but 146.1 m from NRHP point and 3728.3 m2; its
  southern sub-rectangle measures 42.8x27.3 m = 140.5x89.5 ft, exactly the documented
  140x90 ft, east edge on S. Wolcott St., south edge on the alley; NRHP point (-106.324842,
  42.851276) falls ~190 m north, across Second St., and is treated as point error;
  northern merged mass excluded from sculpt
lon: -106.3242525
lat: 42.8495198
eave_height_m: 12.2
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000455.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000455.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000455
sculpt: sculpt.py
anchor:
  lon: -106.3242525
  lat: 42.8495198
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json)
  version: 1
  wkb: 0103000000010000000900000003e0e9dfbf945ac0835ec99fb96c45404e9c37a9c3945ac0c51f459db96c4540c6fd47a6c3945ac0a5677a89b16c4540f486a00fbb945ac04c643090b16c454023224619bb945ac0e5e088a4cc6c454001a3cb9bc3945ac03ee4d29dcc6c4540ef65ec95c3945ac04035b973bc6c4540989fc0e0bf945ac094331477bc6c454003e0e9dfbf945ac0835ec99fb96c4540
  bbox:
  - -106.3244422
  - 42.849168
  - -106.3239173
  - 42.8499952
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000455 - Odd Fellows Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-5.gltf`, byte-identical; stages 1-3 preserved unchanged in `rounds/`, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view) and visually compared with the nomination east-facade and south-alley photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD, stage-5 fix awaiting re-judge**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text PDF from shared Wyoming NPS cache; Section 7 read, embedded exterior photos pp.21/23 viewed (east facade with north pylon; south alley + west rear), plus cached Wikimedia SE view. 1952 three-story Post-WWII Commercial building, documented 90 ft wide x 140 ft deep, west side of S. Wolcott just off Second St., alley south, one-story neighbour north, immediately north of the previous Odd Fellows building. Limestone + gold/tan Roman brick facade/south return, red common brick side/rear, unarticulated parapet concealing roof, elevator shaft above parapet at north. East facade: angled Kawneer aluminum/glass storefronts over limestone kickplates, aluminum canopy, horizontal brick bands between wide limestone piers, industrial steel sash floors 2-3 (six bays photo-counted), applied sign letters between floors, projecting sign. North entrance limestone pylon: recessed paired doors + transom, inset display windows, two-story pier, three-link spandrel, limestone to parapet top. South alley wall: service doors/narrow windows, four large tripartite ballroom windows, fire escape west of facade return. West rear: small 2nd-floor kitchen windows, larger 3rd-floor windows. North wall red brick, no limestone return.

## Match decision / footprintProblem evidence

Scrutinised as instructed: the named candidate's distance/area are artefacts of a merged OSM outline (this building + block north to ~42.8500) and an NRHP point displaced north across Second St. Reassignment is defensible by convergence: exact name, 136 S. Wolcott east frontage, alley south, and the southern sub-rectangle matching documented 140x90 ft to within 0.5 ft on both axes. Only that documented block is sculpted; footprintProblem: `too-big` (single value). Anchor is the full footprint ring vertex-mean, unverified — note the sculpted block therefore sits south-west of the anchor in local metres, by design.

## Stages

1 Massing: 3-story documented block, flat roof behind parapet, limestone pylon bay, elevator shaft + coping. 2 Openings/features: six facade bays x2 floors + pylon windows, storefront glazing/piers/canopy, pylon entry/transom/display windows, south ballroom windows/doors/fire-escape decks, west and north windows. 3 Materials: brick spandrel bands, limestone piers, sign band, kickplate, painted alley/rear base, pylon cap, projecting sign. Render (SE) viewed: facade rhythm, pylon, canopy, ballroom windows and shaft read against photos; renderer's texture-average wash greys the gold/tan brick (glTF baseColorFactor is the brick tone).

## Palette / heights

Gold/tan Roman brick, honed limestone trim/pylon, dark steel sash. Parapet 12.2 m and shaft 14.0 m photo-estimated (3 stories + storefront).

## Gaps / unmodelled complex members

Sign lettering not modelled (toned band with incised ticks only, not claimed as lettering); interior/arcade out of scope. A split footprint would let the anchor sit on the building itself.

## Stage 5 fix (judge 3.20 HELD)

Wall materials split by elevation in `sculpt.py:_finish()` (triangle-centroid split): south alley wall west of the return, north wall and west rear wall are now red `common-brick`; east facade and the south return stay gold/tan Roman brick. The limestone/Roman-brick return runs along the south wall for the east ~6.5 m (storefront depth plus two facade bays) with limestone piers, brick bands, kickplate, return storefront glazing and two upper return bays; the painted alley/rear base bands that masked the red brick are removed. Kawneer storefronts rebuilt as angled (recessed-V) glazed bays between piers with transom bars; canopy tie rods added. Industrial sash subdivision added (hopper rail + verticals on facade/return windows, tripartite mullions + rail on the four ballroom windows). Pylon given its three-link spandrel (three ring discs); sign band given dark incised ticks (not claimed as lettering). Fire escape moved west of the return with a tread flight and stringer between decks plus a ground ladder. footprintProblem stays `too-big` (single value); anchor unchanged full-outline ring vertex-mean, unverified, not re-anchored to the displaced NRHP point. Render re-done (SE) and viewed: red alley wall, tan return, fire-escape stair and facade rhythm read against the photo.

## Judge reviews

# Judge review — 09000455 Odd Fellows Building

Independent judge: a separate agent who did not sculpt this model.
Stage judged: stage 3. Verified `candidate.gltf` == `rounds/stage-3.gltf`
by SHA-256: `c6a2c699f4ee2dd327b427a1d9768d05e79baa029856acd230ebbc6f0b33e9d0`
(both files).

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: HELD means below the pass bar and needing another
fix round; it is not withheld from shipping, and its quality is recorded
honestly as below. A good-looking facade does not convert a placement
that rests on interpreting part of an oversized outline into a pass.

## Evidence checked

- Nomination Section 7 in the shared Wyoming NPS cache
  (`09000455.txt` / `09000455-Text.pdf`): 1952 three-story mixed-use
  building, documented 90 ft wide × 140 ft deep, west side of
  S. Wolcott St. just off Second St., alley on the south, main entrance
  at the north side; finely honed limestone and gold/tan Roman brick on
  the facade and returning bays on the south side, red common brick on
  side and rear walls, unarticulated parapet concealing the roof,
  elevator shaft rising above the parapet with clay-tile coping;
  Kawneer aluminium/glass storefronts at angles to the building line
  over limestone kickplates, aluminium canopy on tie rods, horizontal
  brick bands between wide limestone piers, industrial steel sash
  (hopper below awning sash); north entrance articulated as a limestone
  pylon with recessed paired doors under a transom, inset display
  windows, two-story limestone pier and three-link spandrel, limestone
  to the top of the parapet; applied "Odd Fellows Building" letters
  between the second- and third-story windows and a projecting sign;
  south alley wall with service doors/narrow windows, four large
  tripartite ballroom windows and a fire escape west of the facade
  return; west rear with small second-floor kitchen windows and larger
  third-floor windows; north wall red brick with no limestone return.
- Cached Wikimedia SE exterior: east facade bay rhythm, limestone
  pylon at the north (right) end beside a lower neighbour, canopy,
  sign letters, south alley wall in red brick with ballroom windows
  and fire escape, elevator shaft above the parapet.
- `README.md`, `sculpt.py`, `render.png`, the candidate glTF
  materials/bounds, and the candidate outline in `wyoming-matches.json`.
  The renderer's grey wash over the gold/tan brick was not scored; the
  glTF wall factor `[0.70, 0.56, 0.38]` is the brick tone.

## Identity

Identity of the building is strongly supported, but its placement rests
on interpreting part of an oversized merged outline, so it is not
treated as settled placement for passing purposes. The named candidate
is GERS `d8516e3a-2a9d-42ca-90cb-2d22e9acd9e9` v1 (OpenStreetMap),
name-similarity 1.00 for "Odd Fellows Building", but 3,728.3 m² and
146.1 m from the NRHP point; the NRHP point (-106.324842, 42.851276)
falls about 196 m north of the sculpted block's north edge, across
Second St., and is reasonably treated as point error. In favour of the
sculpt's reading: the outline's southern sub-rectangle measures
42.8 × 27.3 m = 140.5 × 89.5 ft, matching the documented 140 × 90 ft
within about half a foot on both axes, with its east edge on
S. Wolcott St. (136 S. Wolcott St.) and its south edge on the alley,
and the pylon/neighbour relationship in the photo matches the north
end of that block. Only that documented southern block is sculpted;
the northern merged mass is excluded, and the anchor is the full
outline's ring vertex-mean (unverified), so the block sits south-west
of the anchor in local metres by design. That convergence makes the
reading defensible; it does not make the assigned footprint correct.

- footprintProblem: `too-big` (single value)

## Scores (0–5)

| Category | Score | Basis |
|---|---:|---|
| Massing | 4.0 | Three-story documented 90 × 140 ft block, flat roof behind unarticulated parapet, limestone pylon bay and elevator shaft with coping all read at the right scale; parapet/shaft heights are photo-estimated, not documented. |
| Openings | 3.5 | Six facade bays × two upper floors plus pylon windows, storefront glazing, pylon entry/transom/display windows, four south ballroom windows, alley doors/windows and west/north windows present; steel-sash hopper/awning subdivision and tripartite ballroom subdivision do not read, and storefronts are flat rather than angled Kawneer bays. |
| Features | 3.0 | Canopy, limestone piers/brick bands, kickplate, sign band, projecting sign and fire-escape decks present; sign lettering and the three-link spandrel are blank/absent, fire escape has decks and rails but no stairs, canopy tie rods absent. |
| Materials | 2.5 | Gold/tan Roman brick and limestone trim are present on the facade, but every wall shares the one wall material: the documented red common brick of the south alley, north and west walls is absent, and the limestone/Roman-brick return along the south wall is not modelled, so the alley elevation reads as the same material as the facade. |
| Footprint | 3.0 | The sculpted southern sub-rectangle matches the documented dimensions and street/alley edges closely, which keeps this at the floor; the assigned outline itself is a 3,728 m² merged shape of which only about a third is this building, the anchor is the unverified full-outline vertex-mean offset from the block, and placement depends on the sub-rectangle interpretation above. |
| **Mean** | **3.20** | |

**Verdict: HELD** — mean 3.20 is below the 3.5 pass bar and materials
(2.5) is below the no-category-below-3 floor, even though footprint
fit meets its >= 3 floor. Under ship-everything this ships as a held,
below-bar model needing another fix round; its convincing facade
appearance does not pass the interpreted placement.

## Largest remaining discrepancy

Material zoning: the nomination's defining contrast — limestone and
gold/tan Roman brick on the facade with a return along the south wall,
red common brick on the south alley, north and west walls — is modelled
as a single wall material everywhere. The long south alley elevation,
the most visible side wall in the SE view, therefore reads as facade
material with a painted base band instead of red brick with a
limestone/brick return at its east end.

## Fixes for next round

1. Split wall materials by elevation: red common brick for south alley,
   north and west walls; gold/tan Roman brick plus limestone piers and
   bands returning along the south wall for the documented depth
   (storefront depth plus two window bays).
2. Angle the Kawneer storefront bays to the building line as documented,
   and add sash subdivision (hopper below awning sash; tripartite
   ballroom windows) so openings read as industrial steel sash.
3. Give the pylon its three-link spandrel and the facade its applied
   lettering (or a clearly toned letter band), and add fire-escape
   stairs between the decks.
4. Keep the footprint record honest: retain the single footprintProblem
   above and the unverified-anchor note until a split footprint exists
   that lets the anchor sit on the documented block itself; do not
   re-anchor to the displaced NRHP point.

Judge did not sculpt and touched only this `JUDGE.md`.

## Re-judge (stage 5)

Independent re-judge: a separate agent who did not sculpt or fix this
model. Verified `candidate.gltf` == `rounds/stage-5.gltf` by SHA-256:
`f506b137ee17270a8f6bae96f7f5eb469341a49320572debd2117d393a44ec00`
(both files).

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: the verdict records quality honestly; HELD would
mean below the pass bar and needing another fix round, not withheld
from shipping. A convincing facade does not by itself convert the
interpreted placement below into settled placement; it is scored
under Footprint.

### Evidence checked

- Nomination evidence as recorded in the stage-3 review above and the
  building README (Section 7 read, east-facade/south-alley photos
  viewed by the sculptor and stage-3 judge): 1952 three-story building,
  documented 90 ft wide x 140 ft deep at 136 S. Wolcott St., alley
  south; limestone and gold/tan Roman brick facade with a return along
  the south wall, red common brick side/rear walls, unarticulated
  parapet, elevator shaft above it; angled Kawneer storefronts over
  limestone kickplates, aluminium canopy on tie rods, brick bands
  between limestone piers, industrial steel sash, applied sign
  letters, projecting sign; north limestone pylon with recessed paired
  doors, transom, inset display windows and three-link spandrel; south
  alley service doors/narrow windows, four tripartite ballroom windows
  and a fire escape west of the facade return; west rear and north
  wall openings.
- Stage-5 `render.png` (SE) viewed, plus `sculpt.py` and the candidate
  glTF materials/bounds. The renderer's grey wash over the gold/tan
  brick was not scored; the glTF wall factor `[0.70, 0.56, 0.38]` is
  the Roman-brick tone, and a real `common-brick` material
  `[0.55, 0.26, 0.20]` now exists.

### Identity

Identity of the building remains strongly supported, but placement
still rests on interpreting part of an oversized merged outline. The
named candidate is GERS `d8516e3a-2a9d-42ca-90cb-2d22e9acd9e9` v1
(OpenStreetMap), name-similarity 1.00, but 3,728.3 m2 and 146.1 m
from the NRHP point, which falls across Second St. and is treated as
point error. The outline's southern sub-rectangle measures
42.8x27.3 m = 140.5x89.5 ft, matching the documented 140x90 ft, with
its east edge on S. Wolcott St. and south edge on the alley; only
that documented block is sculpted, the northern merged mass is
excluded, and the anchor remains the unverified full-outline ring
vertex-mean, offset from the block by design.

- footprintProblem: `too-big` (single value)

### Scores (0-5)

| Category | Score | Basis |
|---|---:|---|
| Massing | 4.0 | Three-story documented 90x140 ft block, flat roof behind unarticulated parapet, limestone pylon bay and elevator shaft with coping read at the right scale; parapet/shaft heights remain photo-estimated. |
| Openings | 3.0 | Six facade bays x two upper floors and pylon windows now carry steel-sash hopper/vertical subdivision, the four ballroom windows are tripartite, and the south return gained two upper bays plus storefront glazing; docked hard because the angled Kawneer glazing is recessed inside the solid wall prism, so in the render the east ground floor reads as blank tan panels with dark slits rather than glazed angled bays. Invisible geometry earns no credit. |
| Features | 3.5 | Canopy tie rods, three-link spandrel discs, sign band with incised ticks, projecting sign, limestone piers/bands/kickplates, and a fire escape with tread flight, stringer and ground ladder west of the return are now present; applied sign lettering itself is still not modelled (ticks only, honestly stated). |
| Materials | 4.0 | The defining zoning now reads clearly in the SE render: red common brick on the south alley wall west of the return (and, per the material split, north and west walls), gold/tan Roman brick with limestone piers, bands and kickplate returning along the east ~6.5 m of the south wall, painted base bands removed. |
| Footprint | 3.0 | Unchanged: the sculpted southern sub-rectangle matches documented dimensions and street/alley edges, which holds this at the floor; the assigned outline is still a 3,728 m2 merged shape of which only about a third is this building, with an unverified offset anchor. |
| **Mean** | **3.50** | |

**Verdict: PASS** — mean 3.50 meets the >= 3.5 pass bar exactly, no
category is below 3, and footprint fit is 3.0, meeting its >= 3 floor.
This is a borderline pass: it rests on the material-zoning fix, and
the footprint caveat above stands until a split footprint exists.
Under ship-everything it ships with that quality recorded honestly.

## Largest remaining discrepancy

The east ground-floor storefronts: the nomination's angled Kawneer
aluminium/glass bays are modelled as recessed-V glazing inside the
solid wall block, so the wall face occludes them and the facade's
ground floor reads as blank panels instead of the photographed
glazed storefronts between limestone piers. Cutting the glazing proud
of, or into openings in, the wall face is the next fix; the
too-big merged footprint and offset anchor remain the largest
placement caveat.

### Regression check (stage 3 -> stage 5)

One real regression, scored under Openings: stage 3's flat storefront
windows at least read as glazing on the facade, whereas stage 5's
angled bays are largely hidden by the wall prism. Everything else
improved without over-complication: material zoning and the south
return, sash and ballroom subdivision, tie rods, spandrel, sign ticks
and the fire-escape stair/ladder all read in the render, windows stay
regular, and massing/footprint are unchanged from stage 3.

Re-judge did not sculpt or fix and touched only this `JUDGE.md`.
