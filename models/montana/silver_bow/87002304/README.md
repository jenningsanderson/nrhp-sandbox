---
nrhp_ref: '87002304'
nrhp_refs_all:
- '87002304'
name: Hawthorne Grade School
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: 3500 White Way
gers_id: f6d72a77-7c1f-47a6-bfc9-1ff6cceade22
status: finished
publishable: true
held_reason: null
lon: -112.48825696923078
lat: 45.97445816153846
eave_height_m: 7.59
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002304
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87002304.py
model_file: models/montana/silver_bow/models-by-gers/f6d72a77-7c1f-47a6-bfc9-1ff6cceade22.gltf
index: models/montana/silver_bow/index.yaml
anchor:
  lon: -112.48825696923078
  lat: 45.97445816153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d0000009d42531b411f5cc0d8fb43e9c1fc464071b1fdbf451f5cc002a9030fc2fc464059b44afa451f5cc0dfbb7262b4fc464091c547d5401f5cc0cd508138b4fc464069f6e5713d1f5cc08297cfa8affc464082e2c7983b1f5cc06fc44950b2fc46402860e05e3e1f5cc0a327c00bb6fc46402860e05e3e1f5cc0f695ac2fb7fc46403f5af7ea3e1f5cc096a1e018b8fc46403fb9b76c3e1f5cc021866753bffc464041c527533b1f5cc04e9c37a9c3fc46401c42959a3d1f5cc005ca5ccfc6fc46409d42531b411f5cc0d8fb43e9c1fc4640
  bbox:
  - -112.4886461
  - 45.9741107
  - -112.4879959
  - 45.9748172
  index_anchor_offset_m: 12.77
---

# 87002304 — Hawthorne Grade School

3500 White Way, Butte, Silver Bow County, Montana.

Status **finished**. GERS `f6d72a77-7c1f-47a6-bfc9-1ff6cceade22`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87002304.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, U-shaped, Collegiate Gothic style structure with a flat roof and concrete foundation
- original 1917 building is polychromated brick veneer with sandstone and white terra cotta trim
- west facade has the main entrance with a recessed entry flanked by towers with mock-crenelated towers
- south tower contains three 1/1 double-hung windows, one in each bay of the tower
- north tower is taller than the south tower and contains vents on three sides, has a sandstone crenelated top with sandstone scuppers
- Within the entry recession are two wooden doors with 3-light windows. A Tudor arch with carved sandstone detailing and a panel with the name "Hawthorne School" marks the entry

## Gaps

- U-shaped plan modeled as solid 1917 block within footprint (courtyard/gym interior not visible from outside; east gym wall + wing junctions modeled). Chimney plan position inferred from photos (behind entry, south of centre).
- West window groups: text two sets of three per entry bay vs photos showing larger transomed groups; modeled five-light groups with transom panels as photographed, counts approximate.
- 1958 wing window rows modeled six per long face (text row of five 2-light; photo p.11 shows longer ribbon on north wing).
- ML height 7.59 m retained only as tower-scale check; parapet 5.6 m / north tower 8.6 m / chimney 12.2 m inferred. Dark polychrome brick + white trim from text/photos; name panel modeled without lettering.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
