# Ketchikan Gateway County, Alaska — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `alaska-ketchikan-gateway-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 17 · sculpt scripts: 6 · packages built: 6 · package failures: 0 · census refs without sculpt: 11
- Index counts: `{"entries": 17, "finished": 2, "held": 4, "queued": 0, "unmatched": 11, "publishableRefs": 2}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [05000897](05000897/README.md) | Ketchikan Federal Building | Ketchikan | `8658e703-6b58-4de4-ba97-8ed414c2a7cd` | held | HELD | [{'label': 'Judge table', 'scores': '3.0 / 2.0 / 3.0 / 4.0 / 2.0 / 2.8 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 4.0 / 2.5 / 3.4 (footprint/massing/roof/facade/identity/mean)'}] |
| [05000898](05000898/README.md) | Clover Pass School | Knudson Cove | `164daf2f-ad49-4643-afb7-8f43c21109ab` | held | HELD | [{'label': 'Judge table', 'scores': '4.0 / 3.0 / 3.0 / 4.0 / 2.5 / 3.3 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.0 / 3.5 / 3.5 / 4.0 / 2.5 / 3.5 (footprint/massing/roof/facade/identity/mean)'}] |
| [87000716](87000716/README.md) | First Lutheran Church | Ketchikan | `f4e41ff9-a4b1-476a-b1d2-b3029c88b9a4` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 2.5 / 3.0 / 4.0 / 3.0 / 3.2 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.0 / 3.5 / 3.5 / 4.0 / 3.0 / 3.4 (footprint/massing/roof/facade/identity/mean)'}] |
| [89001415](89001415/README.md) | Gilmore Building | Ketchikan | `f2977f47-e9cf-48d4-9678-6f7d2c47a24c` | finished | PASS | [{'label': 'Judge table', 'scores': '2.5 / 3.5 / 3.5 / 3.0 / 3.0 / 3.1 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '4.0 / 4.0 / 3.5 / 3.5 / 3.5 / 3.7 (footprint/massing/roof/facade/identity/mean)'}] |
| [93000336](93000336/README.md) | The Star | Ketchikan | `bcc92b9f-41bc-41e2-aa6e-3ebc93dd0ab8` | held | HELD | [{'label': 'Judge table', 'scores': '3.5 / 2.5 / 2.5 / 3.5 / 2.0 / 2.8 (footprint/massing/roof/facade/identity/mean)'}, {'label': 'Judge table', 'scores': '3.5 / 3.5 / 3.5 / 3.0 / 2.0 / 3.1 (footprint/massing/roof/facade/identity/mean)'}] |
| [93000338](93000338/README.md) | Chief Kashakes House | Saxman | `c8a09dd2-dfa7-41d1-b4f0-1db73de507ef` | finished | PASS | [{'label': 'Judge table', 'scores': '4.0 / 3.5 / 3.0 / 4.0 / 3.0 / 3.5 (footprint/massing/roof/facade/identity/mean)'}] |

## Census refs without a sculpt script yet

- 03001378 Guard Island Lighthouse — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 14000454 Creek Street Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 16000467 Downtown Ketchikan Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 70000916 Totem Bight State Historic Site — status unmatched, held: no defensible footprint: replica community house + totem poles; nearest footprint edge 115m (36m2 park structure), clan-house footprint not identifiable among park buildings in Overture
- 71001090 Alaska Totems — status unmatched, held: site: tier S, never forced into a building footprint
- 79003758 Saxman Totem Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 82004902 Burkhart-Dibrell House — status unmatched, held: no defensible footprint: nearest named footprints are Ketchikan State Office Building (1589m2, 26.6m) and First Methodist (418m2, 30.3m); house-size candidates (86m2 at 34.8m, 230m2 at 50.3m) do not converge on the 3-story Queen Anne + east addition
- 82004903 Walker-Broderick House — status unmatched, held: no defensible footprint: nearest house-size footprint in same-release pool is 156m2 at 42.3m edge (beyond 25m assumptive threshold), with three other houses within 56m; matcher top-5 were all ~290m (score 0)
- 85001161 Ziegler House — status unmatched, held: no defensible footprint: nearest footprint 383m2 at 85.3m edge in same-release pool; matcher top-5 all ~290-300m (score 0); NRHP point generalized
- 87000645 Ketchikan Ranger House — status unmatched, held: no defensible footprint: nearest footprints 625m2/114m2 at 73/76m edge in same-release pool; matcher top-5 all 205m+ (score 0)
- 96000062 Stedman--Thomas Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
