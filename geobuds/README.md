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
