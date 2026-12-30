---
nrhp_ref: '100011893'
name: John J., Sr. and Rose Andrade Property
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-493 Lehua Street
gers_id: 57fac888-ad89-4ed3-a26b-30678f3fe476
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity reassignment 8aa31886->57fac888 plausible but unconfirmed
  (no parcel evidence)
lon: -155.4692026125
lat: 20.0795824
eave_height_m: 7.0
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011893.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011893.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011893
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; identity reassignment 8aa31886->57fac888 plausible but unconfirmed
    (no parcel evidence)
  sculptor_agent: 988907ee-26b9-41c0-8d04-42f4ba09fbb8
  judge_agent: 62c9cfb7-6c25-4d29-9e40-5c6560c1ead3
  fix_agent: 6a80705d-bfcd-45ac-a153-928e3ffb69bd
  rejudge_agent: 97ed4742-afa8-497e-b2c0-94a943a6e554
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.4692026125
  lat: 20.0795824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002d5beb8b046f63c086d3388a621434408cbf48c3046f63c04f35c4c25a143440d86bd509036f63c0cdbe3cae571434403d4bebca026f63c06ac6fda25f1434402bc65455036f63c00ad2318c60143440728cbf48036f63c063fd5536621434409cdabeec036f63c015747b496314344099e3cbfa036f63c004e1af6e611434402d5beb8b046f63c086d3388a62143440
  bbox:
  - -155.4693314
  - 20.0794629
  - -155.4690909
  - 20.07964
publishable: false
---

# 100011893 - John J., Sr. and Rose Andrade Property

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

NPS PDFs placeholder PNGs; no state nomination PDF found. Substitute: Historic Hawaii summary (one/two-story wood commercial/residential buildings c.1920-1973, former Andrade Hotel, squarish single-story Ohia Lanai), SAH Archipedia (two-story clapboard Andrade hotel/restaurant 1924, cavetto cornice extending Ikeuchi cornice line, corrugated awnings), and street photo viewed (pale-green 2-story ANDRADE BLDG 1924, 6 paired upstairs windows, storefronts, continuous awning, shingle east gable end).

## Match decision

REASSIGNED: queue-top 8aa31886 (1.4 m from parcel point, 9.9x14.1 m, Overture height 3.03 m) is a north secondary building, not the principal Andrade Building. Modeled 57fac888 (334.4 m2, 22.6 m Mamane front, rear appendage notch) which abuts Ikeuchi's Hilo wall - Ikeuchi nomination: 'The Hilo-side wall structure directly abuts the Andrade Building' - and matches the photo's long 6-bay facade east of the Ikeuchi store. Coordinator: index GERS should be 57fac888, not 8aa31886. Remaining property buildings (incl. 8aa31886, Ohia Lanai) not modeled.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/awning/porch features.
3. Materials/refinement: trim bands, brackets/steps, palette.

## Palette / heights

Eave 7.0 m, total 8.1 m (see sculpt.py docstring for basis).

## Gaps

No nomination text/photos; rear/east fenestration and rear appendage height estimated; name lettering not modeled.

## Stage 5 (fix round, re-judge pending)

Judge HELD (mean 2.90): identity/footprint, facade legibility, palette.
Fixes: main/appendage rectangles refitted to the footprint outline
(main u -11.3..11.35, v -10.9..2.65; appendage u -4.16..4.21, v 2.65..5.62;
modelled plan ~333 m2 against the 332.9 m2 footprint, notch respected).
Note: the judge's ~373 m2 overfill figure does not reproduce — the previous
rectangles summed to ~330 m2 — but the refit is closer to the outline
regardless. Identity reassignment (8aa31886 -> 57fac888) cannot be confirmed
from evidence in cache (NPS PDFs placeholders, no state nomination, no parcel
record); the abutment/photo reasoning in Match decision stands and index
confirmation remains the coordinator's, with Ohia Lanai/other buildings
unmodelled. Front: six paired upstairs windows read as 12 rectangles (finer
0.8 m panelization), storefronts clear of a continuous corrugated awning,
cavetto brackets proud of the parapet, and a distinct trim name-board zone on
the parapet (lettering itself not modelled). Palette: pale-green clapboard
now renders via baseColorFactor + light texture, corrugated grey roof, and
weathered-shingle gable ends distinct from wall/roof (ridge along Mamane,
shingle east gable as in the street photo). Invented rear/east fenestration
reduced to a sparse set and labelled estimated. Quality verdict unchanged
pending re-judge.

## Judge reviews

# JUDGE — 100011893 John J., Sr. and Rose Andrade Property

Independent judge (did not sculpt). Agent identity note: independent judge (did not sculpt) — separate critical judge per SKILL.md judge loop; sculptor's README/sculpt.py read for identity/footprint caveats only, geometry not edited. Viewed `render.png` plus an opposite-elevation render from `candidate.gltf` (judge-side flip of `pipeline/render_gltf_png.py` projection, saved outside repo) because the default isometric hides the principal facade.

