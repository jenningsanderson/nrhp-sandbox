---
nrhp_ref: '98000210'
nrhp_refs_all:
- '98000210'
name: Craven, Joseph and Priscilla, House
state: oregon
county: Polk
county_slug: polk
city: Monmouth
address: 858 E. Main St.
gers_id: ec992995-a98a-4799-aef2-a951f931f7e1
status: finished
publishable: true
held_reason: null
lon: -123.22611037333333
lat: 44.84877216666666
eave_height_m: 4.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000210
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
source_script: pipeline/manual/98000210.py
model_file: models/oregon/polk/models-by-gers/ec992995-a98a-4799-aef2-a951f931f7e1.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.22611037333333
  lat: 44.84877216666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000345d990178ce5ec0124f7633a36c46407cf88d0a77ce5ec0b84b2c3aa36c4640ed54af1177ce5ec0344d3338a56c46407b0cfbe277ce5ec023105432a56c464004abeae577ce5ec0bde88601a66c464022ef0b9e78ce5ec0406b7efca56c4640d40ca9a278ce5ec02dcc423ba76c464057d11f9a79ce5ec087cf8c34a76c4640e674fe9279ce5ec0bd022c4da56c464080f10c1a7ace5ec06a04d149a56c4640d9f456137ace5ec0cab61d64a36c46403f051b3279ce5ec071b3d36aa36c464021a7542e79ce5ec00603194ba26c4640abbea9fe77ce5ec06b3e5354a26c4640345d990178ce5ec0124f7633a36c4640
  bbox:
  - -123.2262025
  - 44.8487028
  - -123.2260157
  - 44.8488535
  index_anchor_offset_m: 0.88
---

# 98000210 — Craven, Joseph and Priscilla, House

858 E. Main St., Monmouth, Polk County, Oregon.

Status **finished**. GERS `ec992995-a98a-4799-aef2-a951f931f7e1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000210.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98000210 — Craven, Joseph and Priscilla, House (Monmouth)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Vernacular Gothic 1.5st cross-gabled balloon frame 33x44ft, steep roof central brick chimney, weatherboard 4/4 elongated sash; photo cross gables

Model: bespoke `pipeline/manual/98000210.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 155 m2, GERS `ec992995-a98a-4799-aef2-a951f931f7e1`).
Eave 4.2 m, total 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (porch_cols(b,FRONT,width_frac=0.45,h=2.6,depth=1.7,ncols=3); bay(b,FRONT,t=0.78,w=2.2,depth=0.8,h0=0.3,h1=3.6)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/98000210.py`; packet `models/oregon/by-gers/ec992995-a98a-4799-aef2-a951f931f7e1/model.gltf` +
`metadata.json` (77250 bytes, sha256 73e60450f80b…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: front bay glass slab removed (cross-gabled front, no bay in photo), porch kept, azimuth 3/4. Regenerated bespoke script; render3: render3. Verdict: Publishable.
