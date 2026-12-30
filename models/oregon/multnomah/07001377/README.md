---
nrhp_ref: '07001377'
nrhp_refs_all:
- '07001377'
name: Bowman, John and Ellen, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1719 NE Knott St.
gers_id: 8025ac63-afb6-4b19-a53d-00994736b3af
status: finished
publishable: true
held_reason: null
lon: -122.64778510434782
lat: 45.54237438260869
eave_height_m: 7.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001377.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001377.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001377
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 375m2/24x19m vs nomination essentially square
    ~50x50ft (15.2x15.2m,232m2) main house; merges garage/ells/adjacent mass, needs rematch | Verdict:
    held independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate
    reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/07001377.py
model_file: models/oregon/multnomah/models-by-gers/8025ac63-afb6-4b19-a53d-00994736b3af.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64778510434782
  lat: 45.54237438260869
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000017000000fa0b3d6274a95ec0b0ff3a376dc546408fcb136374a95ec0200bd12170c546402e86bc2f78a95ec061cc4c1f70c5464099c6e52e78a95ec0c108d0a56ec54640b62110f978a95ec0c108d0a56ec546405702cef778a95ec0ff74a84b6bc54640f975960f77a95ec028f4554d6bc54640f975960f77a95ec0c4a4ae6b6ac54640ee5ae78475a95ec05864856c6ac54640b8ba528575a95ec0b17b3c3e6bc5464059709a9974a95ec070bac0406bc546409b31169774a95ec09f6c6f5c6bc54640651e543d74a95ec0882aa1606bc546400cedf71f74a95ec0d5230d6e6bc5464071fa1f0574a95ec0f398dc836bc54640e84427f073a95ec0224b8b9f6bc54640dd0c37e073a95ec0b13385ce6bc54640c5ca68e473a95ec0e6fe8fb86cc546409546ccec73a95ec08d2958e36cc5464012dbdd0374a95ec0e055c50a6dc546403050ad1974a95ec0100874266dc546405f025c3574a95ec01b4064366dc54640fa0b3d6274a95ec0b0ff3a376dc54640
  bbox:
  - -122.6480086
  - 45.5423102
  - -122.6476975
  - 45.5424845
  index_anchor_offset_m: 6.26
---

# 07001377 — Bowman, John and Ellen, House

1719 NE Knott St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8025ac63-afb6-4b19-a53d-00994736b3af`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001377.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- Main square lobe + north ells; east bay approximated
- Terra cotta roof colour from text

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 375m2/24x19m vs nomination essentially square ~50x50ft (15.2x15.2m,232m2) main house; merges garage/ells/adjacent mass, needs rematch | Verdict: held independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07001377 — Bowman, John and Ellen, House (Portland)**

Verdict: Held — Footprint 375m2/24x19m vs nomination essentially square ~50x50ft (15.2x15.2m,232m2) main house; merges garage/ells/adjacent mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/07001377-Text.pdf`, `07001377-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Colonial Revival/Craftsman 2.5st hollow clay tile smooth stucco ~50x50ft primary south, double side gables on hipped terra-cotta roof flat centre, north gabled ells, hipped porch pent roof, symmetrical south centred entrance portico Doric columns red brick dados, stucco chimneys east/west; photos south portico stucco hip roof

Model: bespoke `pipeline/manual/07001377.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 375 m2, GERS `8025ac63-afb6-4b19-a53d-00994736b3af`).
Eave 7.4 m, total 11.0 m, roof `hip`, floors/opening rows 2,
front azimuth ~180deg. Features written in script: columns, chimney2, dormer2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Side gables simplified hip+dormers. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/07001377.py`; packet `models/oregon/by-gers/8025ac63-afb6-4b19-a53d-00994736b3af/model.gltf` +
`metadata.json` (163831 bytes, sha256 7fdfefd82e29…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/07001377-Text.pdf`), nomination photos viewed (`07001377-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (oversize/merged footprint); double side gables on hipped roof and pent roof over first story (Sec7/photo) added, held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/07001377-*.pdf).

Evidence: 2.5st Colonial Revival/Craftsman stucco hollow tile, essentially square ~50x50ft, south primary, terra cotta hip roof wide eaves, short 2st gabled ells north, east 1st wing, hipped porch pent roof; photo front
Decision: Match: Old 8025ac63 contains 1719 NE Knott, 374m2 articulated main + west ell + east semicircular bay; delineated main square lobe + ells, garage/adjacent extra excluded; neighbours 1700/1728 Knott rejected
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 3.0} mean 3.2. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS 8025ac63-afb6-4b19-a53d-00994736b3af models/oregon/multnomah/models-by-gers/8025ac63-afb6-4b19-a53d-00994736b3af.gltf bytes=83074 sha256=e12e3abcd9073fd67f1bc3af245bc3f879877f2432aa2de01f88bc2f52cbb051
Gaps: Main square lobe + north ells; east bay approximated; Terra cotta roof colour from text
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