## Evidence basis

NPS Text and Photos PDFs are both 1,965-byte placeholder PNGs, not digitized, and README records no state nomination PDF found. Judged against substitute Historic Hawaii summary + SAH Archipedia + street photo as recorded (2-storey clapboard Andrade Building 1924, cavetto cornice, corrugated awning, 6 paired upstairs windows, storefronts, shingle east gable, pale-green). Weakest evidence base of the tranche.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / colour | 2.5 |
| Footprint fit | 3.0 |
| **Mean** | **2.90** |

Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Verdict: HELD

Below pass bar — ships with honest quality per SKILL.md, fix round required addressing largest discrepancy, then independent re-judge.

## Largest discrepancy

Identity/footprint reassignment is plausible but unproven and the model overfills it: queue-top 8aa31886 was rejected for 57fac888 on abutment/photo reasoning, yet modelled main block (22.65x13.4 m) + rear appendage sums to ~373 m2 vs 334.4 m2 footprint; meanwhile the name-board parapet is blank, paired windows merge into bowties, and pale-green walls render beige — so neither identity nor facade is yet convincing.

## Footprint / identity

Reassigned footprint, anchor unverified, rectangle overfill ~373 vs 334.4 m2; rear appendage height/plan estimated. Abutment to Ikeuchi Hilo wall supports identity but is not parcel proof. Footprint fit at bar minimum only.

## Regression + detail pass

Window regularity: FAIL as rendered — paired windows merge/bowtie, storefronts are dark fragments under sawtooth awning; rear invented bays are regular in code but unevidenced. Silhouette: long 2-storey block + parapet + awning is right in outline; gable roof is oversized/shallow and dominates rear view. Over-complication: 12 upstairs + 5 storefront + 10 rear + 3 east openings and 18 brackets, much unevidenced — cut to evidenced front, simplify rear.

## Specific fix instructions (next round)

1. Coordinator/sculptor to confirm index GERS change 8aa31886 -> 57fac888 with parcel/address evidence before shipping as Andrade Building; record why 8aa31886 (1.4 m from parcel point) is secondary, and that Ohia Lanai/other buildings are unmodelled.
2. Shrink/reshaping main+appendage rectangles to the actual 334.4 m2 footprint outline (notch included) instead of overfilling by ~12%.
3. Front elevation legibility: six paired upstairs windows as 12 regular rectangles with pair spacing, storefronts/entries clear of a continuous (non-sawtooth) corrugated awning, cavetto cornice brackets at parapet, and a distinct name-board zone (lettering itself may stay unmodelled if flagged).
4. Fix palette so clapboard reads pale-green and shingle east gable differs from wall/roof; currently beige walls + sage roof.
5. East/rear fenestration is invented regular bays (3 east, 5+5 rear) with no photo evidence — reduce to evidenced openings or label estimated in README; verify gable ridge direction/shingle gable end against street photo.

## Re-Judge (stage-5 candidate, 2026-12-30)

Independent re-judge (did not sculpt or fix this model). NPS Text/Photos
in `.cache-nrhp-match/nps-hi/` re-checked: both 1,965-byte placeholder
PNGs, not digitized, and no state nomination in cache — weakest evidence
base of the tranche; judged against the substitute Historic Hawaii /
SAH Archipedia / street-photo evidence recorded in README. Viewed
`render.png` plus opposite-elevation render from `candidate.gltf`
(hash-identical to `rounds/stage-5.gltf`), and compared with stage-3
opposite render for regression.

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / colour | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.30** |

Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

### Verdict: HELD

Regression vs stage-3: no regression; real improvements — six paired
upstairs windows now read as 12 brown rectangles with pair spacing,
storefronts sit clear of one continuous corrugated awning, pale-green
clapboard renders (stage-3 beige), cavetto brackets and a name-board
zone are present, rear/east fenestration is sparse, and the plan refit
(~333 m2 vs 332.9 m2 footprint, notch respected) removes the earlier
overfill concern. Footprint score rises on plan fit but is capped by
identity (below).

Largest remaining discrepancy: identity is still unproven — the
8aa31886 -> 57fac888 reassignment rests on abutment/photo reasoning with
no parcel/address confirmation in cache, so this may yet be the wrong
building; Ohia Lanai/other property buildings remain unmodelled. As
rendered, the oversized grey gable roof dominates and swallows the
parapet/name-board (lettering unmodelled), so the cavetto-cornice
false-front character that defines the Andrade Building in the street
photo does not read from the front; the shingle east gable is a plain
brown triangle. Next fix: coordinator confirmation of the GERS
reassignment, then lower/set back the gable behind a distinct parapet
with a legible name-board zone.
