import http from 'k6/http';
import { check, sleep } from 'k6';
import { Rate } from 'k6/metrics';

// Custom metric to track failed login rate
const loginFailureRate = new Rate('failed_logins');

// Test configuration
export const options = {
    stages: [
        { duration: '30s', target: 100 },  // Ramp up to 100 users
        { duration: '1m', target: 100 },   // Stay at 100 users
        { duration: '30s', target: 500 },  // Ramp up to 500 users
        { duration: '2m', target: 500 },   // Stay at 500 users (peak load)
        { duration: '30s', target: 100 },  // Ramp down to 100 users
        { duration: '30s', target: 0 },    // Ramp down to 0 users
    ],
    thresholds: {
        'failed_logins': ['rate<0.1'], // Less than 10% failed logins
        'http_req_duration': ['p(95)<2000'], // 95% of requests < 2s
    },
};

// Test user credentials (mix of valid and invalid)
const credentials = [
    { username: 'user1', password: 'pass123', valid: true },
    { username: 'user2', password: 'pass456', valid: true },
    { username: 'user3', password: 'pass789', valid: true },
    { username: 'admin', password: 'admin123', valid: true },
    { username: 'user1', password: 'wrongpass', valid: false },
    { username: 'user2', password: 'incorrect', valid: false },
    { username: 'nonexistent', password: 'anypass', valid: false },
    { username: 'user3', password: 'invalid', valid: false },
    { username: 'admin', password: 'wrongadmin', valid: false },
    { username: 'testuser', password: 'testpass', valid: false }
];

export default function () {
    const baseUrl = 'http://127.0.0.1:5001';
    
    // Select random credentials
    const credIndex = Math.floor(Math.random() * credentials.length);
    const cred = credentials[credIndex];
    
    // Login request
    const loginPayload = JSON.stringify({
        username: cred.username,
        password: cred.password
    });
    
    const loginParams = {
        headers: {
            'Content-Type': 'application/json',
        },
    };
    
    const loginResponse = http.post(`${baseUrl}/login`, loginPayload, loginParams);
    
    // Check if login was successful
    const loginSuccess = check(loginResponse, {
        'login status is 200 or 401': (r) => r.status === 200 || r.status === 401,
        'response has success field': (r) => JSON.parse(r.body).hasOwnProperty('success')
    });
    
    if (loginSuccess) {
        const responseBody = JSON.parse(loginResponse.body);
        const isActuallySuccessful = responseBody.success === true;
        
        // Track failed logins
        loginFailureRate.add(!isActuallySuccessful);
        
        // If login was successful, make additional requests
        if (isActuallySuccessful) {
            // Get account balance
            const balanceResponse = http.get(`${baseUrl}/account/balance`);
            
            check(balanceResponse, {
                'balance status is 200': (r) => r.status === 200,
                'balance response has balance field': (r) => JSON.parse(r.body).hasOwnProperty('balance')
            });
            
            // Logout
            const logoutResponse = http.post(`${baseUrl}/logout`);
            
            check(logoutResponse, {
                'logout status is 200': (r) => r.status === 200
            });
        }
    } else {
        loginFailureRate.add(true);
    }
    
    // Add some think time between iterations
    sleep(1);
}