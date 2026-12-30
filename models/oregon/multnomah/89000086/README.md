---
nrhp_ref: '89000086'
nrhp_refs_all:
- '89000086'
name: Knight, F. M., Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3300 SE Belmont
gers_id: 7d510011-2f13-472a-8639-835284294e1b
status: finished
publishable: true
held_reason: null
lon: -122.63074388
lat: 45.51631752
eave_height_m: 7.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000086
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000086.py
model_file: models/oregon/multnomah/models-by-gers/7d510011-2f13-472a-8639-835284294e1b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63074388
  lat: 45.51631752
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000eede9bf05ca85ec08e08217b18c24640284a9ddb5fa85ec01dc3088618c2464058ce39d35fa85ec0f683150214c24640531ad6f95ca85ec0fc8804f813c24640eede9bf05ca85ec08e08217b18c24640
  bbox:
  - -122.6308507
  - 45.5162344
  - -122.6306726
  - 45.5163734
  index_anchor_offset_m: 2.06
---

# 89000086 — Knight, F. M., Building

3300 SE Belmont, Portland, Multnomah County, Oregon.

Status **finished**. GERS `7d510011-2f13-472a-8639-835284294e1b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000086.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Bracket/dentil cornice schematic crest
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000086 — Knight, F. M., Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/89000086-Text.pdf`, `89000086-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Italianate wood-frame commercial 2st ~50x60ft brick foundation, 3ft parapet flat roof ornament north front only, bevel-channelled shiplap cornerboards, three doorways recessed entrances display windows, 2nd pair 1-over-1 sash flanked polygonal projecting bays, cornice scrolled brackets dentils sawtooth; photo west/north shiplap parapet bays

Model: bespoke `pipeline/manual/89000086.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 210 m2, GERS `7d510011-2f13-472a-8639-835284294e1b`).
Eave 7.4 m, total 8.4 m, roof `flat`, floors/opening rows 2,
front azimuth ~0deg. Features written in script: bay2, band, crest.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Bracket/dentil cornice schematic crest. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89000086.py`; packet `models/oregon/by-gers/7d510011-2f13-472a-8639-835284294e1b/model.gltf` +
`metadata.json` (123771 bytes, sha256 ac84aa200934…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000086-Text.pdf`), nomination photos viewed (`89000086-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: three-foot parapet and bracketed cornice on north front only (Sec7/photo); parapet raised, floating cresting removed, cornice brackets added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
