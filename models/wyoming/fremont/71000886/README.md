---
nrhp_ref: '71000886'
name: Faith Hall
state: wyoming
county: Fremont
city: Ethete
address: In Ethete
gers_id: 68c55f36-efb9-4ef3-9065-45fef792f9b6
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; complex-partial/provisional identity within 14-building St
  Michael's Mission oval; other buildings unmodelled
footprint_problem: one-of-several; chosen footprint is one building of the mission
  oval and its identification as Faith Hall is provisional (unsure-match evidence
  below)
lon: -108.7729294
lat: 43.0251509
eave_height_m: 4.2
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000886.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000886.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000886
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; complex-partial/provisional identity within 14-building St
    Michael's Mission oval; other buildings unmodelled
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.7729294
  lat: 43.0251509
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000f7f6f8ce79315bc05481a4993883454092d5631179315bc0c72e51bd35834540caf7318b75315bc0b47570b0378345402f19c74876315bc0d6879a8d3a834540f7f6f8ce79315bc05481a49938834540
  bbox:
  - -108.7730596
  - 43.0250775
  - -108.7727993
  - 43.0252244
publishable: false
---

# 71000886 - Faith Hall

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement, judged HELD 2.5), `stage-5.gltf` (fix round); `candidate.gltf` equals stage 5 (hash-verified, sha256 `1e53918c0af729119915d361723f3590fadabf0fc838a06e65033fba95556b4f`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, az 105) and visually compared with nomination photo 1. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE not touched. Status: **HELD (stage 3), stage-5 PENDING-REJUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos fetched 2026-12-30 to shared cache; Section 7 read, photos viewed as contact sheet (3 views + captions: Parish Hall/Thrift shop/Balcom House; Natalie May Cottage/Gym/St. Martha's Cottage; oval view). The nomination is titled **St. Michael's Mission**, a district: mission buildings around a tree-fringed oval, the log Church of Our Father's House on the western side facing east, the other buildings of field rock and smooth washed river stone — school house, staff homes, two large Child Care Center homes, post office, bead shop, St. Martha's Cottage. Buildings around the oval built 1910-1917, church moved in and enlarged 1920, gymnasium added 1926, school burned 1953 and not rebuilt. Match-file name "Faith Hall" is the stone gymnasium/parish hall (secondary sources: "Faith Hall, the stone gymnasium"; Faith Hall Community Center restoration grant, listed on the National Register). Nomination photo 1 (group-captioned "Parish Hall, Thrift shop and Balcom House") shows stone buildings on the oval, but does not identify which is Faith Hall: the cropped right-foreground building has an offset door and arched white-sashed windows, while a separate-looking gabled building behind the flagpole shows two arched windows on its gable end -- the two may be different buildings (stage-3 judge). A web search 2026-12-30 for a Faith Hall site plan/location within the oval found no confirming source, so identity remains provisional; no rematch was made.

## Match decision / footprintProblem evidence

Top candidate 68c55f36 accepted **provisionally**: unnamed, score 15.5, 24.5 m from the NRHP point (nearest of five), 194.8 m2, 18.7x10.3 m rotated rectangle (long axis 20.6 deg from east), Overture height 4.0 m — hall-sized and tangent to the oval's north-east side, consistent with the photographed stone hall. Other candidates rejected for this building: 206511c8 (307.7 m2 irregular, SE), f759c3f3 (611.4 m2 merged-looking block south), c047d1fd (5x12.6 m) and 5b47f022 (8.7x11.1 m) too small/far south for a gymnasium hall. footprintProblem: **one-of-several** — this is one building of a 14-contributing-building district, and which oval building is Faith Hall cannot be confirmed from the nomination alone (unsure-match aspect flagged for the judge). Complex-partial: log church, cottages, school site and other oval buildings unmodelled. Anchor unverified.

## Stages

1 Massing: stone hall prism on footprint, low gable roof. 2 Openings/features: arched windows + centre doors both long sides, arched gable-end windows + gable vents, steps, chimney. 3 Materials: stone texture, water table/eave bands, corner stones, door hood on posts (judged HELD 2.5: identity provisional/complex-partial, invented mirrored symmetry and trim, pale smooth walls).
5 Fix (this round, PENDING-REJUDGE): identity/complex-partial flags kept honestly -- no confirming source found, FOOTPRINTS/anchor unchanged, other oval buildings still unmodelled. Removed all judge-named invented detail: mirrored far-side and gable-end openings, gable vents, chimney, door hood/posts, steps, corner stones, pale bands. Kept only a partial photographed-type elevation on one long side (three broader arched light-sashed windows at irregular spacing, one offset plain door with light surround, no keystones/transom); all other elevations blank rather than invented. Wall colour darkened to field-rock/river-stone tone (glTF baseColorFactor 0.30/0.25/0.20; `render_fit.py` averages the light stone texture, so `render.png` reads paler than the model material).

## Palette / heights

Dark field-rock/river-stone walls, dark roof, light sash. Eave 4.2 m (Overture height 4.0 m), ridge 6.3 m — photo-estimated for a provisionally identified building.

## Gaps / unmodelled complex members

All other St. Michael's Mission oval buildings unmodelled (complex-partial). Identity of this footprint as Faith Hall provisional — judge should check against a site plan/aerial. Interior, flagpole and oval landscaping not modelled. No Mapillary needed.

## Regression / detail check (stage 5 vs stage 3)
No regression: massing/roof/footprint unchanged; complexity only removed.
Arched windows are regular and broader, no keystone/vent/hood silhouette
detail remains to misread; blank elevations are labelled undocumented, not
a claim the real building is blank. Largest discrepancy (identity within
the oval / complex-partial) is unresolved by available evidence and stays
HELD pending a site plan, aerial, or sourced Faith Hall location.

## Judge reviews

# Independent Judge — 71000886 Faith Hall (St. Michael's Mission), Ethete

Independent critical judge; I did not sculpt this model. Judged 2026-12-30
from cached evidence only (no new NPS fetch, no Overpass): nomination
Text/Photos in the shared Wyoming NPS cache
(`wyoming-2026-12-30/nps-cache/71000886*`, Section 7 read, photo sheet and
photo 1 viewed), `README.md`, `sculpt.py`, and `render.png`.

Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-3.gltf` (sha256
`ccd3dd979db3d24e0a36969fbcd1733008e37a59fe232f0fabf728276fae1935`);
stages 1 and 2 have distinct hashes, so the stage progression is real.

## Evidence and identity

The nomination is not for a single hall. It is titled **St. Michael's
Mission**, a district: buildings around a tree-fringed oval, the log
Church of Our Father's House on the western side facing east, the other
buildings "built from field rocks and smooth washed stones from the
river" — school house, staff homes, two large Child Care Center homes,
post office, bead shop, St. Martha's Cottage; oval buildings 1910–1917,
church moved/enlarged 1920, "in 1926 a gymnasium was added," school
burned 1953. Section 7 gives no building-specific description,
dimensions, or opening count for Faith Hall / the gymnasium / the parish
hall. The photo captions name groups, not single buildings: photo 1
"Parish Hall, Thrift shop and Balcom House," another "Natalie May
Cottage, Gym, St. Martha's Cottage," plus an oval view.

The README's identification of the match-file name "Faith Hall" with the
stone gymnasium/parish hall rests on secondary sources, and the chosen
footprint (GERS `68c55f36-efb9-4ef3-9065-45fef792f9b6`, unnamed, score
15.5, 24.5 m from the NRHP point, nearest of five, 194.8 m²,
18.7 × 10.3 m, Overture height 4.0 m) is explicitly provisional. Photo 1
itself shows why appearance cannot settle this: the right foreground is
a stone building with a door and arched, white-sashed windows along the
road, while behind the flagpole a separate-looking gabled stone building
presents two arched windows on its gable end. Which of these (or which
other oval building) is Faith Hall cannot be confirmed from the
nomination alone, and the model — a symmetric long hall with both a
six-window long side and two-window gable ends — risks conflating two
adjacent oval buildings into one.

Identity verdict: **provisional, unconfirmed.** This is a
complex-partial model: one building of a 14-contributing-building
mission district, with the log church, cottages, and all other oval
buildings unmodelled. It must not pass on appearance.

footprintProblem: `one-of-several` (single value; the unsure-match
aspect is the identity caveat above, not a second footprint problem).
Anchor is the footprint ring vertex-mean, unverified.

## Scores

| Category | Score / 5 | Basis |
| --- | ---: | --- |
| Massing | 3.0 | Plausible one-story stone hall prism on the footprint (18.7 × 10.3 m, eave 4.2 m, ridge 6.3 m, low gable), but the dimensions are the footprint's, not documented for Faith Hall, and the roof/gable form is not verified against an identified building. |
| Openings | 2.5 | Arched window type matches photo 1, but the count and symmetry are invented: six arched windows plus a centre door mirrored on both long sides, two arched windows plus a gable vent on both ends. Photo 1 shows white-sashed arched windows and a door that is not demonstrably centred; no source gives this rhythm. |
| Features | 2.5 | Chimney near one end is plausible; the door hood on posts, steps on both long sides, gable vents, and corner stones are undocumented additions. Flagpole/oval setting omitted (acceptable for the building, noted). |
| Materials | 2.5 | Render reads as smooth pale grey-beige walls with a very dark roof; the field-rock / washed-river-stone walling that is the nomination's one firm material fact does not read as stone, and the photographed stone is much darker. Stone texture is effectively invisible at render scale. |
| Footprint | 2.0 | One-of-several in a 14-building district, identity within the oval provisional, unnamed footprint 24.5 m from the NRHP point, anchor unverified, rest of the complex unmodelled. |
| **Mean** | **2.5** | |

## Verdict

**HELD — does not pass.** Ship honest with this quality recorded;
`publishable` should remain false and the held reason should keep both
"complex-partial" and "provisional identity."

Pass bar: mean ≥ 3.5, no category < 3, footprint ≥ 3. This model fails
all three: mean 2.5, Openings/Features/Materials/Footprint below 3, and
footprint 2.0. Even a better-looking hall could not pass until the
building's identity within the oval is confirmed.

## Largest discrepancy

Identity, not detailing: the model presents one symmetric stone hall as
"Faith Hall," but neither the nomination text nor its group-captioned
photos identify which oval building Faith Hall is, and photo 1 suggests
the long roadside elevation and the two-window gable end may belong to
different buildings. The single-building model of a 14-building district
is therefore an unverified attribution, however hall-like it looks.

## Other discrepancies

- Invented symmetry: identical openings on both long sides and both
  gable ends; the photographed elevation is not shown to be symmetric
  and the far side is undocumented.
- Window sash: model windows are tall, narrow, and dark; photo 1
  windows are broader arched openings with light/white sash subdivisions.
- Materials: pale smooth render vs dark field-rock/river-stone walls;
  invented pale water-table/eave bands and corner stones lighten it
  further.
- Door treatment: centre door with hood on posts is undocumented;
  photo 1 shows a plain doorway with light surround, offset in the
  visible elevation.
- Heights (eave 4.2 m, ridge 6.3 m, chimney 7.0 m) are photo/Overture
  estimates for an unidentified building, not documented values.

## Fixes (in priority order)

1. Confirm identity before any re-sculpt: site plan, aerial imagery, or
   a sourced Faith Hall location within the oval; if the footprint is a
   different oval building, re-match or relabel rather than detailing
   this one. Record the confirming source in the README.
2. Decide district scope honestly: either model the other contributing
   oval buildings or keep complex-partial held status permanently
   visible; do not let one hall stand for the district.
3. If identity is confirmed, re-derive openings from that building's
   photographed elevation only; remove mirrored far-side/end openings
   unless evidenced, widen arched windows, and give them light sash.
4. Make stone read: darker, coarser field-rock/river-stone wall colour
   and texture; drop or evidence the corner stones, bands, and door
   hood.
5. Verify anchor/orientation against the confirmed building, not the
   NRHP point.

## Regression / detail check

No stage regression found: stage 1 massing → stage 2 openings/features →
stage 3 materials is monotonic and candidate equals stage 3. Generic
detail check fails on over-complication: regular arched windows have
been multiplied symmetrically and dressed with invented trim (hood,
corner stones, bands, vents) beyond the evidence — detail added where
identity evidence is missing. Silhouette is a generic gabled hall; no
silhouette feature ties it specifically to Faith Hall.

## Re-judge (stage 5)

Independent re-judge; I did not sculpt or fix this model. Candidate
verification: `candidate.gltf` is byte-identical to `rounds/stage-5.gltf`
(sha256 `1e53918c0af729119915d361723f3590fadabf0fc838a06e65033fba95556b4f`).

Identity: **provisional, unconfirmed, complex-partial.** This remains one
provisionally identified hall from the 14-contributing-building
St. Michael's Mission district; no site plan, aerial, or sourced Faith Hall
location confirms this footprint within the oval, and the other oval
buildings remain unmodelled. It must not pass on appearance.

footprintProblem: `one-of-several`

| Category | Score / 5 |
| --- | ---: |
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.0 |
| Materials | 2.5 |
| Footprint | 2.0 |
| **Mean** | **2.7** |

Verdict: **HELD — does not pass.** Pass bar: mean ≥ 3.5, no category < 3,
footprint ≥ 3. This fails all three: mean 2.7, Materials and Footprint
below 3, and footprint 2.0. Provisional identity/complex-partial status
alone blocks passing regardless of appearance.

## Largest remaining discrepancy

Identity within the oval is still unresolved: the model is a plausible
stone-hall type, but there is still no confirming evidence that this
footprint is Faith Hall rather than another oval building, and one hall
cannot represent the 14-building district. The blank elevations are honest
about missing evidence, not evidence that the real building is blank.

Improved / regressed per fix:
- Mirrored far-side and gable-end openings, gable vents, chimney, door
  hood/posts, steps, corner stones, and pale bands removed: **improved**;
  invented symmetry and trim no longer compound the identity problem.
- One long side now has three broader arched windows at irregular spacing
  and one offset plain door: **improved** against photo 1's type, though
  the exact count/spacing remains undocumented for this footprint and the
  render sash still reads dark with only a thin light division.
- Wall base colour darkened to 0.30/0.25/0.20 in the glTF: **improved in
  material value**, but `render.png` still reads smooth mid grey-brown and
  field-rock/river-stone texture does not read at render scale.
- Identity, footprint, anchor, and complex scope unchanged: **neither
  improved nor regressed**; still provisional/complex-partial.
- No fix regressed massing, roof, or footprint.

Regression / detail check: no regression from stage 3; complexity was only
removed. Detail check now passes on over-complication — regular arched
windows are no longer multiplied symmetrically or dressed with invented
hood/vents/corner stones — but silhouette remains a generic gabled hall
with no feature tying it specifically to Faith Hall.

Next fixes:
1. Confirm identity with a site plan, aerial imagery, or sourced Faith
   Hall location within the oval; re-match/relabel if this is another
   building.
2. Decide district scope: model other contributing oval buildings or keep
   complex-partial held status permanently visible.
3. Only after identity is confirmed, derive all elevations from that
   building's evidence and make dark field-rock/river-stone walling read
   in render, with light sash as photographed.
