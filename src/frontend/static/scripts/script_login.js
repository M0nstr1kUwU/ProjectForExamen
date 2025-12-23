document.getElementById('login-form').addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(e.target);

            try {
                const response = await fetch('/api/v1/auth/login', {
                    method: 'POST',
                    body: formData
                });

                if (response.ok) {
                    const data = await response.json();
                    localStorage.setItem('access_token', data.access_token);
                    window.location.href = 'profile.html';
                } else {
                    const err = await response.json();
                    document.getElementById('login-error').textContent = 'Ошибка входа: ' + (err.detail || 'Неверные данные');
                }
            } catch (error) {
                document.getElementById('login-error').textContent = 'Ошибка сети';
            }
        });