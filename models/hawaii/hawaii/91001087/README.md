---
nrhp_ref: '91001087'
name: S. Hata Building
state: hawaii
county: Hawaii
city: Hilo
address: 318 Kamehameha Ave.
gers_id: ebc9ae50-e424-4572-ae0b-959a71d7b9f3
status: finished
held_reason: null
lon: -155.0852769
lat: 19.72374305
eave_height_m: 8.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001087
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 9e281fb2-3f73-4f80-92dd-f4452e5ef1b5
  judge_agent: aa78388c-b528-442d-ab2e-ed74fe41e4d8
  fix_agent: 38ec9760-bff8-4020-ac6a-5475bba45c3c
  rejudge_agent: f6e98b4e-6892-47ac-bc27-a1009baccc75
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.0852769
  lat: 19.72374305
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000032207bbdbb6263c06aa6d65647b93340736b2d27bc6263c0ad11667f45b933403942ab38ba6263c01997056e38b93340c07f4e9cb76263c07dd580f744b93340339c7cc4b96263c018891a9650b933401b29006bba6263c01434773e4db9334094675e0ebb6263c04520a8644ab9334032207bbdbb6263c06aa6d65647b93340
  bbox:
  - -155.0854679
  - 19.7235173
  - -155.0849134
  - 19.7238859
publishable: true
---

# 91001087 - S. Hata Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

S. Hata Building (91001087), 318 Kamehameha Ave, Hilo. Evidence: two-story reinforced-concrete
109x60 ft main block (1912), five bays, fourteen round-arched second-floor windows (3+8+3),
pilasters, plate-glass storefronts, metal awning on wrought-iron brackets, frieze/parapet with
pediment-shaped end bays; connected rear two-story wood building facing Punahoa St (1919, 14 lower
bays, 13 upper double-hung, drop siding, corrugated shed awning, bracketed cornice hiding shed roof);
two-story wood residential block above the roofed link. Photos: front from Kamehameha (1981) and
rear from Punahoa (1991) viewed. OSM-named footprint is the merged 3-building complex (1184 m2,
3 floors); main arched facade on SE long edge, rear wood facade on NW segmented edge.
Local frame u NE along facades, v NW. Anchor = footprint ring vertex-mean. No args.

## Match decision / identity caveats

merged 3-building complex; main facade 39.5 m in footprint vs 109 ft (33.2 m) text; rear wood + residential modelled, identity high (OSM name + complex form + both photos). Overture footprint version 1 (hawaii-versions.json).

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai features.
3. Materials/refinement: trim bands, awning/canopy/columns/steps, palette.

## Palette / heights

Eave 8.2 m, total 11.2 m. Main parapet 8.2 m, residential block above link to 11.2 m; two-story concrete + rear wood.

## Gaps

See identity caveats above; undocumented rear/side fenestration is regular
inference, labelled as such for the judge. Photos digitized and viewed
for all five tranche-F buildings (see sculpt.py docstring).

## Stage 5 fix round (judge HELD, mean 3.40; re-judge pending)

Addressed judge's largest discrepancy first: main prism now capped over its
whole plan incl. slanted NE end (prism cap, concrete-grey roof material,
behind parapet) instead of the short dark slab. End parapets are true
shallow triangular pediments; inscribed discs added between the fourteen
arches (frieze lettering/1912 date still omitted, optional at this scale).
Rear wood block and residential block now in a warm wood accent tone vs the
concrete front (their windows in trim for contrast); rear lower floor raised
to the documented fourteen narrower bays. Awnings are single continuous shed
planes (brackets kept), removing segmented strips. Quality verdict unchanged
pending re-judge.

## Judge reviews

# Judge review — 91001087 S. Hata Building

Independent judge (did not sculpt). Evidence re-read: nomination Section 7
(cached Text PDF) and Photos PDF (digitized, not text-only: 1981
Kamehameha Ave front, 1991 Punahoa St rear), `render.png`, plus
4-azimuth views re-rendered from `candidate.gltf` (front and rear
elevations both covered by photos), `sculpt.py`/`README.md` identity
and footprint caveats. Note: the PNG renderer ignores the wall
base-color texture, so wall color was judged from the sculpt palette
plus roof/trim/accent materials in the glTF.

## Scores (0–5, pass = mean ≥ 3.5, none < 3, footprint ≥ 3)

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 4.0 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.40** |

**Verdict: HELD** (mean below 3.5).

## What matches

