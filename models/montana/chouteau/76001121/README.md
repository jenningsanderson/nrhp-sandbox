---
nrhp_ref: '76001121'
nrhp_refs_all:
- '76001121'
name: Grand Union Hotel
state: montana
county: Chouteau
county_slug: chouteau
city: Fort Benton
address: 14th and Front Sts.
gers_id: bedbec01-530a-4be8-9898-bee07934b3cd
status: finished
publishable: true
held_reason: null
lon: -110.668224
lat: 47.816206
eave_height_m: 12.4
total_height_m: 12.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001121
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/76001121.py
model_file: models/montana/chouteau/models-by-gers/bedbec01-530a-4be8-9898-bee07934b3cd.gltf
index: models/montana/chouteau/index.yaml
---

# 76001121 — Grand Union Hotel

14th and Front Sts., Fort Benton, Chouteau County, Montana.

Status **finished**. GERS `bedbec01-530a-4be8-9898-bee07934b3cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001121.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture height 17.68 rejected vs 3-story text/photo; eave 12.4 modeled
- Window counts per facade approximate (photo 1 elevation)
- Chimneys removed 1960s per text, not modeled; PDF photo3 is Chouteau Co Jail misfiled, ignored

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**76001121 Grand Union Hotel — REVIEW (Rosebud/Chouteau churn 2026-12-28)**

Match: matched GERS bedbec01-530a-4be8-9898-bee07934b3cd assumptive=True tier B distanceM 220.0 areaM2 698.4
Evidence: Nearest fdca14e1/c4be7901/a3b328cb (7-17m, River/Front 1100-block) rejected: NRHP point ~220m SW of hotel, buildings too small/not 3-story 115x85ft; Reassigned bedbec01 (698.4m2, named Grand Union Hotel, OSM, 3 floors, h17.68 in Overture) containing Grand Union Hotel place (1 Grand Union Square) and Union Grille; 14th & Front vicinity, cream/red brick massing matches photo; 6433cd0f 921.8m2 contains 1103 Front rejected: Missouri River Lumber block SW

Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001121.pdf | https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001121.pdf (cache conflation/rosebud-chouteau-churn/cache/76001121-*.pdf, Section 7 read, photos viewed)

### Iterations
- render1 initial bespoke sculpt rooted in latest-Overture footprint, compared vs nomination photos
- render2 judge fixes: Ingomar steeper hips/taller tower; Engine smaller bell tower/door+dormer reposition; Grand Union denser windows; Lonetree SE gable windows; BLE/Pumping unchanged (passed)
- render3 same-agent critical judge re-render, no further change

### Critical judge (same-agent second pass, depth limit — NOT independent review)
Scores /5: {'massingRoof': 4, 'openingsBays': 3.5, 'features': 3.5, 'materials': 4, 'footprintFit': 4} mean 3.8. Footprint-fit >=2.5 required to publish.

### Gaps
- Overture height 17.68 rejected vs 3-story text/photo; eave 12.4 modeled
- Window counts per facade approximate (photo 1 elevation)
- Chimneys removed 1960s per text, not modeled; PDF photo3 is Chouteau Co Jail misfiled, ignored

Result: finished models/montana/chouteau/models-by-gers/bedbec01-530a-4be8-9898-bee07934b3cd.gltf bytes=270584 sha256=882006209330c1e6535d4cd9d2a5a6344c20fedebdabd75a281facf3e7f60088
