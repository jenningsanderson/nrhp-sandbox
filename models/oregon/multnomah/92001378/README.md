---
nrhp_ref: '92001378'
nrhp_refs_all:
- '92001378'
name: Crumpacker, Maurice, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 12714 SW. Iron Mountain Blvd.
gers_id: 2f202189-555e-47ba-9015-e5e96b243c65
status: finished
publishable: true
held_reason: null
lon: -122.658386916
lat: 45.433037596000005
eave_height_m: 6.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001378
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001378.py
model_file: models/oregon/multnomah/models-by-gers/2f202189-555e-47ba-9015-e5e96b243c65.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.658386916
  lat: 45.433037596000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001900000054162aa421aa5ec0af0d709c6fb746400df49a6821aa5ec026f61acc70b7464065f1acee22aa5ec0ccaa196371b746405f31d92e23aa5ec0e44e441a70b746405f8dfd7623aa5ec07f411c3570b74640ac9d729623aa5ec07451e3946fb74640a6dd9ed623aa5ec0e5c40dae6fb7464071f8eea023aa5ec02cfb09c270b7464017c15a1025aa5ec00234a55071b74640f3e7db8225aa5ec05c57cc086fb746404d9539a723aa5ec074b33f506eb74640a006c20424aa5ec02864e76d6cb7464065a6594524aa5ec099d711876cb746403567d88324aa5ec05878f2446bb746401796e42524aa5ec0584ae0206bb74640e76d6c7624aa5ec04d18288469b74640f46679c322aa5ec0472dded968b7464089ca2b7c22aa5ec09af7ee456ab7464024a996be21aa5ec005dcf3fc69b74640660eee7321aa5ec0a59f70766bb746404e6d5ff621aa5ec01c469ca96bb74640e3a2ff8a21aa5ec02d358ccc6db746406cfcd35721aa5ec0a47f93b76db7464013865c0421aa5ec0d32b0a606fb7464054162aa421aa5ec0af0d709c6fb74640
  bbox:
  - -122.6585395
  - 45.4328873
  - -122.6582652
  - 45.4331478
  index_anchor_offset_m: 2.47
---

# 92001378 — Crumpacker, Maurice, House

12714 SW. Iron Mountain Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2f202189-555e-47ba-9015-e5e96b243c65`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001378.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001378 — Crumpacker, Maurice, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Tudor Revival stucco 2st long rectangle+L garage wing, steep gables bays projections, roughcast plaster chimneys, wood shake roof casements; photo white gabled front

Model: bespoke `pipeline/manual/92001378.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 353 m2, GERS `2f202189-555e-47ba-9015-e5e96b243c65`).
Eave 6.0 m, total 10.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (chimney_at(b,b.cx-6,b.cy,10.8,s=1.0); chimney_at(b,b.cx+6,b.cy,10.8,s=1.0); bay(b,FRONT,t=0.85,w=2.8,depth=0.9,h0=0.3,h1=5.4)) and flipped azimuth to photo front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/92001378.py`; packet `models/oregon/by-gers/2f202189-555e-47ba-9015-e5e96b243c65/model.gltf` +
`metadata.json` (304370 bytes, sha256 77b86e6c1482…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: steep gables + arched entry moved from north edge to west front edges10/14 (photo west elevation), bay glass split, azimuth to west front. Regenerated bespoke script; render3: render3. Verdict: Publishable.
