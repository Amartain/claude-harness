# Step 01: Fetch and show today's weather

## Brief (owner, up to 15 lines)

**Why.** The smallest useful thing: open the page, see now + the next 12 hours.
**You'll see.** One card with the current temperature and an icon, then 12 hourly rows. Works at 390 px.
**You decided.** Open-Meteo, no key. One city. Phone first.
**Assumed (comment on any).** City hard-coded for now (Lisbon). Icons from the system emoji set, no icon font.
**Out of scope.** Charts (step 2), a second city (step 4), settings (never, see decisions).
**Estimate.** ~85 min calibrated (180 nominal).

## Build sheet (Sonnet)

### ☑ 0 · Scaffold · ~30 nominal (tooling)
Touch  `package.json`, `src/main.ts`, `vite.config.ts`
Done   ☑ check

### ☑ 1 · Fetch + cache · ~60 nominal (app)
Rule   `getForecast(lat, lon, now) -> Forecast`, cached 30 min
Test   `forecast.test.ts`: cache hit within 30 min, refetch after; API error → last good data + a warning
Done   ☑ tests ☑ check

### ☑ 2 · Today card + hourly rows · ~90 nominal (ui)
Touch  `src/Today.tsx`, `src/Hourly.tsx`
Done   ☑ tests ☑ visual check (390/1440, both themes) ☑ check

## Verification

`npm run dev`, open at 390 px: current temperature, 12 rows, no horizontal scroll.

## As built

| Card | Nominal | Actual |
|---|---|---|
| 0 | 30 | 35 |
| 1 | 60 | 20 |
| 2 | 90 | 25 |
| **Total** | **180** | **80** |

**Surprised.** The UI card took a quarter of its nominal time; the 390 px label overlap took most of it, and only
the visual check caught it (tests were green). Lesson → `learnings.md`.
