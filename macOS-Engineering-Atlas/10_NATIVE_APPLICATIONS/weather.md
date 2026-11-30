# `app.weather` — Weather

**السلوك الموثّق / Documented scope.** يعرض الطقس للموقع الحالي ومدن أخرى. / Shows conditions for local and other places.

**اختبار قبول غير منفّذ / Planned acceptance fixture.** قارن مدينة ثابتة مع الموقع الحالي عند عدم إتاحة الموقع. / Compare a fixed city with current-location behavior when unavailable.

**حدود السجل / Limits.** جرد الشاشات والإعدادات والنسخة المثبتة وسلوك الحالات الطرفية على `26B131` معلّق. / Screen, settings, installed-version and edge-case inventory on `26B131` remains pending.

**الأدلة / Evidence:** `app.feature.weather`. [سجل الأدلة / Registry](../SOURCES.json).

## L08af — Operational contracts (partial)

- `weather.l08af-forecast`: Weather shows hourly and ten-day forecasts and measurements including air quality, wind and UV.
- `weather.l08af-layers`: Map overlays include temperature, precipitation, air quality and wind; precipitation forecast range is region-dependent.
- `weather.l08af-map-controls`: Map navigation supports panning, zooming, location pins, adding locations and opening a selected location in Maps.
- `weather.l08af-alert-gates`: System-level notification permission precedes per-location alert preferences; severe-weather and next-hour precipitation availability vary by region.
- `weather.l08af-permission`: Weather requests location permission on first launch; global and per-app location permissions control access.
- `weather.l08af-menu-priority`: The menu bar status uses the first location in the Weather app list.
- `weather.l08af-location-sync`: Saved locations can be reordered and removed, with list updates across devices using the same Apple Account.
- `weather.l08af-home-work`: Home and Work search results require Weather location access.

Independent Linux design: Separate saved location IDs from live geolocation permission, provider observation time, fetch time, forecasts and alerts. Show stale/unavailable data explicitly and never silently substitute precise location. Per-location alert preferences must respect OS permission and provider availability. Preserve user ordering independently of fetch success; menu-bar rendering projects the first location.

Research 2026-11-30: Apple indexed guide bodies as recorded in SOURCES.json. No direct page fetch or empirical measurement for this batch; first-party evidence only. See [reference fixtures](../25_TEST_SCENARIOS/utility-apps-l08af.md). Remaining gaps: Provider schema, refresh cadence, stale/offline behavior, regional coverage, alert deduplication, localization, map tile caching, sync conflict handling and accessibility.
