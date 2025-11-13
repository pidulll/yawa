import http from 'k6/http';
import { check, sleep } from 'k6';

export let options = {
  vus: 1000,           // Number of concurrent virtual users
  duration: '5m',      // Total test duration
  thresholds: {
    http_req_duration: ['p(95)<500'], // 95% of requests should be below 500ms
  },
};

const BASE_URL = 'http://localhost:5000';

export default function () {
  // Step 1: Search flights
  let searchPayload = JSON.stringify({
    origin: 'JFK',
    destination: 'LAX',
    departure_date: '2025-10-01',
    return_date: '2025-10-10',
    passengers: 1,
  });

  let searchParams = {
    headers: { 'Content-Type': 'application/json' },
  };

  let searchRes = http.post(`${BASE_URL}/api/search-flights`, searchPayload, searchParams);

  check(searchRes, {
    'search flights status is 200': (r) => r.status === 200,
    'search flights has flights': (r) => {
      let body = r.json();
      return body.flights && body.flights.length > 0;
    },
  });

  if (searchRes.status !== 200) {
    // If search fails, skip booking
    return;
  }

  let flights = searchRes.json('flights');
  let flightToBook = flights[0]; // Pick the first flight

  // Step 2: Book flight
  let bookPayload = JSON.stringify({
    flight_id: flightToBook.id,
    passenger_info: {
      name: `Test User ${__VU}`,
      email: `user${__VU}@example.com`,
    },
    payment_info: {
      card_number: '4111111111111111',
      expiry: '12/25',
      cvv: '123',
    },
  });

  let bookRes = http.post(`${BASE_URL}/api/book-flight`, bookPayload, searchParams);

  check(bookRes, {
    'book flight status is 200': (r) => r.status === 200,
    'booking confirmed': (r) => r.json('status') === 'confirmed',
  });

  // Simulate user think time between iterations
  sleep(Math.random() * 3 + 1); // Sleep 1-4 seconds
}