- Front: fourteen round-arched second-floor windows in the documented
  3+8+3 grouping, five bays demarcated by pilasters, plate-glass
  storefronts with inset doors, metal awning between floors, frieze
  band and raised end-bay parapets — recognizably the 1981 photo.
- Rear: two-story wood block with 13 upper double-hung windows,
  corrugated shed awning, bracketed cornice band, and the residential
  block rising above the link, as in the 1991 Punahoa photo.
- Two-story heights and main-block depth (~18.5 m vs 60 ft text) are
  plausible; identity is high (OSM-named merged complex, both photos).

## Largest discrepancy

Roof closure of the main concrete block: the flat roof slab
(`box(-9.0, 23.0, …)`) stops ~7 m short of the NE end of the prism
(front runs to u=30.3), leaving the NE portion of the main block
open-topped / uncapped in azimuth views, and the slab reads as a
single dark plane rather than a concrete roof behind a parapet. The
pediment-shaped end parapets are stepped boxes, not pediments, and
sit below the slab line at the ends.

## Regression / detail pass

- Window regularity: front arched windows are regular and correctly
  grouped; rear upper windows have the documented near-random rhythm
  without becoming irregular shapes. No over-complication there.
- Silhouette details vs text/photos: missing drip-stone relief and
  inscribed discs between arches, missing "S. Hata Building" frieze
  lettering and 1912 date (acceptable at this scale, but the discs are
  a named feature), awning brackets present but awning is visibly
  segmented into overlapping shed strips — a complexity artifact, not
  evidence. Rear lower floor has 10 modelled bays vs fourteen
  documented irregular bays.
- Materials: rear wood block uses the same wall material as the
  concrete front, so the concrete/wood distinction in the photos is
  lost; roof slab is dark grey vs concrete roof in the text.

## Footprint / identity caveats (from README, confirmed)

Merged 3-building complex footprint; modelled main facade 39.5 m vs
109 ft (33.2 m) in the text (+19%), and the two prisms plus
residential block approximate, rather than trace, the merged polygon.
Anchor unverified. Footprint fit 3.0 reflects identity confidence
offset by the stretched facade and approximate prism union.

## Specific fix instructions (next round)

1. Cap the whole main prism: extend/replace the roof slab to cover
   u=-9.2…30.3 following the slanted NE edge (prism cap or clipped
   slab), in a concrete-grey roof material, set behind the parapet.
2. Make the end parapets true shallow pediments (triangular prism)
   spanning the end bays, and add the inscribed discs between arches
   as small `disc` reliefs; lettering/date optional.
3. Give the rear wood block and residential block a distinct wood
   wall tone vs the concrete front; increase rear lower bays toward
   fourteen narrower door/glass bays.
4. Replace the segmented awning strips with one continuous shed plane
   (keep brackets) to remove the striped over-complication.

## Re-Judge (independent, stage-5 fix; did not sculpt or fix)

Evidence re-read: Section 7 (digitized Text PDF, not not-digitized) and
Photos PDF (1981 Kamehameha front, 1991 Punahoa rear); `render.png`,
4-azimuth re-renders of `candidate.gltf` (= stage-5, hash-verified) and
of `rounds/stage-3.gltf` for regression. Wall color judged from palette
(renderer ignores wall texture): concrete 0.82/0.78/0.70, roof concrete
grey 0.60/0.59/0.56, rear/residential accent 0.34/0.25/0.17.

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 4.0 |
| Features | 4.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.50** |

**Verdict: PASS** (mean = 3.5, none < 3, footprint = 3).

Fixes verified: main prism now capped over its whole plan incl. slanted
NE end in concrete grey behind the parapet (stage-3 open NE top gone);
end parapets are true shallow triangular pediments; inscribed discs
present between the fourteen arches (3+8+3 grouping kept); rear lower
floor now fourteen bays under 13 upper double-hung; awnings are single
continuous shed planes, segmented-strip artifact removed. No regression
vs stage-3: window regularity/bay rhythm preserved, no new
over-complication.

Largest remaining discrepancy: the rear wood block and residential
block are now a dark warm brown, but the 1991 Punahoa photo shows pale
painted drop siding and a pale, flat-roofed residential block — the
model's dark accent + hip roof over the link misstates that elevation's
tone and silhouette (concrete/wood distinction gained, correct wood
tone lost). Secondary: facade still ~19% stretched vs 109 ft text
(merged-complex footprint), frieze lettering/1912 date/drip-stone relief
still absent, side walls near-blank inference. Next fix if iterated:
pale wood tone for rear/residential, flatten residential roof.
