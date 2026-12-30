---
nrhp_ref: '91000056'
nrhp_refs_all:
- '91000056'
name: Elm Street Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1825--1837 SW Elm St.
gers_id: 510559f7-f019-4af1-b1b1-aafcf27f8fbf
status: finished
publishable: true
held_reason: null
lon: -122.69753951142859
lat: 45.50984114571428
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000056
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000056.py
model_file: models/oregon/multnomah/models-by-gers/510559f7-f019-4af1-b1b1-aafcf27f8fbf.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69753951142859
  lat: 45.50984114571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000023000000ec94fda9a7ac5ec0321697f441c14640b01d8cd8a7ac5ec056aafa4b41c146408d614ed0a6ac5ec056f2b1bb40c14640ec3b759ba6ac5ec0bb13477941c14640fed71423a6ac5ec062b4d83741c14640cf818a4fa6ac5ec056c49f9740c14640226c787aa5ac5ec01b7edc2340c1464040852348a5ac5ec0af230ed940c146404c78f821a5ac5ec0bb2decc440c1464082d60d25a4ac5ec007a51e5844c146403bfc3559a3ac5ec048dc63e943c14640a079ef5ea4ac5ec050357a3540c14640c4c59b46a4ac5ec0033c0e2840c14640a090f870a4ac5ec09e488b8e3fc14640cab61d64a3ac5ec009d16bfd3ec146409bed6536a3ac5ec0bcbd5aa43fc14640b3bc06d8a2ac5ec0dad605723fc14640b9061104a3ac5ec0cee6ccd13ec146400cace3f8a1ac5ec0ce2e84413ec146405a6034d0a1ac5ec0e023acd73ec14640074bd0baa1ac5ec0bca9edcb3ec14640fb462a42a0ac5ec0b378b13044c146409c3ef152a0ac5ec084f4143944c1464043c879ff9fac5ec0245c6d6a45c14640d70eeb32a1ac5ec0180ad80e46c146407246de83a1ac5ec0b35e0ce544c1464076c993ffa4ac5ec082305cc246c14640b212f3aca4ac5ec0f91807f247c1464010d0d8f2a5ac5ec0e7c182a048c14640b728b341a6ac5ec0e751f17f47c1464099f8fe61a6ac5ec01d098f9147c1464004368c27a7ac5ec0b330fac044c1464093c2610ea7ac5ec066378eb344c146402d848bcba7ac5ec067cd340642c14640ec94fda9a7ac5ec0321697f441c14640
  bbox:
  - -122.6977445
  - 45.5097124
  - -122.6972655
  - 45.5100289
  index_anchor_offset_m: 11.49
---

# 91000056 — Elm Street Apartments

1825--1837 SW Elm St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `510559f7-f019-4af1-b1b1-aafcf27f8fbf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000056.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000056 — Elm Street Apartments (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1916 Craftsman Elm St Apartments 8-unit 2st U-plan central courtyard, four 2st porches flanking courtyard, low-pitch hip roof, brick/stucco/half-timber bands, daylight basement, brick chimneys; photo courtyard porches gabled/hipped roofs

Model: bespoke `pipeline/manual/91000056.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 656 m2, GERS `510559f7-f019-4af1-b1b1-aafcf27f8fbf`).
Eave 6.8 m, total 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
brick chimney over hip roof; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91000056.py`; packet `models/oregon/by-gers/510559f7-f019-4af1-b1b1-aafcf27f8fbf/model.gltf` +
`metadata.json` (261293 bytes, sha256 bfe539949a61…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/91000056-Text.pdf), nomination photos viewed (conflation/oregon/cache/91000056-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: gabled porch roofs added over two-storey porches, chimney raised above hip roof. Regenerated bespoke script (no procedural generator), render3 saved: render3.
