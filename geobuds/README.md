# GeoBuds · The world in your pocket
A free, responsive static PWA with worldwide geography, populations, languages, district/locality hierarchy, map, quizzes, and saved places. No login, ads, or paid API. HTTPS is required for installation and offline caching. Open the site online first; use Save country offline before a trip, because 5 million settlement records are stored in compressed regional packs and fetched as needed.
 
## Coverage
- GeoNames global daily data dump (CC BY 4.0), retrieved 2026-12-23 UTC: 252 country-code records, 3,803 first-level subdivisions, 47,802 second-level divisions, 5,235,435 populated-place records. Adapted: names, codes, geographic coordinates, population when available; records grouped into first-level subdivision packs. Unknown or zero population is displayed as not reported. Gazetteer coverage is not an exhaustive legal census of every settlement.
- World Bank WDI SP.POP.TOTL, 2024 population estimate for the world and countries with data; GeoNames fallback explicitly labeled. State/locality GeoNames population reference year is not provided; never treat this as a current verified census figure.
- 195 countries is the UN convention: 193 member states and two observers; the atlas includes territories separately.
- Glottolog 5.4 (Hammarström, Forkel, Haspelmath and Bank, 2026), CLDF adaptation CC BY 4.0: 7,685 records in Spoken_L1_Language, country associations, not a census or count of current speakers. Some languages no longer have speakers.
- Natural Earth 110m public-domain map; simplified coordinates, not a declaration on sovereignty.

Original sources: https://www.geonames.org/export/ · https://data.worldbank.org/indicator/SP.POP.TOTL · https://research.un.org/en/unmembers/ · https://github.com/glottolog/glottolog-cldf · https://www.naturalearthdata.com/about/terms-of-use/

## Development
Source files: index.html, app.js, style.css, service worker, manifest, icons, and data packs. No build step: serve over HTTPS or localhost. Local data generation script retained separately; the published data is adapted from sources named above.

## 1.1 — civic knowledge and education
The upgrade adds original 92 English/Hindi/Hinglish learning lessons, 25 trilingual quiz questions, interactive solar-system and depth illustrations, persistent preferred language and progress, public government reference listings, and country development indicators. All new data is locally accessible after the updated PWA shell has cached. Existing 1.0 place-data cache and local bookmarks are preserved.

- CIA World Leaders public directory: dated country office listings; individual current offices are not independently verified. US cabinet comes from the White House, and the Indian Union ministry list is a July 2026 PMO snapshot.
- Digital Sansad: public office names, parties, constituencies or states and listed status. No private contact details. The 31 state/UT assembly directories are PRS Legislative Research assembly-term roster facts, not verified current sitting lists: https://prsindia.org/mlatrack.
- India state/UT leadership and additional regional reference records are adapted facts from the linked Wikipedia lists (CC BY-SA; source links per row) and Wikidata (CC0). Specific state government references are linked where independently checked; other community records are explicitly labeled.
- Public compensation: individually linked statutory or officially published references, with amounts, units, period, and limits. No inferred private income. 
- Inter-Parliamentary Union: **Parline chamber and remuneration data, December 2026**. Separate data adaptation from https://api.data.ipu.org/v1/chambers, CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Free non-commercial educational access only for this dataset. IPU did not create this adaptation and disclaims responsibility for its content or accuracy. The original source remains authoritative. Reusers and sublicensees must retain the acknowledgement and https://www.ipu.org/terms-use. Reported periods can be historical and are never represented as verified current pay.
- World Bank WDI: 18 country indicators, dated observations from 2015–2025 with the latest available observation presented; each indicator links to its source. Compare only a shared year. 

## GeoBuds 1.2 — Academy and Map Studio (2026-12-24)

