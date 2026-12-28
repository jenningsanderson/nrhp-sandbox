> Historical match-rate snapshot (2026-12-14, pre-threshold-reduction). Current model status: county `index.yaml` files; Montana 741 publishable, Oregon 1,145.

# NRHP ↔ Overture/OSM matching — Oregon and Montana test cases

Question: which Overture buildings, specifically those whose sources include
OpenStreetMap, correspond to National Register of Historic Places records?

Test cases: **Oregon** and **Montana**, run 2026-12-13 against Overture
release **2026-11-18.0** and the NPS NRHP GIS point/polygon layers.

## Headline result

| State | Listed building records | Matched to an Overture footprint | Matched footprint is OSM-sourced | Provisional matches |
|---|---:|---:|---:|---:|
| Oregon | 1,659 | **1,426 (86.0%)** | **1,340** | 243 |
| Montana | 894 | **650 (72.7%)** | **532** | 153 |

Including structures (bridges, dams, lookouts, etc.), which often have no
building footprint at all:

| State | Building + structure records | Matched | OSM-sourced matched | Unmatched |
|---|---:|---:|---:|---:|
| Oregon | 1,753 | 1,454 (82.9%) | 1,366 | 299 |
| Montana | 963 | 659 (68.4%) | 540 | 304 |

Structure match rates are low by design: Oregon 28/94 (29.8%), Montana 9/69
(13.0%). Most structures are not buildings and should get their own object
classes later, not forced footprint matches.

Districts are not individually matched. Oregon has 171 district records and
Montana 238; they are memberships containing contributing buildings, which is
the second phase after individually listed buildings. Oregon also has 7
Removed records, excluded from matching. Sites and objects are counted in the
output files but not footprint-matched.

## What “OSM-sourced” means

A matched Overture building is counted OSM-sourced when its Overture
`sources` array includes `OpenStreetMap`. Source combinations among matched
building+structure records:

- Oregon: OpenStreetMap only 432; Microsoft ML Buildings + OpenStreetMap 608;
  OpenStreetMap + USGS Lidar 325; Microsoft ML Buildings only 68; Esri
  combinations 21.
- Montana: OpenStreetMap only 151; Microsoft ML Buildings + OpenStreetMap 371;
  OpenStreetMap + USGS Lidar 18; Microsoft ML Buildings only 115; Esri +
  Microsoft 4.

So most matches are OSM-sourced, but conflation matters: in Montana especially,
the footprint often exists because Microsoft ML Buildings found it and OSM
contributed identity/attributes, or vice versa. The match CSV/JSON preserves
the full source list and OSM record IDs where present.

## Method

Pipeline: `pipeline/match_nrhp_states.py oregon montana`

1. Fetch all NPS NRHP point and polygon records for the state; deduplicate by
   NRHP reference number, preferring polygon geometry while retaining the
   point.
2. For Listed building/structure records, range-read only Overture
   GeoParquet row groups overlapping ~300 m buffers around NRHP records:
   buildings, addresses, and places. Oregon transferred about 742 MB across
   themes; Montana about 336 MB. Extracted candidate pools: Oregon 160,150
   buildings (141,635 OSM-sourced), Montana 67,769 buildings (48,308
   OSM-sourced).
3. Score candidate footprints within 180 m of the NRHP point (plus polygon
   and exact-address candidates) on:
   - NRHP point inside footprint;
   - NRHP point distance to footprint;
   - NRHP polygon overlap;
   - exact normalized address point inside/on/near footprint, constrained to
     within 2 km of the NRHP point so identical street addresses in other
     towns cannot match;
   - building/place name similarity.
4. Match threshold score 34. Confidence: high ≥80, medium ≥50, low <50.
   Provisional when runner-up margin ≤2, confidence is low, or the NRHP point
   is >50 m away despite exact-address agreement.

Outputs:

- `public/data/nrhp-match/oregon-matches.csv` / `.json`
- `public/data/nrhp-match/montana-matches.csv` / `.json`

Each row records NRHP ref/name/type/address/city, match status, Overture
building ID/name, score, runner-up score, confidence, provisional flag and
reasons, distances, name similarity, evidence strings, sources, OSM record
IDs, area, height, subtype/class, and representative lon/lat.

## Audit notes and known defects

