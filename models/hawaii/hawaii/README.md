# Hawaii County, Hawaii — NRHP models

Code only in GitHub: `index.yaml` (NRHP ref → GERS census) + per-building
`<NRHP_REF>/sculpt.py` + `README.md`. Actual models/packages are in the
separate county archive `hawaii-hawaii-models.zip` (download/S3, not git).
Ship everything with quality noted; iterate up to 10 rounds while improving.

- Census entries: 79 · sculpt scripts: 27 · packages built: 27 · package failures: 0 · census refs without sculpt: 53
- Index counts: `{"entries": 79, "finished": 13, "held": 13, "queued": 0, "unmatched": 53, "publishableRefs": 13}`

| NRHP ref | Building | City | GERS | Status | Quality verdict | Score |
|---|---|---|---|---|---|---|
| [02000387](02000387/README.md) | Waiakea Mission Station--Hilo Station (Haili Congregational Church) | Hilo | `2cac87d8-0ec2-4bd8-b731-3a2898214b4f` | held | PASS | 3.6 |
| [05000541](05000541/README.md) | Waimea Elementary School (Building N) | Kamuela (Waimea) | `daf6944d-26f1-4ca2-a77a-7997edcbdb28` | finished | PASS | 3.5 |
| [09000845](09000845/README.md) | Pua Akala Cabin | Hilo (Hakalau NWR) | `236b8df9-fdbc-4085-9349-2d6110ff9625` | held | HELD | 2.9 |
| [100001413](100001413/README.md) | Honoka'a United Methodist Church | Honoka'a | `94de2938-d777-4ba6-8e1a-19416429786f` | finished | PASS | 3.5 |
| [100001415](100001415/README.md) | Teiji Yamatsuka Store | Honoka'a | `3c8eeefa-501b-4f19-88bc-ee73160498de` | finished | PASS | 3.5 |
| [100001916](100001916/README.md) | First Bank of Hilo, Ltd. | Honoka'a | `c174096f-366a-4207-9306-c0ae7941f4df` | held | PASS | 3.5 |
| [100001917](100001917/README.md) | International Longshore and Warehouse Union (ILWU) Jack Wayne Hall Building | Honoka'a | `f7008dd4-e945-4a48-a6ae-48ad70bba28a` | finished | PASS | 3.6 |
| [100001918](100001918/README.md) | Kotake, Kamekichi and Mika, Store Property | Honoka'a | `a0e8d2c8-a2a6-440d-921e-1386ae28a661` | held | HELD | 2.7 |
| [100002214](100002214/README.md) | M.S. Botelho Building and Garage | Honoka'a | `c174096f-366a-4207-9306-c0ae7941f4df` | held | PASS | 3.5 |
| [100004285](100004285/README.md) | Fujino, Matsujiro, Property | Honoka'a | `85db8210-4736-4a2e-b358-c844d26ff786` | finished | PASS | 3.5 |
| [100004873](100004873/README.md) | Awong Brothers Store | Honoka'a | `768a5894-65aa-4041-876e-571a419c613b` | held | HELD | 3.3 |
| [100006348](100006348/README.md) | Honoka'a Hongwanji Buddhist Mission | Honoka'a | `bbde5033-b3fb-4aa9-abc0-55a6357fca95` | held | HELD | 3.2 |
| [100006354](100006354/README.md) | Kojiro Yamato Store and Garage | Honoka'a | `d939cc55-9e6b-42e6-a03f-9f34fd911ebb` | finished | PASS | 3.7 |
| [100007882](100007882/README.md) | B. Ikeuchi & Sons, Inc. Property | Honoka'a | `0ddee238-8c9e-42a5-94b8-7f84f339c1b7` | finished | PASS | 3.5 |
| [100011893](100011893/README.md) | John J., Sr. and Rose Andrade Property | Honoka'a | `57fac888-ad89-4ed3-a26b-30678f3fe476` | held | HELD | 3.3 |
| [15000684](15000684/README.md) | Honokaa People's Theatre | Honokaa | `56a07b1b-c0a1-4440-9b6c-dbfaf81acd2a` | finished | PASS | 3.5 |
| [15000685](15000685/README.md) | Hotel Honokaa Club | Honokaa | `cb69da4a-c7c9-4f37-8975-3a908852dc35` | held | HELD | 3.3 |
| [16000543](16000543/README.md) | Seishiro Hasegawa Ltd. Store Building | Honoka'a | `0390e2ab-bc0d-4221-8e2b-d924a113026a` | held | HELD | 3.4 |
| [73000653](73000653/README.md) | Hulihee Palace | Kailua-Kona | `837b2e9e-fc91-4ff9-b95f-695265ae27b4` | finished | PASS | 3.5 |
| [78001012](78001012/README.md) | Lyman, Rev. D. B., House | Hilo | `20e7fc45-d4d6-4eef-9303-0ce948e5502a` | held | HELD | 3.3 |
| [78001015](78001015/README.md) | Mokuaikaua Church | Kailua-Kona | `ad104050-f736-45e9-9150-b497e3d58b47` | finished | PASS | 3.5 |
| [79000753](79000753/README.md) | St. Benedict's Catholic Church | Honaunau | `2134bde4-d330-4e96-805a-bb796555af5d` | finished | PASS | 3.6 |
| [79000754](79000754/README.md) | Kohala District Courthouse | Kapaau | `8dc0ad7f-4a63-4780-bf47-7c3aa321971d` | held | HELD | 3.4 |
| [91001087](91001087/README.md) | S. Hata Building | Hilo | `ebc9ae50-e424-4572-ae0b-959a71d7b9f3` | finished | PASS | 3.5 |
| [92001748](92001748/README.md) | Volcano Block Building | Hilo | `67cf8ab7-3ba1-4890-875e-e49ccac3598b` | finished | PASS | 3.8 |
| [94001621](94001621/README.md) | Uchida Coffee Farm | Kealakekua | `4cb9dbdc-e6eb-4615-8d8e-85de421cb0af` | held | HELD | 3.0 |
| [97000406](97000406/README.md) | A. J. Williamson House | Hilo | `3b6aa140-6396-4bde-9413-8fa870e77577` | held | HELD | 3.3 |

