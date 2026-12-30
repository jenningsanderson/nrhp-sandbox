# Oregon held rematch Clackamas/Lane/Yamhill — 2026-12-28

First feasible ~20 lobe/merged/address/duplicate tranche from the 45 held
(Clackamas 16 + Lane 15 + Yamhill 14, `conflation/oregon-held-audit.md`):
22 targets attempted. Per-target NRHP point +1 km envelopes, latest Overture
via STAC at run start: **2026-12-16.0** (buildings/addresses/places
range-read, `phase1.py`/`phase1.json`, candidate maps `pages/*-candidates.png`).
Candidate rejection/reassignment/delineated-lobe (Bookman precedent),
nomination Text+Photos PDFs cache-first sequential in `cache/` (72001082
companion also fetched), text read + photo sheets viewed
(`pages/*-thumb.png`; 14000180/100002598 photos embedded in Text PDF,
Photos PDF not digitized/stub, labelled). Bespoke re-sculpt per ref
(now `models/oregon/<county>/<ref>/sculpt.py`), render1 + same-agent critical judge fix +
render2 (`renders/`), judge labelled same-agent (depth 2/2, NOT independent),
footprint-fit >=2.5 publish else held. Only clackamas/lane/yamhill
`index.yaml` + their `models-by-gers/` edited. No manifest/site touched,
no push.

## Finished / publishable (12)
- Clackamas 82003722 Macksburg Lutheran Church 022572d4 north lobe delineated
  (south parsonage block rejected), fit 3.
- Clackamas 90000832 Bates House No.4 45e2adea south lobe delineated
  (north merged lobe rejected), exact address inside, fit 3.
- Clackamas 74001675 Dibble House REASSIGNED 648ca816 -> 23cf0b21
  (Dibble House Museum places + 620 S Molalla inside, 88.7m2 saltbox scale;
  old packet file removed), fit 3.5.
- Lane 91001558 Cochran-Rice house 24cc7692 exact address, fit 2.5.
- Lane 98000206 Shinn Cottage 3071015b named+exact, south L-lobe, fit 3.
- Lane 06000662 Marx-Schaefers 3227ba9f exact address, west square lobe
  (east garage strip rejected), fit 3.
- Lane 83002159 Springfield General Hospital 40a0a9f3 named place+exact
  address, fit 2.5.
- Lane 83002158 Alpha Tau Omega (Old) 44c94e07 exact address, south block
  lobe, fit 2.5.
- Lane 79002088 Campbell House 51b021f9 exact address, T-polygon, fit 2.5.
- Lane 79002087 Oregon Electric Station 60701f1f exact address+place,
  south strip 43.3m delineated (north complex rejected), fit 3.5.
- Yamhill 83002180 Fenton House 3ef20b2f exact address+county places, fit 2.5.
- Yamhill 100002598 Wennerberg Barn e9de7ae2 main east block delineated
  (west breezeway strip rejected), fit 3.

## Held (10, re-sculpted, machine-readable heldReason updated)
- Clackamas 75001580 Rock Creek Church fit 1.5 (ML rect axis contradicts
  S elevation/vestibule), 93000456 Vaughan fit 2 (401m2 no lobe),
  14000180 Oregon City Carnegie fit 2 (1270m2 expansion merged),
  93001502 Smith Motor fit 2 (1390m2 lobe ambiguous).
- Lane 72001083/72001082 Villard/Deady duplicate fit 2 (2740m2 theatre
  merged, east block not delineated to 115x69ft).
- Yamhill 87000344 Diehl-Seitters fit 2, 87000334 Carter-Goodrich fit 2,
  87000335 Commercial Club-Stuckey fit 1.5 (1675m2 shared block),
  87000408 Stuart fit 1.5, 87000333 Cain fit 1.5 (ML oversize).

## Counts
Clackamas 62 entries: 46->49 finished, 16->13 held.
Lane 77 entries (78 refs): 62->69 finished, 15->8 held.
Yamhill 50 entries: 36->38 finished, 14->12 held.
Remaining held in these counties: 33 (23 not attempted in this tranche).

## Validation
All 3 indexes YAML-parse; counts recomputed match; every modelFile exists,
bytes+sha256 match index, glTF JSON parses, 189 hashes unique across the
3 counties, no orphan/missing model files, held entries held=true with
heldReason/publishable=false/web=[], finished publishable with web entry,
22 scripts + 22 REVIEW.md + renders x2 present. Manifest not regenerated
(per task), so published-in-index != live on site yet.
