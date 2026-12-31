---
nrhp_ref: '83004303'
name: Townsend Hotel
state: wyoming
county: Natrona
city: Casper
address: 115 N. Centre St.
gers_id: ddd596ca-c922-4014-8aae-5a21aec2efa1
status: held
footprint_problem: too-big
lon: -106.32487498461539
lat: 42.850665869230774
eave_height_m: 17.89
total_height_m: 18.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004303
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; southern-strip placement in ~3x merged footprint inferred,
    not independently verified (Mapillary 0), anchor outside modelled strip
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.32487498461539
  lat: 42.850665869230774
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000e000000bb05b75acc945ac05167ee21e16c4540b52b3e4fcd945ac0e626c522e16c4540deaaeb50cd945ac05c1a6437d86c454059b1aec0c6945ac09ddbdf34d86c45404202ebddc4945ac0081c0934d86c4540b963fbdac4945ac0fa02c46ee96c454004482355ca945ac023827170e96c454004482355ca945ac0591f6a36ea6c45405ce67459cc945ac0edde4037ea6c45402646e059cc945ac0eaebf99ae56c45402c8d4e4ccd945ac07fabd09be56c4540f6ecb94ccd945ac05d0f7052e26c4540bb05b75acc945ac0c84f9951e26c4540bb05b75acc945ac05167ee21e16c4540
  bbox:
  - -106.32503509521484
  - 42.850341796875
  - -106.32450103759766
  - 42.85089874267578
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; southern-strip placement in ~3x merged footprint inferred,
  not independently verified (Mapillary 0), anchor outside modelled strip
---

# 83004303 - Townsend Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; candidate = stage 3, hash-verified). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/manual/render_fit.py` (`render.png`, SW/west-front view; NW check
view compared for the W-plan light wells — north windows initially offset
inside because the footprint anchor (in the merged northern remainder) lies north of the hotel strip,
fixed by referencing outward normals to the hotel-strip centre).
No generic generator, no photo textures, no Mapillary needed. Index/county
README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**,
publishable false. Nomination Text+Photos fetched cache-first sequentially
from NPS pdfhost (200s, no 429) to the shared Wyoming NPS cache.

## Evidence (nomination Section 7 + continuation read; photos viewed)

1923 (Garbutt, Weidner & Sweeney), 5-story fireproof hotel at 115 N. Centre,
east side of Centre St, occupying its entire site: 70 ft frontage x 140 ft
depth, full basement. Rectangular plan changes to a "W" at Level 2: two
north-facing light wells, each ~11 ft wide (E-W) x 56 ft deep (N-S), divide
Levels 2-5 into thirds. Documented heights: Level 1-2 14'8, Levels 2/3/4
10 ft floor-to-floor each, Level 5 14 ft to roof deck, 3 ft parapet, 61'8
total; three brick mechanical penthouses (8x6x11 ft) + elevator/front-stair
penthouse. Masonic Temple abuts the south side for 100 ft to ~53 ft, facade
lapped into the Townsend facade. West facade in three parts: cast-stone base
(Levels 1-2; 3 glazing bays at Level 1, centre metal canopy on three tie
rods, four double modified-Doric pilasters, frieze with crest/garland panels,
projected cornice, Level-2 tympanum pierced by 8 double-hung windows on
decorative grilles, narrow elaborate cornice with shield over each window),
shaft (Levels 3-5; six vertical window rows, brick arches with cast-stone
keystones at Levels 3-4, projecting-brick panels between columns), capital
(three-band cornice: diamond-pattern lighter brick, corbelled band with 54
cast-stone/brick arches and pendants, dentil brickwork + soldier course +
cast-stone coping). North/east/south walls: exposed concrete column/slab ends
with reddish-brown brick infill, wood double-hung windows, brick sills,
concrete lintels at Level 5. Photos viewed: west front from southeast with
Masonic Temple abutting, back from northwest (HOTEL TOWNSEND roof sign, fire
escape, regular brick-infill windows), lobby, cast-stone close-up.

