---
nrhp_ref: '69000192'
name: Governor's Mansion
state: wyoming
county: Laramie
city: Cheyenne
address: 300 E. 21st St.
gers_id: 1c375e43-a273-427d-b359-c0b3308493ae
status: finished
held_reason: null
footprint_problem: wrong-building
footprint_evidence: REJECTED supplied top candidate 7cb7541d-e7ac-44ad-b20f-55ee832eab7f
  (13.2 m from NRHP point, 410.9 m2, unnamed) as a different building; nomination/NRIS
  point 41.13694,-104.81472 is ~200 m south of the 300 E. 21st St. site; reassigned
  to named candidate 1c375e43-a273-427d-b359-c0b3308493ae v2 'Historic Governor's
  Mansion' (OpenStreetMap+Microsoft ML Buildings, 441.2 m2, height 6.48 m rejected
  as ML underestimate for three floors, name-sim 0.80, 197.8 m from the erroneous
  NRHP point), 17.1x25.5 m rectangle matching the photo plan (short portico front,
  long side)
lon: -104.8147558
lat: 41.1388034
eave_height_m: 10.8
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/69000192.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/69000192.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/69000192
sculpt: sculpt.py
anchor:
  lon: -104.8147558
  lat: 41.1388034
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000005000000a1f5f06522345ac06dbb1aeac191444011ed197824345ac0990d32c9c8914440d4241d8a27345ac0fa916cbfc69144406a32e36d25345ac0d94933ccbf914440a1f5f06522345ac06dbb1aeac1914440
  bbox:
  - -104.8149133
  - 41.1386657
  - -104.8145995
  - 41.13894
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 69000192 - Governor's Mansion

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first to the shared Wyoming NPS cache 2026-12-31 (sequential, paced; no 429); Section 7 read, the single exterior photo viewed (corner view: long side facade + columned portico front). 1904 red-brick Georgian Colonial mansion, three floors (five bedrooms second, three third, servant's apartment in basement); full-height portico with four Corinthian columns, pediment with oculus, balcony between the columns, dentilled cornice, corner quoins, hipped roof, tall sash windows, chimneys. Documented changes are interior (1937 remodel, 1955-58 heating/carpet/sun deck) and are not modelled; the sun deck's location is not documented exteriorly in the photo and is omitted.

## Match decision / footprintProblem evidence

See front matter. The named footprint's rectangle is the mansion at its documented address; the supplied nearest footprint sits at the erroneous nomination coordinates two blocks south. footprintProblem: `wrong-building` (single value; refers to the supplied match -- the reassigned footprint itself fits the photo plan). Anchor is the reassigned footprint's ring vertex-mean, unverified.

## Stages

1 Massing: three-storey block (17.0 m front x 21.8 m deep) inset in the 17.1x25.5 m outline with the portico projecting to the outline's front edge, hipped roof, four portico columns with capitals/bases, entablature and pediment, chimneys. 2 Openings/features: central arched entry, balcony + door above, flanking front sash windows on three floors, regular side-facade sash rhythm, rear service entry/windows (undocumented elevation, inferred rhythm), pediment oculus, portico steps. 3 Materials: red brick texture carries the colour, stone watertable/sill bands, dentilled cornice brackets, alternating corner quoins, frieze panel. Render (SE, portico front, matching the nomination photo's corner view) viewed: portico, pediment, quoins and three-storey brick massing read against the photo.

## Palette / heights

Red brick walls (brick texture), grey-brown hipped roof, pale stone trim/columns, dark sash. Heights estimated from the photo and three documented floors: eave 10.8 m, hip top 14.2 m; Overture ML height 6.48 m rejected.

## Gaps / unmodelled complex members

Single-building listing. Rear elevation undocumented (inferred regular rhythm, labelled); 1958 sun deck omitted (location undocumented); column capitals abstracted. No Mapillary needed; NPS photo + text sufficient for the front/side, rear is the known gap.

## Judge reviews

# Judge review — 69000192 Governor's Mansion

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against nomination Section 7 and the exterior photo in
the shared Wyoming NPS cache (cache only; no new NPS fetch, no Overpass).

- Identity: 300 E. 21st St., Cheyenne, Laramie County, Wyoming.
  Reassigned GERS `1c375e43-a273-427d-b359-c0b3308493ae` v2, named
  'Historic Governor's Mansion' in `sculpt.py` FOOTPRINTS and README.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/69000192.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/69000192.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/69000192
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `40f04deb9c697db4098fc27bbd9e97ae5bbfd972f5457ac1f390d436bb09999f`).
- footprintProblem: `wrong-building` — this refers to the supplied match,
  correctly rejected: the unnamed footprint ~13 m from the NRHP point sits
  ~200 m south of the documented 300 E. 21st St. site (NRHP point error).
  Reassigned identity is verified independently of the model component by
  convergence of the footprint's exact name, the documented address, and
  the 17.1×25.5 m rectangle matching the photo plan (short portico front,
  long side). Anchor remains the reassigned ring vertex-mean, unverified,
  and must stay flagged as such.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.6** |

Verdict: **PASS** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
This is not a pass on the component alone: the reassigned identity was
checked against name/address/plan above. Ship-everything applies regardless.

## Reasoning

Three-storey red-brick Georgian Colonial block, hipped roof, full-height
four-column portico with pediment and oculus, balcony between the columns,
corner quoins, dentilled cornice, tall sash rhythm and chimneys all read
against the corner-view photo and Section 7 (1904; bedrooms on floors 2–3).
Bay regularity is preserved; no complexity added without evidence.

**Largest discrepancy:** the render is near-frontal, so the long side
facade that dominates the nomination photo is barely judged from the
render; in what is visible the string courses are heavier and more regular
than in the photo, the balcony reads as a thin slab, and the brick is a
flat dark red with little of the photo's lighter trim contrast. Rear
elevation and the 1958 sun deck remain undocumented/omitted (labelled).

**Stage-5 fixes (optional, not blocking):** re-render from the photo's
corner viewpoint and check side-facade bay count/heights against it;
soften string courses; give the balcony a real balustrade; lighten brick /
raise trim contrast; keep the unverified-anchor flag until the reassigned
footprint is confirmed in the index.
