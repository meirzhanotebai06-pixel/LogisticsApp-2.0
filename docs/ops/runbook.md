# RB-01: Supabase негізгі API / дерекқор қосылымдары жауап бермейді (HTTP 500/502/504)

Қайнар көз: [ЗС 11, 4-бөлім](../practical-works/lab-11-testing-uat-postmortem-runbook.docx). Триггерлер: Uptime Kuma 'Endpoint DOWN', 'connection limit exceeded' қателері, HTTP 504 өсуі.

Айнымалылар: `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_DB_URL` (Dashboard → Project Settings → Database → Connection string). Мәндерді репозиторийге жазбаңыз.

## Қадамдар

### 1. Диагностика - Supabase жобасы мен API күйін тексеру

```bash
curl -s -o /dev/null -w "%{http_code}" "$SUPABASE_URL/rest/v1/" -H "apikey: $SUPABASE_ANON_KEY"
```

Күтілетін нәтиже: HTTP 200; status.supabase.com-да жоба аймағында ақау жоқ

### 2. Диагностика - Қателер логын оқу

Supabase Dashboard → Logs → Postgres Logs / API Logs (сүзгі: ERROR)

Күтілетін нәтиже: Қатенің түпкі себебін (connection limit немесе Deadlock) дәл анықтау

### 3. Диагностика - База қосылымдарын тексеру

```bash
psql "$SUPABASE_DB_URL" -c "SELECT count(*), state FROM pg_stat_activity GROUP BY state;"
```

Күтілетін нәтиже: Белсенді қосылымдар саны жоба лимитіне (Dashboard → Database → Connection pooling) жақындағанын растау

### 4. Қалпына келтіру - Кептелген бос қосылымдарды үзу

```bash
psql "$SUPABASE_DB_URL" -c "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE state = 'idle' AND state_change < now() - interval '5 minutes' AND pid <> pg_backend_pid();"
```

Күтілетін нәтиже: Бос тұрған кептелістер жойылып, пул босайды

### 5. Қалпына келтіру - Қосылым пулын қайта іске қосу

Supabase Dashboard → Project Settings → Database (пул баптаулары); қажет болса Restart project

Күтілетін нәтиже: Қызмет 1–2 минут ішінде қайта көтеріледі

### 6. Верификация - Healthcheck тексеру

```bash
curl -f -s -o /dev/null -w "%{http_code}" "$SUPABASE_URL/rest/v1/" -H "apikey: $SUPABASE_ANON_KEY"
```

Күтілетін нәтиже: HTTP 200; қолданбада рейстер тізімі ашылады

## Эскалация

| Деңгей | Рөл | Уақыт шегі |
|---|---|---|
| 1-деңгей (L1) | On-call DevOps | Дабыл түскеннен кейін 0 – 15 минут аралығы |
| 2-деңгей (L2) | Tech Lead | 15 минут ішінде L1 нәтиже бермеген жағдайда |
| 3-деңгей (L3) | Release Manager / PM | 30 минуттан асқанда (Rollback шешімі және клиенттік коммуникация) |

Жауапты адамдардың аты-жөні мен байланыс деректері (телефон, Telegram) репозиторийге қойылмады - олар есепте (ЗС 11, 7-кесте).
