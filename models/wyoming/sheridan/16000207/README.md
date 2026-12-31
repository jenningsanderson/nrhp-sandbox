---
nrhp_ref: '16000207'
name: Robinson--Smith House
state: wyoming
county: Sheridan
city: Sheridan
address: 520 South Brooks St.
gers_id: 04768a16-2f0d-454f-a87a-22de4df9c64a
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; reassigned oversize outline; text-sized house placement/anchor
  unverified
lon: -106.9575641
lat: 44.79242975
eave_height_m: 6.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000207.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000207.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000207
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; reassigned oversize outline; text-sized house placement/anchor
    unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.9575641
  lat: 44.79242975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000f3e8a11147bd5ac0fc485ba670654640ec1c5e6b4abd5ac0024e4a9c706546407bc03c644abd5ac0a557b9066c654640828c800a47bd5ac09f52ca106c654640f3e8a11147bd5ac0fc485ba670654640
  bbox:
  - -106.9576672
  - 44.7923592
  - -106.957461
  - 44.7925003
publishable: false
---

# 16000207 - Robinson--Smith House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix
round); candidate hash equals stage 5.
Rendered with `pipeline/render_gltf_png.py` (`render.png`, fixed isometric
view) and compared with the nomination photos. No generic generator, no
photo textures. Index/county README are the coordinator's; not touched
here. Status: **HELD (stage 3) / stage 5 PENDING-REJUDGE**. Nomination PDFs cache-first from NPS
pdfhost (fetched sequentially 2026-12-30, no 429); Mapillary not needed.

## Evidence (Section 7 read; embedded 2015 photos viewed)

- Photos PDF not digitized separately (NPS pdfhost returned placeholder);
  the Text PDF embeds the 2015 exterior photos + aerial parcel map, viewed.
- 1909 American Foursquare, three stories + full basement, ~1,400 sq ft on
  each of floors 1-2, 750 sq ft dormer third floor, front (east) porch
  ~350 sq ft spanning the facade on 12 round massive wood columns, 3 ft
  soffit overhang all round, knee brackets + dentils, narrow cedar
  clapboard (sage green, white trim in photos), asphalt-shingle hip roof,
  east dormer with three multi-pane windows, south bay with dentil row,
  blond brick chimney east of the bay with carved stone shoulder, oak front
  door with leaded sidelights, 5 broad porch steps. North 3+2 windows,
  west rear 2 doors + 2 windows below, 4 above. 1953 garage behind is
  non-contributing and unmodelled.

## Match decision / footprintProblem evidence

Point-in-footprint candidate `0bfd887f` (82.9 m2, 12.2 x 7.2 m) **rejected**:
far too small for the stated floor areas + porch. **Reassigned** to named
candidate `04768a16` "Robinson-Smith House" (251.5 m2, 16.5 x 15.7 m,
30.4 m from the NRHP point): exact Overture name plus published coordinates
44.79222,-106.95750 at its centroid converge on identity. FootprintProblem:
the named outline is oversize against 1,400 sq ft/floor + 350 sq ft porch
(~163 m2 expected vs 251.5 m2 outline), so the house (11 x 12 m body +
east porch) is modelled inside it; anchor unverified. Coordinator:
record reassignment + oversize evidence in index `footprintProblem`.

## Stages

1. Massing: Foursquare block, hip roof/wide eaves, east porch volume,
   south bay, south brick chimney.
2. Openings/features: porch piers + columns, oak door/sidelights,
   documented window counts per elevation, E/S/N dormers.
3. Materials/refinement: basement + dentil bands, knee brackets, porch
   rail/steps, chimney cap, porch pediment. Candidate = stage 3.

## Palette / heights

Sage-green clapboard, white trim, dark green-grey shingle roof, blond
brick chimney. Basement 0.85 m, eave 6.6 m, ridge 9.3 m, chimney 9.68 m.

## Gaps

- Footprint oversize (above); exact body position within outline estimated.
- Leaded glass and carved chimney scroll simplified; garage excluded.

## Judge reviews

# 16000207 Robinson--Smith House — Stage 3 Judge Review

Independent judge note: I am not the sculptor. This is an independent critical
judge pass on the stage-3 candidate only; no geometry was changed.
`candidate.gltf` was verified byte-identical to `rounds/stage-3.gltf`
(md5 42579607c2c485a49fb5bea593dfa1bd for both).

## Evidence summary

Cached nomination Section 7 and embedded 2015 photos in the Text PDF were
read/viewed (Photos PDF not digitized separately): 1909 American Foursquare,
three stories plus full basement, about 1,400 sq ft on each of floors 1-2 and
750 sq ft on the dormer third floor, east front porch about 350 sq ft spanning
the facade on 12 round massive wood columns, 3 ft soffit overhang, knee
brackets and dentils, narrow cedar clapboard (sage green, white trim in
photos), hip roof, east dormer with three multi-pane windows, south bay with
dentil row, blond brick chimney east of the bay with carved stone shoulder,
oak front door with leaded sidelights, five broad porch steps; north 3+2
windows, west rear 2 doors + 2 windows below and 4 above. README, render.png
and sculpt.py were checked; the triangular shards on window planes in the
render are triangulation/render artifacts — sculpt.py places regular
rectangular openings with the documented counts.

Identity flag: reassigned
FootprintProblem recommendation: too-big

