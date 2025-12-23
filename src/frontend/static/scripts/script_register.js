document.getElementById('register-form').addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(e.target);
            const data = Object.fromEntries(formData.entries());

            try {
                const response = await fetch('/api/v1/auth/register', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify(data)
                });

                if (response.ok) {
                    alert('Регистрация успешна! Теперь войдите.');
                    window.location.href = 'login.html';
                } else {
                    const err = await response.json();
                    document.getElementById('register-error').textContent = 'Ошибка регистрации: ' + (err.detail || 'Проверьте данные');
                }
            } catch (error) {
                document.getElementById('register-error').textContent = 'Ошибка сети';
            }
        });