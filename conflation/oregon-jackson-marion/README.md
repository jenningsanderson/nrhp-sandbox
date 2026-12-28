# Oregon held rematch — Jackson (34) + Marion (19), first feasible subset 2026-12-28

Phase 1: all 53 held targets screened. Per-target envelope = NRHP point
+1 km (overlapping envelopes union-fetched per cluster, superset);
latest Overture discovered via stac.overturemaps.org at run start:
**2026-12-16.0** (indexes were 2026-11-18.0). Buildings/addresses/places
range-read per envelope (`phase1.py`/`phase1.json`/`phase1.log`,
candidate maps `pages/*-candidates.png`, analysis `analysis.txt`).
Candidate rejection/reassignment/lobe per building below + index metadata.
Nomination Text+Photos PDFs for the 22 attempted: cache-first sequential
2 s pauses in `cache/` (all 200, no 429), Section 7 text read
(`text/`), photo pages viewed (`pages/photosheet*.png`).
Bespoke re-sculpts `scripts/<ref>.py` (+`_builder.py`/`_helpers.py`),
renders x3 in `renders/`, same-agent critical judge (depth 2/2, NOT
independent review), footprint-fit <2.5 => held. Only Jackson/Marion
indexes + their models-by-gers + this directory touched.
**No manifest regeneration, no push** (manifest md5 unchanged).

## Result: 22 attempted, 20 finished, 2 held

Jackson 103 entries: 69 finished/34 held -> **83 finished/20 held**.
Marion 79 entries: 60 finished/19 held -> **66 finished/13 held**.

### Finished (20)
- 86002921 Jackson County Courthouse -> 4ebff3d6 named Jackson County
  Offices 1327m2 23.5x59.5m contains 10 S Oakdale vs 197x75ft text;
  old named-courthouse fragment rejected. Fit 3.5.
- 96000172 Medford Central Firehall -> 8ad64b3f 457m2 15.1x30.4m
  =50x100ft exact (121 E 6th sequence); Portal Brewing polygon rejected. Fit 4.
- 90000280 Tayler-Phipps -> 39085149 contains 221/225 E Main (swap);
  old 209/213 polygon rejected. Fit 3.5.
- 82003727 Wilkinson-Swem -> bed7d04e contains 217/219 E Main, 20ft
  frontage exact, depth truncated. Fit 2.5.
- 80003319 Bank/Vaupel/Oregon Hotel: pair modelled, old named bank
  599c8ac6 + named Vaupel 4a1e24e5 (56x100ft). Fit 3.5.
- 88001115 Lucas/Rose pair: f3635a16 (59 6th) + 8e18be63 (77 6th)
  exact addresses; 55m2 fragment rejected. Fit 3.
- 92000664 Sweeney -> f9e80d1f 109m2 at 2336 Table Rock vs 32x36ft+alcove;
  2386/2402 rejected. Fit 4.
- 92001328 Peerless Rooms: lobe, named Peerless Hotel contains 243 4th,
  rear addition merged. Fit 2.5.
- 98000626 Whited: lobe, exact 321 N Main, rear ell merged. Fit 2.5.
- 82001506 Nininger: lobe, exact 80 Hargadine; 102 S Pioneer rejected
  despite NRHP point inside it. Fit 3.
- 80003318 Eddings-Provost -> 0a9db3f9 exact 364 Vista articulated;
  364-1/2 fragment rejected. Fit 3.
- 96000629 SP Depot: lobe, exact 147 N Front, central length oversize. Fit 2.5.
- 92001331 Wagner Creek School: lobe, exact 8448, porches/NE addition
  in articulated polygon. Fit 3.
- 81000492 Bybee: lobe, named, exact 4491, T-plan+water tower. Fit 3.
- 82003737 Farrar -> 35870537 648m2 25.4x25.7m contains 363-367 State
  vs 82x80ft; Gray Building 393 rejected. Fit 4.
- 96001050 Victor Point School -> 8c75920a 89m2 across road (1156)
  vs 24x32ft; modern elementary rejected. Fit 4.
- 81000509 Minto ensemble: 821+835+841 exact Saginaw polygons. Fit 3.5.
- 79002122 Starkey-McCully: 223+233 Commercial slices, combined
  22.5m frontage vs remaining ~21.3m, depth oversize. Fit 2.5.
- 80003353 Geer Farmhouse -> 4d2556f2 exact 12390 Sunnyview farmstead
  polygon, farmhouse lobe modelled; fragment rejected. Fit 2.5.
- 82003736 Queen of Angels Priory: exact 840 S Main articulated
  main+U-wings, main text-dimension prism on west lobe. Fit 2.5.

### Held after attempt (2)
- 91000043 Corning Court Ensemble: 5 polygons vs 8 lots/houses, old
  polygon merges several; identity unestablished, fit 2/5.
- 91000168 Star Ranger Station: 522m2 cross merges office+residence/
  other, office lobe not delineated, fit 2/5.

### Not attempted (31 of 53; phase1 candidates in phase1.json)
Jackson 18: Campbell 80003316, Grainger 90000289, Cooley-Neff 07000923,
Liberty 78002292 (point/address offset, needs address search),
Gold Hill HS 91000046, Holmes 100006685, Chappell-Swedenburg 82001503,
Camp White 16000881, Prospect Hotel 80003327, McCall 81000488
(point in commercial block, needs address search), Root-Banks 94000807,
Reames 91000049, Carter 79002065, Perozzi 80003320, Hafer 83002153,
Central Point School 80003321, Pracht 81000489, Fredenburg 82003726.
Marion 13: Drake 11000078, Gill 80003351, Daue 85001181,
Jefferson Methodist 80003346, Adolph 80003348, St Mary's 76001583,
Windischar 80003347, Deidrich 06000570, Beauchamp 100004557,
Chemeketa 88000275, Pleasant Grove 75001591+, Settlemier 74001704
(point offset), Kirk 87000867. Several are lobe-feasible next
(Jefferson, St Mary's, Windischar, Kirk, Holmes, Gold Hill, Carter,
Perozzi, Pracht, Gill/Adolph party-wall slices).

## Validation
- `pipeline/county_index.py validate`: **OK** — oregon entries=1410
  finished=1193 held=217 queued=0 publishableRefs=1193 modelFiles=1410
  duplicateHashes=0 (state totals include concurrent work in other
  counties; Jackson/Marion counts above verified directly).
- All 22 attempted: index entry rekeyed/updated, model file present,
  bytes/sha256 match index, finished have web entry, held have
  machine-readable held flag + heldReason and no web entry.
- Old model files removed where rekeyed and not reused (9 files);
  Tayler/Wilkinson swap reuses 39085149 as Tayler model.
- Manifest untouched (md5 e7fde1e3b7a8a2b2a6034d7e3a847542 before/after),
  no push. Manifest regeneration will pick up the 20 new finished.
