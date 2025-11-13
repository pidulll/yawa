import http from 'k6/http';
import { sleep, check } from 'k6';

export const options = {
    vus: 1200,         // 1,200 students
    duration: '30s',   // all start within 30 seconds
};

export default function () {

    // ----------- LOGIN -------------
    const loginPayload = JSON.stringify({
        student_id: `student_${__VU}`,
        password: "password123"
    });

    const loginHeaders = { 'Content-Type': 'application/json' };

    let loginRes = http.post('http://localhost:5000/login', loginPayload, { headers: loginHeaders });

    check(loginRes, {
        "login successful": (r) => r.status === 200
    });

    sleep(1);


    // ----------- START EXAM -------------
    const examStartPayload = JSON.stringify({
        student_id: `student_${__VU}`,
        exam_id: "EXAM101"
    });

    let examRes = http.post('http://localhost:5000/start_exam', examStartPayload, { headers: loginHeaders });

    check(examRes, {
        "exam started": (r) => r.status === 200
    });

    sleep(1);


    // ----------- SUBMIT ANSWERS -------------
    const answersPayload = JSON.stringify({
        student_id: `student_${__VU}`,
        exam_id: "EXAM101",
        answers: {
            q1: "A",
            q2: "C",
            q3: "B"
        }
    });

    let submitRes = http.post('http://localhost:5000/submit', answersPayload, { headers: loginHeaders });

    check(submitRes, {
        "answers submitted": (r) => r.status === 200
    });

    sleep(1);
}
