---
nrhp_ref: '94001135'
name: King, C. H., Company, and First National Bank of Shoshoni
state: wyoming
county: Fremont
city: Shoshoni
address: 127 Main St.
gers_id: 94d4ef70-5154-49f0-805e-d7259ddf11dc
status: finished
held_reason: null
footprint_problem: none; named footprint 33.6x14.8 m matches documented 50x110 ft,
  east facade short end / north side long side as described
lon: -108.1080713
lat: 43.2353582
eave_height_m: 7.6
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001135.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001135.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001135
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.1080713
  lat: 43.2353582
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000004e380543e7065bc09d47c5ff1d9e4540137c783be7065bc0899c1958229e45402159c004ee065bc03cd1bf6e229e454092b5e10bee065bc07afb18181e9e45404e380543e7065bc09d47c5ff1d9e4540
  bbox:
  - -108.1082792
  - 43.2352905
  - -108.1078633
  - 43.2354258
publishable: true
---

# 94001135 - King, C. H., Company, and First National Bank of Shoshoni

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, NE view) and visually compared with the nomination NE photo. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 continuation read, photos viewed (1994: NE view of east facade + north side, oval-window detail, storefront views). c.1906 two-story frame commercial building (Yellowstone Drug), documented overall 50x110 ft, pressed-metal siding imitating rock-faced ashlar, metal sloped roof behind parapet, poured-concrete foundation. East facade: two recessed entries separated by substantial pressed-metal pilaster with egg-and-dart molding; King Co. south half (larger entry, non-original wood door + transom flanked by stationary glass, 2-lite storefront south, covered clerestory), First National Bank north half (entry covered with pressed metal, concrete steps remain, oval ornamental stained-glass window with 4 narrow keystones, large stationary storefront with smaller lites on three sides); ornamental secondary pressed-metal cornice above first story, four symmetrical double-hung upper windows, primary pressed-metal cornice with five brackets and medallion blocks, corner/edge pilasters. North side (Hwy 20/26): three entries, bank storefront windows, mid-facade upstairs entry, additional recessed-entry storefront with covered clerestory, smaller rear library storefront, irregular double-hung upper windows (one paired), simpler dentil cornice. West rear: outside upper-story stair under corrugated plastic, imitation-brick pressed metal, hopper windows, parapet above roof.

## Match decision / footprintProblem evidence

Top candidate 94d4ef70 accepted: Overture-named "C. H. King Company and First National Bank of Shoshoni" (name-sim 0.92), rectangle 33.6x14.8 m vs documented 110x50 ft (33.5x15.2 m), east short facade / north long side matching the description, at Main St / Hwy 20/26 corner. Adjacent southern footprint ab02dbfa rejected as the neighbouring building. footprintProblem: none. Anchor unverified.

## Stages

1 Massing: footprint prism, parapet, sloped metal roof behind parapet. 2 Openings/features: east storefronts/entries/oval disc/covered bank entry + steps/four upper windows, north entries/storefronts/irregular upper windows, west rear stair + cover/hopper windows, south sparse windows, chimney. 3 Materials: secondary + primary cornices, five east brackets, north dentil brackets, east pilasters + ornament block, medallion discs, concrete foundation, unlettered sign panels. Render (NE) viewed: east facade rhythm and long north storefront side read correctly; oval window small at this angle.

## Palette / heights

White pressed-metal ashlar-imprint siding, grey metal roof, near-black sash/signs. Heights photo-estimated: cornice 7.6 m, parapet 8.5 m.

## Gaps / unmodelled complex members

Egg-and-dart molding, stained-glass leading and sign lettering not modelled; oval window is a disc approximation; west stair is stepped approximation under a shed cover; interior vault/Masonic lodge out of scope. No Mapillary needed.

## Judge reviews

# Independent Judge — 94001135 King, C. H., Company, and First National Bank of Shoshoni