The point-in-footprint candidate was rejected as too small and the model was
reassigned to the named 251.5 m2 outline (16.5 x 15.7 m), about 54% larger
than the roughly 163 m2 implied by 1,400 sq ft/floor plus the 350 sq ft
porch. Name/coordinate convergence makes the building plausible, but a
reassigned identity with an oversize outline and unverified anchor must not
be passed on component appearance. The modelled 11 x 12 m body plus porch is
sized from the text, not rooted in the outline, and its position inside that
outline is estimated.

## Scores

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.90 |

Verdict: HELD

Pass-bar assessment: fails. Mean 2.90 is below 3.5, Footprint 2.0 is below
the required footprint >= 3 (no other category is below 3). Ship everything
with this quality noted; do not withhold the model.

## Largest discrepancy

Footprint/identity: the oversize reassigned outline does not root the house.
The model floats as a text-sized block inside a much larger rectangle, so
placement, orientation within the parcel, and anchor are unverified — exactly
the failure the footprint-fit gate exists to catch, regardless of how
recognisable the Foursquare form is.

## Other discrepancies

- Dormers are placed outside the wall planes (east dormer centred beyond the
  east wall, over the porch roof; south/north dormers beyond the side walls),
  so they read as boxes stuck through the hip slope rather than dormers set
  into the roof as in the 2015 east-facade photo. Dormer faces render
  brown/orange, not sage clapboard with white trim.
- Porch columns are thin sticks (r=0.16 m) on low piers; the nomination and
  photos show massive round columns and a distinctive white X-pattern porch
  rail, which is replaced by a generic balustrade.
- South chimney is an untapered rectangular slab with no shoulder/carved
  stone scroll and reads oversize against the bay; the bay roof is a shallow
  cap rather than the dentilled bay top in the photos.
- Leaded sidelights, multi-pane-over-single sash pattern, and dentil rows
  are bands/blocks only; window glass is uniformly dark.
- The 1953 non-contributing garage is correctly excluded, but that does not
  cure the outline oversize.

## Fixes

1. Resolve the footprint before cosmetic work: verify against the parcel/
   aerial in the nomination and latest Overture whether the named outline
   merges porch, terrace, garage or neighbouring mass; if a correct-size
   footprint exists, rematch and re-root body, porch and anchor to it, and
   record the reassignment evidence in the index. Until then keep
   footprintProblem `too-big` and the anchor unverified.
2. Pull all three dormers back into the hip roof planes, shrink the east
   dormer to the photographed three-window gabled dormer, and give dormer
   cheeks/faces sage clapboard with white trim.
3. Thicken porch columns to the photographed massive proportion, model the
   X-pattern rail panels, and keep the five broad steps centred on the door.
4. Taper/shoulder the blond brick chimney east of the south bay and add the
   stone shoulder block; deepen the bay dentil cap.
5. Re-judge independently after a fix round; a pass requires the footprint
   question settled, not just better details.

## Re-judge (stage 5)

Independent critical re-judge (not the sculptor/fixer); no geometry changed.
Verified `candidate.gltf` byte-identical to `rounds/stage-5.gltf`
(md5 09d29feb47ab281a82ea1a4414698264). Checked README/JUDGE/render.png/
sculpt.py against cached nomination text and embedded 2015 photos/aerial.

Identity flag: reassigned
footprintProblem: too-big

The reassignment to the named 251.5 m2 outline and its ~54% oversize versus
the ~163 m2 implied by 1,400 sq ft/floor plus 350 sq ft porch are unchanged;
the 11 x 12 m body plus porch is still text-sized inside that outline with
estimated position and unverified anchor. A reassigned, oversize case must
not pass on component appearance, however improved the house itself is.

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 3.10 |

Verdict: HELD

Pass-bar assessment: fails. Mean 3.10 < 3.5 and Footprint 2.0 < 3, although
no other category is below 3. Ship with quality noted; do not withhold.

## Largest remaining discrepancy

Footprint/identity, unchanged from stage 3: the oversize reassigned outline
does not root the house, so placement within the parcel and the anchor remain
unverified. This, not the Foursquare detailing, is what holds the model.

Improved/regressed vs stage 3 (mean 2.90 -> 3.10): improved, no material
regression. Per-fix: (1) footprint resolution — not done, still too-big/
reassigned/unverified; (2) dormers pulled into the hip slopes (east front at
u=4.35 inside the wall plane, S/N likewise) with sage faces and the east
three-window dormer — done and legible in the render; (3) columns thickened
to r=0.24 m on solid piers, white X-pattern rail panels between piers, five
centre steps — done, though columns render as fluted clusters and the X
panels are small; (4) chimney given broad base, stone shoulder band and
narrower stack, bay dentil cap deepened — partly done, stack still reads as
a flat orange-brown slab with a token shoulder, not blond brick with carved
scroll; (5) independent re-judge — this section.

Regression/detail check: opening counts/bay rhythm remain regular and
documented per elevation; no irregular overlapping windows introduced.
Silhouette details checked against photos: dormers, porch pediment, X rail
and steps are evidenced; leaded sidelights and multi-pane sash remain
simplified dark panes, dentils/knee brackets are bands/blocks, and the wide
dark porch/hip roofs still dominate the sage walls more than in the photos.

Next fixes if HELD: (1) settle the footprint against the nomination aerial/
parcel and latest Overture — rematch/re-root if a correct-size outline
exists, otherwise keep too-big + unverified anchor recorded; (2) taper and
lighten the chimney to blond brick with a real shoulder profile; (3) add
sash division/leaded-glass suggestion and soften roof tone; then re-judge.
