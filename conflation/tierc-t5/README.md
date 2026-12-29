# Montana Tier C churn tranche 5 EAST/NORTH 2026-12-28 + Oregon held audit prep

Targets: Chouteau 80002404 County Courthouse, 08001383 Eagle Butte School;
Rosebud 89002347 Cold Springs Ranch House, 94001067 Bookman General Store (tier X);
Daniels 05000279 LaPierre Barn; Sheridan 93001146 Larsen Homestead (tier N),
93001147 Thornwood School (tier N). None were in county indexes (census additions).
Phase 1: per-target envelope = NRHP point +1 km (whole-county envelopes not
fetched, batch C precedent). Latest Overture discovered via stac.overturemaps.org
at run start: 2026-12-16.0. Buildings/addresses/places range-read per envelope
(phase1.json candidates <=600m; phase1b.json name/address/place reassignment
search over full envelope). Candidate maps pages/*-candidates.png.
Nomination PDFs cache-first sequential in cache/ (no 429), text read + photo
sheets viewed. Bespoke pipeline/manual/<ref>.py (+ _tierc_t5_builder.py),
renders x3 incl same-agent critical judge (depth 2/2, NOT independent),
footprint-fit <2.5 => held. Only chouteau/rosebud/daniels/sheridan indexes
edited (+ conflation/oregon-held-audit.md). No manifest/site touched, no push.

## Finished (4)
- 80002404 Chouteau County Courthouse 0e8a2d76 named, 441m W of NRHP point
  (point offset E; Front St nearest rejected), 1308 Franklin places at building.
- 08001383 Eagle Butte School f79c2b2b named + contains 3536 Eagle Butte
  School Rd; polygon oversize vs 52x20ft, fit 3/5.
- 89002347 Cold Springs Ranch House 3ba79cb5 L-polygon house main rectangle +
  NE garage wing merged oversize, fit 2.5/5 borderline; west outbuildings rejected.
- 94001067 Bookman General Store b12993ba named Jersey Lilly polygon, Bookman
  north block only (23.5x14.9m, 49ft frontage). FLAG: bank 94001069 model sits
  on 56b80823 USPS/305 First Ave polygon east of Main St row -- bank rematch
  needed, not edited here.

## Held (3)
- 05000279 LaPierre Barn sculpted on d9896f9f but HELD: ML rectangle
  9.3x30.8m longitudinal split vs 54x84ft barn, footprint-fit 2/5.
- 93001146 Larsen Homestead HELD unmatched, no model: only 2 ML buildings in
  1km, nearest 664m, none matches house/barn/outbuilding complex.
- 93001147 Thornwood School HELD unmatched, no model: nearest 418m,
  59 Thornwood farmstead cluster none matches L-plan school.

Census: chouteau 11->13 (12 finished/1 held), rosebud 14->16 (16 finished),
daniels 2->3 (2 finished/1 held), sheridan 2->4 (2 finished/2 held).

## Oregon held audit prep
conflation/oregon-held-audit.md: 265 held of 1,410 entries, merged/oversize
196 + fragment 39 = 89% footprint-geometry; county table + rematch-feasible
ranking. No Oregon edits.
