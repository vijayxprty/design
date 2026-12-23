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
