---
nrhp_ref: '99000942'
nrhp_refs_all:
- '99000942'
name: Spencer, Arthur Champlin, and Margaret Fenton Spencer House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1812 SE Myrtle St.
gers_id: 49784c1b-12a7-4217-91aa-d75da6793fc2
status: finished
publishable: true
held_reason: null
lon: -122.69666524615384
lat: 45.51065488461539
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000942.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000942.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000942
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
source_script: pipeline/manual/99000942.py
model_file: models/oregon/multnomah/models-by-gers/49784c1b-12a7-4217-91aa-d75da6793fc2.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69666524615384
  lat: 45.51065488461539
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000000dc0ab8a95ac5ec059bd68345ec14640fb3db14e95ac5ec0c311ff0b5fc1464024d1cb2896ac5ec09a1c88765fc1464018def64e96ac5ec0ed629ae95ec14640897c975297ac5ec00b62a06b5fc14640ff1f274c98ac5ec0608610a15bc14640d68c0c7297ac5ec0baff232e5bc146402a5d555197ac5ec0963daeb25bc14640a798de5996ac5ec0783ea8305bc14640fb68273996ac5ec0547c32b55bc14640ba68c87894ac5ec09c2e30d05ac14640f0390bd693ac5ec0dc2bf3565dc146400dc0ab8a95ac5ec059bd68345ec14640
  bbox:
  - -122.6967955
  - 45.5105839
  - -122.6965232
  - 45.5107258
  index_anchor_offset_m: 2.14
---

# 99000942 — Spencer, Arthur Champlin, and Margaret Fenton Spencer House

1812 SE Myrtle St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `49784c1b-12a7-4217-91aa-d75da6793fc2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000942.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000942 — Spencer, Arthur Champlin, and Margaret Fenton Spencer House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Colonial Revival 2.5st wood frame 45ft wide, hip roof dormers, full porch columns, brick chimney; photo hilltop porch front

Model: bespoke `pipeline/manual/99000942.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 207 m2, GERS `49784c1b-12a7-4217-91aa-d75da6793fc2`).
Eave 6.8 m, total 10.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (gablet(b,FRONT,t=0.35,w=2.2,h0=6.6,h=9.4); gablet(b,FRONT,t=0.65,w=2.2,h0=6.6,h=9.4)) and flipped azimuth to photo front. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/99000942.py`; packet `models/oregon/by-gers/49784c1b-12a7-4217-91aa-d75da6793fc2/model.gltf` +
`metadata.json` (127852 bytes, sha256 cce76e92e9d5…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: azimuth flipped to east colonnaded porch front (render2 showed rear), dormers kept. Regenerated bespoke script; render3: render3. Verdict: Publishable.