## Match decision / footprintProblem evidence

REASSIGNED. Top match-file candidates are neighbours ~160 m south across
2nd St — `e1f85e4e` Overture-named 'Rialto Theater' (dist 7.5 m from the NRHP
point) and adjacent unnamed strips — rejected: wrong identity, and none
matches the documented 70x140 ft / 5-story form. The NRHP point
(-106.324887, 42.848763) sits in/near 2nd St, ~185 m south of the building.
A direct scan of the local Wyoming Overture 2026-12-16.0 extracts found the
defensible footprint: `ddd596ca-c922-4014-8aae-5a21aec2efa1`, Overture-named
'Townsend Justice Center' (the hotel's successor use/name). Convergence:
west edge on the east side of Centre St (same west line as the Rialto and
Masonic Temple footprints); E-W depth 42.1 m = documented 140 ft (42.7 m);
south edge directly abuts the Overture-named 'Masonic Temple' footprint
(`dba893fe`), exactly as Section 7 describes. footprintProblem: too-big —
the outline is merged northward (61 m N-S vs documented 70 ft = 21.3 m
frontage; Overture ML height 10.72 m likewise reflects the merged complex,
not the documented 61'8), so the hotel is modelled in the southern 21.3 m
strip of the footprint only and the merged northern remainder is not
modelled. Anchor is the footprint ring vertex-mean (inside the merged
outline, north of the modelled strip), unverified; never the NRHP point.

## Stages

1. Massing: Level 1 rectangular 42.1 x 21.3 m; Levels 2-5 W-plan (south bar
   + three north prongs around two 3.35 x 17.07 m light wells); flat roof
   deck 17.89 m, parapet to 18.80 m; 3 mechanical + 1 elevator penthouses.
2. Openings/features: west 3 storefront bays, 8 Level-2 windows, 6 shaft
   rows x Levels 3-5; north prong windows Levels 1-5; east regular columns;
   south windows only above the Masonic abutment height; light-well windows.
3. Materials/refinement: cast-stone west base panel with re-cut openings,
   double pilasters, frieze/base cornice, three capital bands,
   shield/keystone ticks, centre canopy + tie rods, HOTEL TOWNSEND roof-sign
   ticks on east parapet, east fire-escape platforms/rails.

## Palette / heights

Reddish-brown/burgundy brick, natural-grey cast stone base/trim, dark roof
deck and glazing. Heights documented (see Evidence): roof deck 17.89 m,
parapet 18.80 m, penthouses/sign above. Render wall colour reads pale from
texture averaging; coded wall colour is reddish-brown brick.

## Gaps

Merged northern part of the footprint unmodelled (see footprintProblem);
sign lettering as ticks, not text; crest/garland, egg-and-dart and capital
arch/pendant ornament simplified to bands/ticks; interior lobby/marble stair
not modelled; basement/sidewalk vault not modelled.

## Stage 5 (judge fix, 2026-12-30; HELD mean 3.0, pending independent re-judge)

Implemented the judge's modelling fixes: south wall windows removed behind
the Masonic Temple abutment (western 100 ft / 30.5 m, to ~53 ft / 16.2 m) at
every level — south windows now only in the eastern ~40 ft beyond it
(x 20.5/24.0/27.5 m local, Levels 1-5); the 10 invented north Level-1
windows removed (that face abuts the unmodelled remainder); trim recoloured
from cream to natural-grey cast stone; capital bands 1 and 3 are now brick
(diamond/dentil ticks, dark pattern approximation) with cast stone only for
coping, keystones and shields, corbelled band 2 given arch/pendant ticks;
west base/shaft windows enlarged toward photo proportions; centre canopy
thinned to a metal canopy on three tie rods; fire-escape diagonal stair
flights added between east platforms. Brick texture carries the wall colour
directly (no near-white wash). `render.png` is now the SE view (east/back
elevation with fire escape and roof-sign ticks, plus the south wall) per
judge fix 5, re-rendered and viewed; a temporary SW check render (west front
+ south wall) was also viewed and not retained.

Placement verification (judge fix 1), honestly partial: the outline geometry
was re-derived locally — west, south and east edges run straight through the
modelled southern strip, the west-edge notch begins ~30 m north of the south
edge (outside the 21.3 m strip), E-W depth 42.1 m matches the documented
140 ft, and the south edge abuts the Masonic Temple footprint as Section 7
describes, so the southern strip is the only placement consistent with the
documented frontage/depth and the abutment. It is still NOT independently
verified against an aerial/current-address source: a Mapillary panorama
search on 2026-12-30 returned 0 panoramas within 250 m of the strip centre
(no imagery used, no attribution owed). The anchor remains the footprint
ring vertex-mean and lies in the merged northern remainder, about 24.6 m
north of the modelled strip centre (strip centre local x=8.29, y=-24.61 m
about the anchor) — placement MUST honour that model-origin offset and must
not assume the anchor is inside the modelled hotel; this is also recorded in
the glTF extras. `sculpt.py` is standalone/no-arg, embeds FOOTPRINTS
(gersId/version/outline), writes `candidate.gltf` beside itself and copies
it byte-identical to `rounds/stage-5.gltf`; stages 1-3 unchanged.
footprintProblem remains the single value `too-big`. Remaining uncertainty:
southern-strip placement inferred (see above), sign lettering as ticks,
capital ornament simplified. JUDGE.md not edited.

## Judge reviews

# Judge review — 83004303 Townsend Hotel

Independent judge: a separate agent who did not sculpt this model (not the
sculptor, not a same-agent second pass), judging very critically against
nomination Section 7 + continuation + photos, `sculpt.py`, `render.png`
(SW/west-front) and the NW check render, and `rounds/`. Extra scrutiny applied
to the reassigned, merged-footprint strip placement, which is unverified.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix/verification round, not withheld.

## Scores (0-5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **3.00** |

Verdict: HELD — pass-bar assessment: fails, mean 3.00 < 3.5 and footprint
fit 2.5 < 3 (no category below 3 except footprint fit). Ship with honest
quality noted; iterate/verify.

## Evidence checked

Nomination Section 7 + continuation read and photos viewed (west front from
southeast with Masonic Temple abutting, back from northwest with HOTEL
TOWNSEND roof sign and fire escape, lobby, cast-stone close-up): 1923 5-story
fireproof hotel, 70 ft frontage x 140 ft depth, east side of Centre St,
rectangular plan changing to a "W" at Level 2 (two north-facing light wells
~11 ft wide x 56 ft deep dividing Levels 2-5 into thirds), documented heights
(L1-L2 14'8, L2/3/4 10 ft each, L5 14 ft to roof deck, 3 ft parapet, 61'8
total), three brick mechanical penthouses + elevator/front-stair penthouse,
Masonic Temple abutting the south side for 100 ft to ~53 ft. West facade:
cast-stone base (Levels 1-2; 3 glazing bays, centre metal canopy on three tie
rods, four double modified-Doric pilasters, frieze, projected cornice,
Level-2 tympanum with 8 double-hung windows, narrow elaborate cornice with a
shield over each window), shaft Levels 3-5 with six window rows (brick arches
+ cast-stone keystones at Levels 3-4), capital three-band cornice
(diamond-pattern lighter brick, corbelled band with 54 cast-stone/brick
arches and pendants, dentil + soldier course + cast-stone coping). North/
east/south walls: concrete column/slab ends with reddish-brown brick infill.
The model reproduces the W-plan above a rectangular Level 1, documented
heights/parapet, penthouses, west 3-bay base / 8 Level-2 windows / 6 shaft
rows, canopy, roof-sign ticks and east fire-escape platforms.

## Identity check

Reassigned identity, defensible but not verified — scrutinised as such. The
top match-file candidates ~160 m south across 2nd St (Overture-named 'Rialto
Theater' etc.) are neighbours and were correctly rejected; the NRHP point sits
~185 m south in/near 2nd St and cannot be used. The chosen footprint
`ddd596ca-c922-4014-8aae-5a21aec2efa1` (Overture-named 'Townsend Justice
Center', the successor use) converges on three independent facts: west edge
on the east side of Centre St, E-W depth 42.1 m = documented 140 ft, and a
south edge abutting the Overture-named 'Masonic Temple' footprint exactly as
Section 7 describes. I decoded the footprint WKB independently: the outline
is 42.1 m E-W x 60.8 m N-S, merged northward, with straight west, south and
east edges through the modelled southern strip (the west-edge notch begins
~30 m north of the south edge, outside the strip), so the 42.1 x 21.3 m hotel
rectangle sits fully inside the merged polygon. But the strip placement
itself — hotel occupying exactly the southern 21.3 m (70 ft) — is inferred
from the documented frontage and the Masonic abutment, not verified against
an independent source, and the anchor (footprint ring vertex-mean) lies
inside the merged outline roughly 25 m north of the modelled strip's centre,
i.e. outside the modelled building. If any downstream placement assumes the
anchor is inside/on the model rather than honouring the model-origin offset,
the hotel will be misplaced northward into the merged remainder. That
unverified placement, on a footprint roughly three times the documented
frontage, is why footprint fit is 2.5 despite the strong identity
convergence. footprintProblem: too-big (single value).

## Largest discrepancy

The unverified merged-strip placement above is the largest discrepancy: the
model is a documented-size hotel inferred into the southern third of a merged
outline, with its anchor outside the modelled strip. Largest modelling
discrepancy: the south wall. Section 7 says the Masonic Temple abuts the
south side for 100 ft (west to east) to ~53 ft (16.2 m), yet the model puts
Level-5 south windows across all eight bays (47-53 ft, i.e. behind the
Masonic Temple) plus Level-4 windows on alternate bays, instead of confining
south windows to the eastern ~40 ft beyond the abutment (and essentially none
above it below the parapet). Secondary: capital bands 1 and 3 are cream trim
where the capital is brick (diamond lighter brick / dentil brickwork) with
only coping in cast stone; trim generally is cream [0.88, 0.83, 0.72] where
the cast stone is documented natural grey; west shaft/base windows read small
against the photos; the centre canopy is an oversized dark slab; north
Level-1 has 10 invented windows across a face that, in the merged outline,
abuts the unmodelled remainder; roof-sign lettering is ticks, not text. The
pale wall wash in the renders is a texture/render artifact, not geometry:
coded wall colour is reddish-brown brick [0.48, 0.30, 0.24] with brick
texture — scored as coded, with the trim/capital colour errors counted.

## Regression / detail check

Stage 1 -> 2 -> 3 compared via `rounds/`, `render.png` and the NW check
render. Candidate verified identical to stage 3: md5
`ea60ca6e2494a58a65f3b664c2794ffb` for both `candidate.gltf` and
`rounds/stage-3.gltf`. Stage 1 W-plan massing, light wells, parapet and
penthouses are preserved through stages 2-3; regular rectangular sash stay
regular with no panelization shards; the earlier north-window offset defect
(windows inside the prongs because the anchor lies north of the strip) is
fixed in the NW render — prong windows sit on the north faces. Stage 3 adds
base/pilasters/canopy/capital/sign/fire-escape without massing regression,
but adds the over-complications counted above (oversized canopy slab, cream
capital bands, sign ticks). Silhouette checked against Section 7/photos:
flat roof + parapet (no invented pitched roof), penthouses present at
documented size, sign on the east/back parapet as photographed.

## Specific fixes for next round

1. Verify the southern-strip placement independently before any pass claim:
   check the modelled strip against the Masonic Temple footprint abutment,
   the Centre St west line, and a current aerial/address source; record the
   verification in the README/index, and either move the anchor inside the
   modelled strip (sculpt origin) or document explicitly that placement must
   honour the origin offset from the merged-footprint anchor. Do not guess a
   new strip position without that evidence.
2. Fix the south wall: remove windows behind the 100 ft / ~53 ft Masonic
   abutment; put south windows only in the eastern ~40 ft beyond it.
3. Recolour trim to natural-grey cast stone and make capital bands 1 and 3
   brick (lighter diamond-pattern / dentil brickwork), cast stone only for
   coping, keystones and shields.
4. Enlarge west base/shaft windows toward photo proportions, thin the centre
   canopy to a metal canopy on tie rods, and remove or evidence the 10 north
   Level-1 windows.
5. Re-render the east/back elevation so the fire escape and roof sign can be
   judged against the back photo, not only inferred from sculpt.py.

Judge touched only this JUDGE.md; did not edit sculpt.py or README.md.

## Re-judge (stage 5)

Independent re-judge, not the sculptor; did not sculpt or fix. Evidence:
README stage-5 note and Section 7 summary (1923 five-story hotel, 70 ft
frontage x 140 ft depth, W-plan Levels 2-5 with two north light wells,
documented heights to 61'8 parapet, penthouses, Masonic Temple abutting the
south side for 100 ft to ~53 ft, cast-stone west base/shaft/capital),
`sculpt.py` stage-5 geometry, `render.png` (SE/east-back view, viewed,
including a brightened crop to check the south wall), and prior stage-3
judge (HELD, mean 3.0). No Overpass used. Verified `candidate.gltf` is
byte-identical to `rounds/stage-5.gltf`
(sha256 ee1fe44706aa6d77e5291d6cecf421c180ed5245611701bd61d31a2e8648c076).

Identity: defensible but still not independently verified. The reassigned
footprint `ddd596ca-c922-4014-8aae-5a21aec2efa1` (Overture-named "Townsend
Justice Center") converges on the Centre St west line, 42.1 m E-W depth =
documented 140 ft, and a south edge abutting the Masonic Temple footprint;
the Rialto-area candidates and the NRHP point ~185 m south were rightly
rejected. Stage 5 re-derived the outline geometry and documented the
origin offset in the glTF extras (anchor in the merged northern remainder,
~24.6 m north of the modelled strip centre, placement must honour the
offset), but a Mapillary search returned 0 panoramas within 250 m and no
aerial/current-address verification was obtained, so the southern-strip
placement remains inferred.

footprintProblem: `too-big` (single allowed value; outline merged northward
to ~61 m N-S against the documented 21.3 m frontage, hotel modelled only in
the southern strip).

| Category | Score /5 |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 2.5 |
| **Mean** | **3.3** |

Verdict: HELD — pass-bar assessment: mean 3.3 < 3.5 and footprint 2.5 < 3
(no other category < 3), so the pass bar (mean >= 3.5, no category < 3,
footprint >= 3) is not met. Ship-everything: ships with honest quality/
placement noted and held for independent placement verification, not
withheld.

## Largest remaining discrepancy

The unverified merged-strip placement: a documented-size hotel inferred
into the southern third of a footprint roughly three times its frontage,
with the anchor outside the modelled strip. The modelling fixes themselves
land — south windows now only in the eastern ~40 ft beyond the Masonic
abutment (visible as three columns at the east end of an otherwise blank
south wall in the SE render), the 10 invented north Level-1 windows are
gone, trim is natural-grey cast stone, capital bands 1 and 3 are brick with
diamond/dentil/arch ticks and cast stone only for coping/keystones/shields,
west windows are enlarged, the canopy is thin on three tie rods, and the
east fire escape has diagonal flights. Secondary discrepancies: brick reads
flat dark reddish-brown with no exposed concrete column/slab ends on the
north/east/south walls, roof-sign lettering remains ticks, and capital
ornament is simplified to ticks.

Regression check: stage 3 -> 5 compared via README/sculpt.py/render. W-plan
massing, light wells, parapet, penthouses and east-back rhythm are
preserved; regular sash stay regular with no panelization shards; the
south/north window removals and capital/canopy/fire-escape changes add no
silhouette regression and no invented pitched roof or spire. The west front
is judged from sculpt.py, not the SE render.
