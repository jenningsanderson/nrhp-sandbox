---
nrhp_ref: '86003175'
nrhp_refs_all:
- '86003175'
name: Benson Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 309 S.W. Broadway
gers_id: 6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02
status: finished
publishable: true
held_reason: null
lon: -122.6787851625
lat: 45.521743975
eave_height_m: 38.0
total_height_m: 47.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003175
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: assumptive-delineated-lobe
  provisional: true
  footprint_mismatch: merged-oversize-delineated-lobe
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent
    critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/86003175.py
model_file: models/oregon/multnomah/models-by-gers/6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6787851625
  lat: 45.521743975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000008000000138255f572ab5ec044b2367cc1c246404a76114b6fab5ec0b06e6182bfc246402f2af3a06aab5ec01e77007ad0c246401a62067470ab5ec0ac25789ed3c2464025dc758071ab5ec084ccdfcecfc24640135443d172ab5ec086b07504cbc2464035ae241e75ab5ec03d1dd9a6c2c24640138255f572ab5ec044b2367cc1c24640
  bbox:
  - -122.6790233
  - 45.5214694
  - -122.6783831
  - 45.5220831
  index_anchor_offset_m: 7.32
---

# 86003175 — Benson Hotel

309 S.W. Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003175.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

merged-oversize-delineated-lobe

## Gaps

- 1913 north 100x100ft half only; 1959 southern addition in same polygon not modelled
- V light court simplified, mansard dormers simplified

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held independentReviewNote: same-agent critical judge render1-3 (depth 2/2, cannot spawn separate reviewer); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86003175 — Benson Hotel (Portland)**

Verdict: Held for rematch
Held reason: Footprint 1834m2 includes 1959 southern addition on 100x200ft parcel; 1913 nominated block is 100x100ft V-plan, merged mass needs split/rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 12st French Renaissance Benson Hotel 1913, red brick/off-white terra cotta, elaborate copper/green-tile mansard, V-plan light court, Broadway entrance; historic rendering east/north

Model: bespoke `pipeline/manual/86003175.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 1834 m2, GERS `6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02`).
Eave 38.0 m, total 47.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
mansard hip and terra-cotta bands strengthened; merged-addition held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/86003175.py`; packet `models/oregon/by-gers/6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02/model.gltf` +
`metadata.json` (1399185 bytes, sha256 4109c601bac0…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/86003175-Text.pdf`), nomination photos viewed (`86003175-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; 50m floating awning removed, entry arch reduced, terra-cotta capital/base bands added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint 1834m2 includes 1959 southern addition on 100x200ft parcel; 1913 nominated block is 100x100ft V-plan, merged mass needs split/rematch

### Multnomah held rematch 2026-12-28 — same-agent critical judge (NOT independent)

Latest Overture 2026-12-16.0 via STAC, per-target NRHP point +1km envelope
(buildings/addresses/places, conflation/oregon-multnomah/phase1.json), claimed
finished GERS excluded, no Overpass. Nomination Text read + Photos viewed
(cache conflation/oregon-multnomah/cache/86003175-*.pdf).

Evidence: 1913 12st French Renaissance red brick/off-white terra cotta, copper/green-tile mansard pedimented dormers, V-plan light court, Broadway entrance, 2st terra cotta base + 8st shaft + capital; 1913 rendering east/north. Parcel 100x200ft, 1913 block 100x100ft SW, 1959 southern addition
Decision: Match: Old 6b6bd3c3 named The Benson contains 309 SW Broadway + Benson places, rectangle 1834m2 = full 100x200 parcel (NRHP point 970m north offset); delineated NORTH/1913 half 100x100ft lobe only, 1959 addition not modelled; c00c25fa 310 Park Ave rejected
Candidate map: candidate map

Iterations: render1 viewed vs nomination photo/text (dormers buried / rear
azimuth / roof-prism swaps on several); render2 JUDGE same-agent largest
discrepancy fixed per script JUDGE comments; render3 re-render judged.
Renders: render1, render2, render3.

Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.0, 'features': 3.0, 'materials': 3.5, 'footprintFit': 3.5} mean 3.3. Footprint-fit >=2.5 required to publish.
Result: FINISHED GERS 6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02 models/oregon/multnomah/models-by-gers/6b6bd3c3-57ed-4c65-b8dc-f9dc702b1f02.gltf bytes=465170 sha256=d86c7bb0755ad238615e7d473fc2da5649b4361d0abbad95c81c58088bebb19c
Gaps: 1913 north 100x100ft half only; 1959 southern addition in same polygon not modelled; V light court simplified, mansard dormers simplified
Assumptive delineated-lobe/reassignment publish; shared/merged polygon labelled in index.