- **Near misses dominate the unmatched queue.** 193 of 299 Oregon unmatched
  and 174 of 304 Montana unmatched records have a best candidate scoring
  ≥25, usually an NRHP point 3–17 m from a footprint with no address/name
  confirmation. These are probably mostly real buildings whose NRHP point is
  offset or whose address is descriptive (“Neill and Park Aves.”). They need
  a review tier, not a lower silent threshold. Example: Algeria Shrine Temple
  in Helena scores 29.0 at 17.0 m because the Overture/place name is Helena
  Civic Center and the NRHP address has no house number.
- **Duplicate building assignments exist:** 16 extra assignments in Oregon,
  9 in Montana, where two NRHP records match the same Overture footprint.
  Some are legitimate (complexes, boundary increases, paired listings); some
  will be join errors. They are visible in the output by repeated
  `buildingId`.
- **Provisional is not a failure label.** 252 Oregon and 157 Montana matches
  are provisional, mostly low-confidence proximity matches. They should be
  modeled only with the provisional label visible, per `AGENTS.md`.
- **Non-OSM matches are real matches.** 88 Oregon and 119 Montana matched
  footprints have no OSM source, mostly Microsoft ML Buildings. For the
  national map they still count as footprint matches; for OSM improvement
  they are a mapping queue: add/verify the building in OSM.
- **Unmatched does not mean demolished.** NPS `IS_EXTANT` is mostly
  “Unknown” in these extracts. Unmatched can mean missing footprint, offset
  NRHP point, descriptive address, rural/farmstead complex, structure without
  a building footprint, or actual loss. Do not infer extancy from this join.

## National implication

Oregon’s 86.0% building match rate versus Montana’s 72.7% is the useful
signal: matchability tracks OSM/address completeness, not NRHP quality.
Applied naively to ~69k individually listed building-category properties
nationally, expect roughly **50k–60k footprint matches**, with the remainder
split between near-miss review, non-OSM footprint matches, and genuinely
missing/offset records. That extrapolation is a planning estimate, not a
measurement; denser eastern states and district-heavy states will differ.

Next steps, in order:

1. Review tier for near-miss unmatched records (score 25–33) with map
   inspection and curated overrides.
2. Duplicate-assignment audit.
3. District contributing-building inventories for Oregon/Montana districts.
4. Only then scale the same pipeline nationally, state by state, with
   per-state match reports like this one.

## NRHP database, footprints, IDs, and OSM precedent

The NRHP database is not one table. The working pieces are: NRIS (National
Register Information System) structured records; NPGallery nomination/photo
assets; National Archives holdings for older records; and NPS GIS point and
polygon layers derived from NRIS coordinates and later mapping.

Footprints: the GIS schema has a "Footprint polygon" boundary type, but in
the Oregon/Montana extracts no record used it. Oregon buildings: 1,624
arbitrary point, 32 circumscribed polygon, 7 center point. Montana buildings:
832 arbitrary point, 56 circumscribed polygon, 6 center point. Circumscribed
polygons are bounding/perimeter polygons derived from nomination UTM
coordinates, not surveyed building footprints. Treat NRHP geometry as a
locator with provenance (`BND_TYPE`, map method, source), not as footprint
truth.

IDs: the public stable identifier is the NRHP reference number / NRIS ID
(`NRIS_Refnum`), usually 8 digits, newer records 9 digits beginning `1000`.
The first two digits usually reflect the year the number was assigned, close
to but not always the certification/listing year. Request-type prefixes
(SG, BC, AD, MPS, etc.) appear in some NRIS documents but are not part of the
public reference number. GIS also carries internal GUIDs (cultural resource
GUID, location GUID, NARA catalog ID); use the reference number as the join
key and preserve GUIDs only as provenance.

OSM precedent: yes. `ref:nrhp=*` is documented and in use, with
`heritage=2` and `heritage:operator=nrhp`; useful companions include
`nrhp:inscription_date=*`, `nrhp:criteria=*`, `heritage:website=*`, and
`wikidata=*`. Taginfo counts found in search results were roughly 15.8k
objects, far below the ~69k individually listed buildings, so most matched
buildings probably lack the tag. Bulk-adding IDs is an OSM import/editing
question: only high-confidence, reviewed matches should be proposed, with
community discussion for any automated edit.
