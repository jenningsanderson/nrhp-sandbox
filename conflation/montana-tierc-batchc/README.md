# Montana Tier C churn batch C 2026-12-28 — held/unmatched rematch feasible subset

Screened 12 Tier C statewide (queue score/distance/address/name convergence,
excl Rosebud/Chouteau/Missoula), final subset 10. Screened out after Phase 1:
80002419 Sims-Garfield Ranch (6-structure complex, no single defensible main
ID) and 70000362 Canyon Creek Laboratory (thin text, playhouse/house ambiguity)
— no index entries for those two.
Phase 1: per-target envelope = NRHP point +1 km (statewide targets; whole-county
envelopes not fetched, Gallatin/Carbon precedent). Latest Overture discovered via
stac.overturemaps.org at run start: 2026-12-16.0 (queue was 2026-11-18.0).
Buildings/addresses/places range-read from GeoParquet in each envelope;
raw candidates phase1.json, candidate maps pages/*-candidates.png.
Candidate rejection/reassignment evidence per building in county index.yaml
metadata and pipeline/manual-review/<ref>-REVIEW.md.
Nomination PDFs cache-first sequential in cache/ (no 429), text read + photo
pages viewed. Bespoke scripts pipeline/manual/<ref>.py, renders x3 incl
same-agent critical judge (depth 2/2, NOT independent). No site/manifest touched,
no push.

## Finished (7)
- 95001570 Many Glacier Barn (Glacier) 41d8eed1 named Barn, contains 35 Barn Rd;
  bunkhouse contributing not modeled (defe2b84 vs 3cae4f45 ambiguity).
- 01000203 Lee Creek Snowshoe Cabin (Glacier) 1a09afe4 named Patrol Cabin,
  only building in 1 km.
- 02000047 Halfway House (Stillwater) 4304bf9d assumptive, only house within 81 m.
- 86002765 Tourist Hotel (Sanders) 81979e2a assumptive 801 Main = 101 renumbered;
  Gem Saloon c24b2b82 rejected claimed.
- 86002777 House at 916 Preston (Sanders) reassigned fdd49909 by Preston
  sequence (906 nearest rejected), assumptive.
- 80002400 Belt Jail (Cascade) reassigned f7588331 by 28x30 ft size;
  nearest cb2f05c5 210 m2 rejected oversize, assumptive.
- 82003168 Little Bear School (Gallatin) reassigned aa38e71b school-scale;
  nearest ebe28443 15815 Portnell house rejected, assumptive.

## Held (3)
- 87001270 Baldwin House (Big Horn) sculpted on 7c626859 but HELD:
  footprint 4.2x20.6 m thin merged vs photo house width, footprint-fit 2/5.
- 71000483 Pierre Wibaux House (Wibaux) HELD unmatched, no model:
  thin split e662dbc6 vs 25x75 ft house, museum polygon site-scale merged.
- 91000758 Metcalf House (Ravalli) HELD unmatched, no model:
  candidates addressed E 2nd/Railroad, none converges with 214 Pine St.

Census entries added to glacier/stillwater/sanders/cascade/big_horn/gallatin/
wibaux/ravalli index.yaml. Note: stillwater index changed concurrently during
finalize validation (entries 8->9, queued 1 added by another agent); batch C
entry 02000047 intact, counts in file are post-concurrent-change.
Gallatin duplicate ref 87001838 is pre-existing Spieth two-GERS, not batch C.
