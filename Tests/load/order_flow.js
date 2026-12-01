// Tests/load/order_flow.js - LogisticsApp жүктемелік сценарийі (Supabase REST)
// Іске қосу: k6 run -e SUPABASE_URL=https://<ref>.supabase.co -e SUPABASE_ANON_KEY=<anon> -e TEST_JWT=<тест пайдаланушы JWT> Tests/load/order_flow.js
// STAGING Supabase жобасында ғана қолданыңыз; нақты кілттерді репозиторийге жазбаңыз.
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  stages: [
    { duration: '30s', target: 30 },  // 30 секундта 30 VU-ға дейін өсу (Ramp-up)
    { duration: '2m',   target: 30 },  // 2 минут бойы 30 VU деңгейін ұстап тұру (Hold)
    { duration: '30s', target: 0 },   // 30 секундта нөлге түсіру (Ramp-down)
  ],
  thresholds: {
    // НФТ-01 талабы: p95 жауап уақыты 1000 мс-тен төмен болуы шарт
    http_req_duration: ['p(95)<1000'],
    // Сәтсіз сұраныстардың үлесі 1%-дан аспауы тиіс
    http_req_failed: ['rate<0.01'],
  },
};

export default function () {
  const url = `${__ENV.SUPABASE_URL}/rest/v1/freight_requests?select=id,status&limit=20`;
  const params = {
    headers: {
      'Content-Type': 'application/json',
      'apikey': __ENV.SUPABASE_ANON_KEY,
      'Authorization': `Bearer ${__ENV.TEST_JWT}`,
    },
  };

  const res = http.get(url, params);
  check(res, {
    'HTTP мәртебесі 200 OK': (r) => r.status === 200,
    'Жауап уақыты < 500 мс': (r) => r.timings.duration < 500,
  });

  sleep(1);
}