A substantive expansion, not a claim that the entire roadmap is finished:
- The complete 500-item user-approved roadmap is preserved verbatim as 50 modules in `data/roadmap.json`. The Coverage page conservatively links implemented/partial capabilities; remaining items stay open.
- 159 original short trilingual lessons (92 prior + 67 new) across 36 knowledge modules; 5 new subject categories supplement the existing ones. Original lesson IDs remain unchanged.
- Map Studio: 242 Natural Earth 1:50m reference features, with layers for continent, dated catalog population, approximate density, and 40 selected water features; zoom, pan, country selection and capital markers where present. Natural Earth is public domain. `geo-extra.gz` also carries 252 GeoNames country metadata rows and their recorded IANA zone IDs. The full place atlas and existing place packs remain unchanged.
- Shared-state capital correction: Chandigarh is the common capital of Punjab and Haryana and is a separate UT; source https://chandigarh.gov.in/about-us, checked 2026-12-24. Both states link to the same UT.
- The place-detail map CTA opens Google Maps using GeoNames coordinates and Google's API-key-free Maps URL, not external OpenStreetMap. Network and device app availability still matter: https://developers.google.com/maps/documentation/urls/get-started.
- World Bank: 33 indicators, 86,234 dated observations for available 2010–2025 data (existing series retained). Some series overlap with 1.1 and were expanded. No values fabricated for missing observations. See each indicator's original source URL and reference year.
- Periodic table of 118 named elements (IUPAC); math, astronomy, seasons, Earth layers and human-body teaching diagrams; history timeline examples; clocks use device IANA timezone support. Simulations are illustrative.
- Practice rounds, flag/capital/map/planet/concept challenges, deterministic daily round, flashcard review scheduling, local XP, saved lessons, learner settings, and JSON backups. Backups do not include offline geographic packs. Browser speech is optional and may require internet; no paid API or accounts.
- `build_academy.py PATH_TO_INPUTS` rebuilds the added curriculum and compressed geographic extension using `academy-source.tsv` plus GeoNames countryInfo/timeZones and Natural Earth source GeoJSON (filenames recorded in script). `refresh-indicators.py` downloads additional World Bank series into the versioned compressed data file without changing prior place packs. References are not a blanket claim that every field has been independently validated.
- 1.2 uses a new shell cache and preserves `geobuds-data-v1.0.0` downloaded places. Mobile and desktop browser verification does not imply testing on a physical phone.

Known gaps: exhaustive local, regional and political data; certified current representation/pay for all jurisdictions; deeper chapter material and multilingual proper-name coverage; more detailed GIS layers, full globe and adaptive learning; source refresh automation and per-pack removal remain roadmap items rather than shipped claims.

## GeoBuds 1.3 — India explorer and trilingual capital questions (2026-12-24)

- 36 modern region reference records (28 states and 8 UTs) with a government-published baseline and links for special capital arrangements. Keep GeoNames IDs unchanged. Port Blair alias resolves to Sri Vijaya Puram; Panjim to Panaji; Chandigarh cross-links remain intact. Ladakh’s Leh and Kargil are identified as joint capitals by the official UT heli service; Keralam's name change is sourced to the MHA's 2026 Act. Do not infer that geographic seat records are a complete legal capital list.
- 37 C-16 language geographies (India, 35 historical first-level units, and one combined UT derived from the two historical figures), 3,285 aggregate language-group rows. Counts reconcile to 1,210,854,977 for 2011. Historical Andhra Pradesh/Jammu & Kashmir boundaries are explicitly disclosed. The regional chart uses *mother-tongue group* counts, not official languages or live population figures. Provider: Office of the Registrar General & Census Commissioner, India. [C-16 data](https://censusindia.gov.in/nada/index.php/catalog/10191) and [NDSAP open catalog](https://ap.data.gov.in/catalog/population-mother-tongue-census-2011-india-and-states), [GODL](https://data.gov.in/Godl).
- Build: run `python build_india.py DDW-C16-STMT-MDDS-0000.XLSX`, then `python extend_india_lessons.py` (requires openpyxl). No raw workbook is distributed; aggregate data derived from released public figures. Use build_academy.py before these scripts if rebuilding the entire Academy data. India profile lessons 160–195 preserve all previous IDs.
- Natural-language search preserves Devanagari vowel marks and uses anchored questions. The map link still uses Google Maps. The full 500-item roadmap distinguishes Open, Partial and Verified rather than inflating the count.
- Shell v1.3 updates independently of the stable download cache. Existing place data and learning history are preserved.