## Census refs without a sculpt script yet

- 03001311 Guard, Thomas, House — status unmatched, held: no defensible footprint: nearest candidate 299.9m from NRHP point, score 0; not forced
- 05000542 Holualoa 4 Archeological District (State Site No. 50-10-37-23.661) — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 06001120 Anna Ranch — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 07001173 Pu'ukohola Heiau — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000587 Hilina Pali Road — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 09000620 Mauna Loa Road — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100006349 Souza, John Dias, Property — status unmatched, held: held-unmatched: no nomination/description found; candidate house footprints indistinguishable (see README)
- 100007451 Honokaʻa Catholic Properties–Our Lady of Lourdes Catholic Church — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 100011796 Hāmākua Country Club — status unmatched, held: site: tier S, never forced into a building footprint
- 11000055 Hill, W.H., House — status unmatched, held: no defensible footprint: nearest candidate 280.3m from NRHP point, score 0; not forced
- 11000056 Moses, Edward H. and Claire, House — status unmatched, held: no defensible footprint: nearest candidate 290.9m from NRHP point, score 0; not forced
- 11000057 Henderson, Walter Irving and Jean, House — status unmatched, held: held-unmatched: queue point ~360m from Halaulani Pl address (datum-shift); rematch lead 7b9e2952 in README
- 11000058 Parker, James and Catherine, House — status unmatched, held: held-unmatched: queue point offset from Halaulani Pl; rematch leads in README
- 11000059 Lyman, Levi and Netti, House — status unmatched, held: no defensible footprint: nearest candidate 31.6m from NRHP point, score 8.4; not forced
- 11000060 Truslow, Herbert Austin, House — status unmatched, held: held-unmatched: queue point offset from Halaulani Pl; rematch lead 7acb41ca in README
- 15000756 Ferreira Building — status unmatched, held: held-unmatched: no queue candidate fits documented 106x35ft block; rematch lead 5e5429d9 in README
- 66000104 Pu'uhonua O Honaunau National Historical Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000105 Pu'ukohola Heiau National Historic Site — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 66000284 Mookini Heiau — status unmatched, held: structure: tier S, never forced into a building footprint
- 66000288 Kamakahonu, Residence Of King Kamehameha I — status unmatched, held: site: tier S, never forced into a building footprint
- 66000290 Keauhou Holua Slide — status unmatched, held: structure: tier S, never forced into a building footprint
- 73000651 Kealakekua Bay Historical District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 73000655 Ahole Holua Complex — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000290 Ainapo Trail — status unmatched, held: structure: tier S, never forced into a building footprint
- 74000291 Kilauea Crater — status unmatched, held: site: tier S, never forced into a building footprint
- 74000292 Whitney Seismograph Vault No. 29 — status unmatched, held: no defensible footprint: nearest candidate 21.5m from NRHP point, score 18.5; not forced
- 74000293 Old Volcano House No. 42 — status unmatched, held: no defensible footprint: nearest candidate 29.0m from NRHP point, score 11.0; not forced
- 74000294 Puna-Ka'u Historic District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 74000295 Wilkes Campsite — status unmatched, held: site: tier S, never forced into a building footprint
- 74000351 1790 Footprints — status unmatched, held: site: tier S, never forced into a building footprint
- 74000708 U.S. Post Office and Office Building — status unmatched, held: no defensible footprint: nearest candidate 169.2m from NRHP point, score 14.7; not forced
- 75000618 Imiola Church — status unmatched, held: no defensible footprint: nearest candidate 295.8m from NRHP point, score 0; not forced
- 78001011 Tong Wo Society Building — status unmatched, held: no defensible footprint: nearest candidate 237.3m from NRHP point, score 0; not forced
- 78001013 Shipman, W. H., House — status unmatched, held: no defensible footprint: nearest candidate 284.9m from NRHP point, score 0; not forced
- 78001014 Chee Ying Society — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001016 Bond District — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 78001017 Greenwell Store — status unmatched, held: no defensible footprint: nearest candidate 169.8m from NRHP point, score 18.3; not forced
- 78001018 Kamehameha III's Birthplace — status unmatched, held: object: tier S, never forced into a building footprint
- 78003148 Kaloko-Honokohau National Historical Park — status unmatched, held: district: census entry only, no single defensible building footprint forced; contributing buildings not individually matched this run
- 79000752 District Courthouse and Police Station — status unmatched, held: no defensible footprint: nearest candidate 293.8m from NRHP point, score 0; not forced
- 82000148 Kahikolu Church — status unmatched, held: no defensible footprint: nearest candidate 272.3m from NRHP point, score 0; not forced
- 86001616 Brown, Francis E. Ii, House — status unmatched, held: no candidate footprint within 300m of NRHP point
- 87000794 Hale Halawai O Holualoa — status unmatched, held: site: tier S, never forced into a building footprint
- 87001127 Ala Loa — status unmatched, held: site: tier S, never forced into a building footprint
- 92001552 Kalaoa Permanent House Site 10,205 — status unmatched, held: site: tier S, never forced into a building footprint
- 93000376 Palace Theater — status unmatched, held: no candidate footprint within 300m of NRHP point
- 93000426 Kamehameha Hall — status unmatched, held: no defensible footprint: nearest candidate 23.5m from NRHP point, score 16.5; not forced
- 93001557 Hind, James M., House — status unmatched, held: no defensible footprint: nearest candidate 85.1m from NRHP point, score 0; not forced
- 94000382 Daifukuji Soto Zen Mission — status unmatched, held: no defensible footprint: nearest candidate 253.6m from NRHP point, score 0; not forced
- 94000383 Hilo Masonic Lodge Hall--Bishop Trust Building — status unmatched, held: no defensible footprint: nearest candidate 73.9m from NRHP point, score 13.6; not forced
- 94001619 Ainahou Ranch — status unmatched, held: no defensible footprint: nearest candidate 260.3m from NRHP point, score 0; not forced
- 97000407 Star of the Sea Church--Kalapana Painted Church — status unmatched, held: no defensible footprint: nearest candidate 39.8m from NRHP point, score 16.3; not forced
- 99001356 Nanbu, A., Hotel--Holy's Bakery — status unmatched, held: no defensible footprint: nearest candidate 276.9m from NRHP point, score 0; not forced
