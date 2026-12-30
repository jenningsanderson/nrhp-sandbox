---
nrhp_ref: '88001522'
nrhp_refs_all:
- '88001522'
name: Hall--Chaney House
state: oregon
county: Clackamas
county_slug: clackamas
city: Milwaukie
address: 10200 SE Cambridge La.
gers_id: b844b87c-adc6-4aec-863c-c9cfb7f8f5f6
status: finished
publishable: true
held_reason: null
lon: -122.6468379107143
lat: 45.44892071428571
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001522.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001522.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001522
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
source_script: pipeline/manual/88001522.py
model_file: models/oregon/clackamas/models-by-gers/b844b87c-adc6-4aec-863c-c9cfb7f8f5f6.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.6468379107143
  lat: 45.44892071428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001c000000bac61d2565a95ec0c3d5011077b946400892770e65a95ec07bad3a6178b94640de6eee5465a95ec0c8a6a66e78b946408b2b781b65a95ec03251291b7bb94640a250059266a95ec07973b8567bb94640e33f93b366a95ec0dfb42ad379b946409c4b169c66a95ec039b874cc79b94640ae9ffeb366a95ec03948e3ab78b9464066ab819c66a95ec0fe8b56a478b94640fb8161af66a95ec01cbfa6bd77b9464066f09cd266a95ec0c3bb5cc477b946404eaeced666a95ec0c964277277b9464048eefa1667a95ec0dba1067877b946402abe463767a95ec0acc77dab75b946409cd54c0867a95ec005cbc7a475b946400789a36167a95ec06d46bc2b71b946406061777066a95ec0b5125f926fb946408526892565a95ec03d940d1071b94640a3563d0565a95ec030b209d572b946403ea8d5a164a95ec0787874c872b94640a387eb6264a95ec09016670c73b946400eb10b5064a95ec07d1b070374b94640fcb8478064a95ec07d772b4b74b946406167afe364a95ec0062d246074b946407f9763c364a95ec0f94a202576b9464067b1b90f65a95ec047448c3276b946403d1b03fc64a95ec04c5de80077b94640bac61d2565a95ec0c3d5011077b94640
  bbox:
  - -122.6469349
  - 45.4487174
  - -122.6467476
  - 45.4490765
  index_anchor_offset_m: 4.2
---

# 88001522 — Hall--Chaney House

10200 SE Cambridge La., Milwaukie, Clackamas County, Oregon.

Status **finished**. GERS `b844b87c-adc6-4aec-863c-c9cfb7f8f5f6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001522.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001522 — Hall--Chaney House (Milwaukie)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Mediterranean 2.5st beige stucco red clay tile roof, central stair tower, arched windows wrought-iron balconies, irregular wings; photo stucco tile roofs tower

Model: bespoke `pipeline/manual/88001522.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 360 m2, GERS `b844b87c-adc6-4aec-863c-c9cfb7f8f5f6`).
Eave 7.0 m, total 10.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (bay(b,FRONT,t=0.75,w=3.4,depth=0.8,h0=3.8,h1=4.5,mat='accent'); chimney_at(b,b.cx-6,b.cy,11.2)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/88001522.py`; packet `models/oregon/by-gers/b844b87c-adc6-4aec-863c-c9cfb7f8f5f6/model.gltf` +
`metadata.json` (284279 bytes, sha256 ebad4142ced2…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: central polygonal stair tower kept, tall arched tower window added (Sec7), accent bay slab removed, azimuth to west front. Regenerated bespoke script; render3: render3. Verdict: Publishable.
