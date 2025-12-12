const backendURL = 'http://localhost:8000'; // Docker: could be 'http://backend:8000' if using Docker network

// -------- REGISTER --------
const registerForm = document.getElementById('registerForm');
if (registerForm) {
    registerForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;

        try {
            const res = await fetch(`${backendURL}/register`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, password })
            });
            const data = await res.json();
            if (res.ok) {
                alert('Registration successful! You can now login.');
                window.location.href = 'login.html';
            } else {
                alert(data.detail || 'Registration failed');
            }
        } catch (err) {
            alert('Backend connection error');
        }
    });
}

// -------- LOGIN --------
const loginForm = document.getElementById('loginForm');
if (loginForm) {
    loginForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;

        try {
            const res = await fetch(`${backendURL}/login`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, password })
            });
            const data = await res.json();
            if (res.ok) {
                localStorage.setItem('token', data.access_token);
                window.location.href = 'analyze.html';
            } else {
                alert(data.detail || 'Login failed');
            }
        } catch (err) {
            alert('Backend connection error');
        }
    });
}

// -------- ANALYZE --------
const analyzeForm = document.getElementById('analyzeForm');
if (analyzeForm) {
    analyzeForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const text = document.getElementById('text').value;
        const token = localStorage.getItem('token');

        if (!token) {
            alert('You must login first');
            window.location.href = 'login.html';
            return;
        }

        try {
            const res = await fetch(`${backendURL}/analyse`, {
                method: 'POST',
                headers: { 
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                },
                body: JSON.stringify({ text })
            });
            const data = await res.json();
            if (res.ok) {
                document.getElementById('result').innerHTML = `
                    <p><strong>Category:</strong> ${data.category}</p>
                    <p><strong>Score:</strong> ${data.score}</p>
                    <p><strong>Summary:</strong> ${data.summary}</p>
                    <p><strong>Tone:</strong> ${data.tone}</p>
                `;
            } else {
                alert(data.detail || 'Analysis failed');
            }
        } catch (err) {
            alert('Backend connection error');
        }
    });
}

// -------- LOGOUT --------
const logoutBtn = document.getElementById('logoutBtn');
if (logoutBtn) {
    logoutBtn.addEventListener('click', () => {
        localStorage.removeItem('token');
        window.location.href = 'login.html';
    });
}
