document.addEventListener('DOMContentLoaded', () => {
    checkAuth();
    
    const logoutBtn = document.getElementById('logout-btn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', (e) => {
            e.preventDefault();
            logout();
        });
    }
});

function checkAuth() {
    const token = localStorage.getItem('access_token');
    const authLinks = document.getElementById('auth-links');
    const userLinks = document.getElementById('user-links');
    const usernameDisplay = document.getElementById('username-display');

    if (token) {
        fetch('/api/v1/auth/me', {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        })
        .then(response => {
            if (response.ok) {
                return response.json();
            } else {
                throw new Error('Not authenticated');
            }
        })
        .then(async data => {
            if (authLinks) authLinks.style.display = 'none';
            if (userLinks) userLinks.style.display = 'inline';
            if (usernameDisplay) usernameDisplay.textContent = data.username;
            
            // Fetch full user profile to get ID
            try {
                const userResponse = await fetch(`/api/v1/users/username/${data.username}/`, {
                    headers: { 'Authorization': `Bearer ${token}` }
                });
                if (userResponse.ok) {
                    const userData = await userResponse.json();
                    localStorage.setItem('user_id', userData.id);
                }
            } catch (e) {
                console.error('Failed to fetch user ID', e);
            }
        })
        .catch(() => {
            logout(); // Clear invalid token
        });
    } else {
        if (authLinks) authLinks.style.display = 'inline';
        if (userLinks) userLinks.style.display = 'none';
    }
}

function logout() {
    localStorage.removeItem('access_token');
    window.location.href = 'login.html';
}

async function apiRequest(url, method = 'GET', body = null, auth = true) {
    const headers = {
        'Content-Type': 'application/json'
    };
    
    if (auth) {
        const token = localStorage.getItem('access_token');
        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }
    }

    const options = {
        method,
        headers
    };

    if (body) {
        options.body = JSON.stringify(body);
    }

    const response = await fetch(url, options);
    if (response.status === 401 && auth) {
        logout();
        return null;
    }
    return response;
}
