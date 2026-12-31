---
nrhp_ref: '96001632'
name: Elks Lodge No. 1353
state: wyoming
county: Natrona
city: Casper
address: 108 East Seventh Street
gers_id: 509a6195-ddf6-4700-8f49-9ada3c6306af
status: finished
footprint_problem: none
lon: -106.3247656
lat: 42.8438039
eave_height_m: 9.4
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001632.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001632.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001632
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
  lon: -106.3247656
  lat: 42.8438039
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000060329fbdc4945ac069006f81046c4540733cb02dcd945ac069006f81046c4540733cb02dcd945ac054bcdb06ff6b454060329fbdc4945ac054bcdb06ff6b454060329fbdc4945ac069006f81046c4540
  bbox:
  - -106.3250231
  - 42.8437203
  - -106.3245081
  - 42.8438875
publishable: true
held_reason: null
---

# 96001632 - Elks Lodge No. 1353

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW view (south front + west side), matching nomination corner photos) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched sequentially (paced) to shared Wyoming NPS cache 2026-12-30; Section 7 continuation read, exterior photos viewed. 1922 Second Renaissance Revival two-story lodge, rectangular 138x57 ft, brown face brick (Flemish bond) + cream terra cotta on south/west, plain red brick east/north, flat tar-and-gravel roof, concrete foundation. South: central terra-cotta round-arched portal with fanlight and BPOE 1353 legend, balcony/balustrade on brackets above, later metal canopy to curb, regularly spaced rectangular first-story windows over decorative water table, terra-cotta belt course, eight round-arched second-story bays with recessed urn panels below and medallions above, bracketed projecting cornice. West similar/narrower (4 arched upper, centre glass-brick window, vertical BPOE sign). East/north plain: sparse/bricked openings, NE service door, north basement addition, fire escape, chimney, NE elevator penthouse. Photos viewed: SW/SE corners, west side, entrance, north side (1996).

## Match decision / footprintProblem evidence

Top candidate accepted: Overture-named "Elks Lodge No. 1353", point-in-footprint, 42.2x18.5 m vs documented 138x57 ft (42.1x17.4 m), long south facade on E. 7th / short west side on S. Center as described. footprintProblem: none (single value). Anchor unverified.

## Stages

1 Massing: footprint prism, flat roof, projecting cornice mass, elevator penthouse, chimney, north basement addition. 2 Openings: south portal + 8 rectangular/arched bays, west arched/glass-brick, east sparse/bricked + service door, north finished bay/arches/fire-escape exit+stair. 3 Materials: water table, belt course, cornice cap+brackets, urn panels, medallions, balcony+balustrade, entrance canopy, vertical sign, legend panel. Render viewed against nomination photos: massing, bay rhythm and signature features read correctly at stage 3.

## Palette / heights

Brown face brick, cream terra-cotta trim, dark sash/sign, grey flat roof. Heights photo-estimated: cornice 9.4 m, cap 10.3 m.

## Gaps / unmodelled complex members

Floral terra-cotta moulding, urn relief, egg-and-dart and sign lettering not modelled (panels unlettered); fire escape is a stair approximation; bricked east/north arches omitted rather than infilled. No Mapillary needed.

## Judge reviews

# Judge review — 96001632 Elks Lodge No. 1353 (Natrona County, WY)

Independent judge (did not sculpt), 2026-12-30, stage 3. Evidence: README
Section 7 summary + nomination photo list (SW/SE corners, west, entrance,
north, 1996), `render.png` (SW view), `sculpt.py` palette/geometry.
Cream wall wash in render is a render artifact; glTF wall factor
[0.30,0.19,0.15] brown brick scored as such.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
candidate.gltf == rounds/stage-3.gltf verified (sha256 53e59ff0…, cmp identical).

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.70** |

Verdict: **PASS** (mean 3.70 >= 3.5, no category < 3, footprint 4.0 >= 3).

Identity: confirmed — Overture-named "Elks Lodge No. 1353", point-in-footprint,
42.2x18.5 m vs documented 138x57 ft (42.1x17.4 m), south front on E. 7th,
west side on S. Center as described. Anchor unverified only.
footprintProblem: `none` (single value).

## Largest discrepancy

The central terra-cotta round-arched portal — the facade's signature — is
hidden under the oversized pale entrance canopy slab, and the balcony/
balustrade above reads as a thin shelf; urn panels/medallions are faint
trim rectangles/discs with no relief, and east/north plain red brick is not
differentiated from the brown face brick (single wall material).

## Regression / detail check

Stage 1->2->3: massing (flat roof, cornice mass, NE penthouse, chimney,
north addition) retained; stage 2 adds regular 8-bay arched south rhythm +
4 west arches; stage 3 adds water table, belt course, cornice cap/brackets,
balcony, canopy, vertical sign. No regression or over-complication;
regular arched/rectangular windows stay regular. Canopy bounds extend
~5.2 m south (to curb, as documented) but visually dominate the portal.

## Specific fixes (optional polish; not required for pass)

1. Shrink/thin canopy, darken to metal, reveal arched portal + fanlight.
2. Differentiate east/north plain red brick from south/west brown face brick.
3. Deepen balcony balustrade/brackets; add relief contrast to urn panels.
