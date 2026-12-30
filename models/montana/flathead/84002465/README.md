---
nrhp_ref: '84002465'
nrhp_refs_all:
- '84002465'
name: Bull Head Lodge and Studio
state: montana
county: Flathead
county_slug: flathead
city: Apgar
address: Off Going-to-the-Sun-Rd.
gers_id: 7b9a53f6-0049-4412-bb6b-9751b74d19f8
status: finished
publishable: true
held_reason: null
lon: -113.9969317
lat: 48.53298578
eave_height_m: 3.0
total_height_m: 7.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002465
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 4
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/84002465.py
model_file: models/montana/flathead/models-by-gers/7b9a53f6-0049-4412-bb6b-9751b74d19f8.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.9969317
  lat: 48.53298578
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/flathead-churn/phase1.json
  footprint_wkb_hex: 0103000000010000000500000019479b99cf7f5cc0dc0253173a4448407233dc80cf7f5cc0a22424d236444840aafc21ecca7f5cc013c6600f374448405110e104cb7f5cc0b8e4b8533a44484019479b99cf7f5cc0dc0253173a444840
  bbox:
  - -113.9970459
  - 48.532923
  - -113.9967604
  - 48.53303
  index_anchor_offset_m: 23.52
---

# 84002465 — Bull Head Lodge and Studio

Off Going-to-the-Sun-Rd., Apgar, Flathead County, Montana.

Status **finished**. GERS `7b9a53f6-0049-4412-bb6b-9751b74d19f8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002465.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Studio (contributing #2, separate footprint likely 493 Grist Rd) not modeled - matched lodge only
- Footprint rectangle 20.7x11.1m includes addition/porch; no dimensions in Section 7, plan proportions from photo
- North elevation fenestration inferred; log colour from B/W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002465 Bull Head Lodge and Studio — REVIEW (Flathead churn 2026-12-28)**

Match: matched GERS 7b9a53f6-0049-4412-bb6b-9751b74d19f8 assumptive=True tier B distanceM 15.0 areaM2 229.5
Evidence: Nearest 7b9a53f6 (15.0m, residential/cabin, 20.7x11.1m, 229.5m2) accepted assumptive: contains address 489 Grist Road; long E-W rectangle fits lodge+west clapboard addition+porch in east-elevation photo; no dimensions in Section 7 to contradict it; b0b2b89a (17.8m, 9.1m2 shed) and 873c8517 (24.8m, house, contains 463 Grist Road) rejected: shed scale / neighbouring house address; Studio (contributing #2) is a separate footprint (likely 6c9623ee cabin, 493 Grist Road, 30.7m) and is not modeled; matched building only

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002465.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002465.pdf (cache conflation/flathead-churn/cache/84002465-*.pdf, text read, photos viewed)

### Iterations
- render1 SE view: west clapboard addition hidden behind log bands, porch door behind centre post
- render2 addition proud + windows on addition face, lower branch rail added
- render3 JUDGE same-agent: clapboard south face over log bands, door shifted off post

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 3} mean 3.4. Footprint-fit >=2.5 required to publish; Schoenberger held at 2.

### Gaps
- Studio (contributing #2, separate footprint likely 493 Grist Rd) not modeled - matched lodge only
- Footprint rectangle 20.7x11.1m includes addition/porch; no dimensions in Section 7, plan proportions from photo
- North elevation fenestration inferred; log colour from B/W photos

Result: finished models/montana/flathead/models-by-gers/7b9a53f6-0049-4412-bb6b-9751b74d19f8.gltf bytes=76619 sha256=9388e25d20151d07017b02c8a4fe578c6bcf92d051aa71b8ad9482cd40f5a6cb

### Independent critical judge (separate agent, 2026-12-28)
Re-read nomination cache text + viewed photo pages + render3. Scores /5 post-fix: {'massingRoof': 3.5, 'openingsBays': 3.5, 'features': 3.5, 'materials': 3.5, 'footprintFit': 2.5} mean 3.30. INDEP JUDGE render4: roof ridge 5.7->7.25m to match photo steep pitch; triplet slits -> one wide multi-light casement group; skylight/chimney/gable window raised. Footprint 2.5 borderline (20.7x11.1m/229.5m2 large vs photo proportions, but 489 Grist Rd inside, no Section 7 dimensions contradict) - kept finished at threshold, flagged.
Render: render4