Independent critical judge; I did not sculpt this model. Judged 2026-12-30
from cached evidence only (no new NPS fetch, no Overpass): nomination
Text/Photos in the shared Wyoming NPS cache
(`wyoming-2026-12-30/nps-cache/94001135*`, Section 7 continuation read,
photos 1/3/7/9 viewed — NE corner, east facade, north side, south
neighbours), `README.md`, `sculpt.py`, and `render.png` (NE view).

Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-3.gltf` (sha256
`123475972979701c21e47f211ba2f3d573dee66bc926087f2606d5fdd7947897`);
stages 1 and 2 have distinct hashes, so the stage progression is real.

## Evidence and identity

Section 7: c.1906 two-story frame commercial building (Yellowstone Drug),
documented overall 50 × 110 ft, pressed-metal siding imitating rock-faced
ashlar, metal sloped roof behind parapet, poured-concrete foundation.
East facade: two recessed entries separated by a substantial pressed-metal
pilaster with egg-and-dart molding; King Co. south half (larger entry,
non-original wood door + transom flanked by stationary glass, 2-lite
storefront south, covered clerestory), First National Bank north half
(entry covered with pressed metal, concrete steps remain, oval ornamental
stained-glass window with 4 narrow keystones north of the entry, large
stationary storefront with smaller lites on three sides north of the
oval); ornamental secondary pressed-metal cornice above the first story,
four symmetrical double-hung upper windows, primary pressed-metal cornice
with five brackets and medallion blocks, corner/edge pilasters. North
side (Hwy 20/26): three entries, bank storefront windows, mid-facade
upstairs entry, additional recessed-entry storefront with covered
clerestory, smaller rear library storefront, irregular double-hung upper
windows (one paired, one filled upper door), simpler dentil cornice.
West rear: outside upper-story stair under corrugated plastic,
imitation-brick pressed metal, hopper windows, parapet above roof.
Photos confirm the pale ashlar-imprint block, east four-window rhythm,
oval window between King entry and bank storefront, and the long,
irregular north elevation.

Identity is firm: Overture-named "C. H. King Company and First National
Bank of Shoshoni" (name-sim 0.92) at 127 Main St., rectangle
33.6 × 14.8 m (bbox ~33.7 × 15.0 m) against documented 110 × 50 ft
(33.5 × 15.2 m), east short facade / north long side as described,
adjacent southern footprint correctly rejected as the neighbour.

footprintProblem: `none` (single value; named footprint matching the
documented plan). Anchor is the footprint ring vertex-mean, unverified —
the only footprint caveat.

## Scores

| Category | Score / 5 | Basis |
| --- | ---: | --- |
| Massing | 4.0 | Two-story parapeted block on the documented 50 × 110 ft plan, cornice 7.6 m / parapet 8.5 m photo-estimated, east/north orientation correct; docked because the sloped metal roof behind the parapet renders as a prominent flat grey slab filling the parapet, and heights are unverified estimates. |
| Openings | 3.5 | East rhythm largely right — King storefront/entry/transom, oval window, bank storefront, four symmetrical upper windows — and north entries/storefronts/irregular upper windows follow Section 7. Docked for order/type errors: oval placed south of the covered bank entry (Section 7: oval north of it, storefront north of oval), covered entry rendered as a dark opening instead of flush pressed metal, one extra north upper window (seven openings modelled; photo shows six openings, one paired) and the filled upper door omitted. |
| Features | 3.5 | Secondary + primary cornices, five east brackets, north dentil brackets, east pilasters, medallion discs, concrete foundation, sign panels, west stair/cover all attempted. Egg-and-dart, stained-glass leading and lettering absent (acceptable at scale, noted); medallions read as black dots, centre pilaster ornament as a black block, and a chimney is added with no Section 7 or photo basis. |
| Materials | 3.5 | White pressed-metal ashlar-imprint siding, grey metal roof, near-black sash/signs match the photos' pale block with dark trim; docked because ashlar texture barely reads, west imitation-brick siding is not distinguished, and sign panels are plain black slabs vs the lettered Yellowstone Drug signs. |
| Footprint | 4.0 | Named footprint matching documented dimensions and orientation within ~0.2 m; only the unverified vertex-mean anchor keeps this from higher. |
| **Mean** | **3.7** | |

## Verdict

**PASS — publishable.** Ship honest with this quality recorded; the
discrepancies below are refinement items, not blockers. The model is
recognisably this building from the NE corner that the nomination photos
privilege, on the right footprint at the right size.

Pass bar: mean ≥ 3.5, no category < 3, footprint ≥ 3. This model clears
all three: mean 3.7, lowest category 3.5, footprint 4.0.

## Largest discrepancy

East-facade order around the bank half: the model runs King entry →
oval disc → dark covered-entry rectangle → bank storefront south-to-north,
but Section 7 runs King entry → pilaster → covered bank entry (flush
pressed metal, steps remain) → oval window → bank storefront. The oval —
the facade's signature ornament — is on the wrong side of the bank entry,
and the covered entry reads as an open dark doorway rather than metal
siding with orphaned concrete steps. It is the one place the render
contradicts the text on the primary facade.

## Other discrepancies

- Roof: flat grey slab at parapet height vs sloped metal roof set behind
  and below the parapet; from above/behind this is the model's largest
  silhouette simplification.
- North upper windows: seven openings modelled vs six (one paired) in
  photo 7; spacing regularised toward the rear; filled-in upper door
  omitted; AC-unit window approximated as a plain window.
- Invented chimney on the roof and two sparse south upper windows —
  south is the party/neighbour side (photo 9) with no documented
  openings; neither feature has a Section 7 basis.
- Secondary cornice band carried around all four sides; documented on
  the east facade (north has the simpler dentil cornice at the top, west
  imitation brick) — the all-round band slightly homogenises the sides.
- Medallion blocks and pilaster ornament read as black dots/block;
  egg-and-dart molding, oval keystones/leading, and sign lettering
  unmodelled; west stair is a stepped approximation and its corrugated
  cover a solid shed roof.

## Fixes (in priority order)

1. Reorder the bank half: flush pressed-metal covered entry with steps
   south of the oval, oval north of it, bank storefront north of the
   oval; give the oval a pale stained-glass tone and keystone ticks.
2. Drop the roof plane below/behind the parapet as a visible slope;
   remove the invented chimney and south windows, or evidence them.
3. Correct north upper windows to six openings (one paired) at photo
   spacing; add the filled upper door as a flush panel.
4. Confine the secondary cornice to the east (and as evidenced north),
   lighten medallions/ornament to pressed-metal tone, distinguish west
   imitation-brick siding.
5. Verify anchor against the Main St./Hwy 20/26 corner.

## Regression / detail check

No stage regression found: stage 1 massing → stage 2 openings/features →
stage 3 materials is monotonic and candidate equals stage 3. Generic
detail check: regular double-hung/storefront windows are kept regular
without invented complication; the failures are omission/order (oval vs
covered entry, extra north window, invented chimney/south windows), not
over-detailing. Silhouette — long pale two-story block, parapet, east
four-window facade, irregular north side — matches the nomination photos;
the flat roof slab is the only silhouette-level simplification.
