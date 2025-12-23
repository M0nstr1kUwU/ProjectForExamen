document.addEventListener('DOMContentLoaded', () => {
    const btnFront = document.getElementById('btn-front');
    const btnBack = document.getElementById('btn-back');
    const fileInput = document.getElementById('file-upload');
    const printImage = document.getElementById('print-image');
    const orderBtn = document.getElementById('order-btn');
    const orderMsg = document.getElementById('order-msg');
    const hoodieBg = document.getElementById('hoodie-bg');
    
    let currentSide = 'front';
    let frontData = { filename: null, url: null };
    let backData = { filename: null, url: null };

    if (btnFront && btnBack) {
        btnFront.addEventListener('click', () => {
            currentSide = 'front';
            btnFront.classList.add('active');
            btnBack.classList.remove('active');
            if (hoodieBg) {
                hoodieBg.classList.remove('hoodie-back');
                hoodieBg.classList.add('hoodie-front');
            }
            updatePreview();
        });

        btnBack.addEventListener('click', () => {
            currentSide = 'back';
            btnBack.classList.add('active');
            btnFront.classList.remove('active');
            if (hoodieBg) {
                hoodieBg.classList.remove('hoodie-front');
                hoodieBg.classList.add('hoodie-back');
            }
            updatePreview();
        });
    }

    if (fileInput) {
        fileInput.addEventListener('change', async (e) => {
            const file = e.target.files[0];
            if (!file) return;

            const token = localStorage.getItem('access_token');
            if (!token) {
                if (orderMsg) {
                    orderMsg.textContent = 'Пожалуйста, войдите в систему';
                    orderMsg.style.color = 'red';
                }
                setTimeout(() => window.location.href = 'login.html', 1500);
                return;
            }

            if (orderMsg) {
                orderMsg.textContent = 'Загрузка...';
                orderMsg.style.color = '#e0e0e0';
            }
            
            const formData = new FormData();
            formData.append('photo', file);
            
            try {
                const res = await fetch('/api/v1/files/upload-photo', {
                    method: 'POST',
                    headers: {
                        'Authorization': `Bearer ${token}`
                    },
                    body: formData
                });
                
                if (res.ok) {
                    const data = await res.json();
                    const previewUrl = URL.createObjectURL(file);
                    
                    if (currentSide === 'front') {
                        frontData = { filename: data.stored_filename, url: previewUrl };
                    } else {
                        backData = { filename: data.stored_filename, url: previewUrl };
                    }
                    updatePreview();
                    if (orderMsg) {
                        orderMsg.textContent = 'Изображение загружено';
                        orderMsg.style.color = '#4caf50'; // Green
                    }
                } else {
                    console.error('Upload failed:', res.status, res.statusText);
                    const errData = await res.json().catch(() => ({}));
                    if (orderMsg) {
                        orderMsg.textContent = 'Ошибка загрузки: ' + (errData.detail || 'Неизвестная ошибка');
                        orderMsg.style.color = 'red';
                    }
                }
            } catch (err) {
                console.error('Network error during upload:', err);
                if (orderMsg) {
                    orderMsg.textContent = 'Ошибка сети при загрузке';
                    orderMsg.style.color = 'red';
                }
            }
        });
    }

    function updatePreview() {
        if (!printImage) return;
        
        const data = currentSide === 'front' ? frontData : backData;
        if (data.url) {
            printImage.src = data.url;
            printImage.style.display = 'block';
        } else {
            printImage.src = '';
            printImage.style.display = 'none';
        }
    }

    if (orderBtn) {
        orderBtn.addEventListener('click', async () => {
            let userId = localStorage.getItem('user_id');
            const token = localStorage.getItem('access_token');

            if (!token) {
                alert('Пожалуйста, войдите в систему');
                window.location.href = 'login.html';
                return;
            }

            if (!userId) {
                if (orderMsg) orderMsg.textContent = 'Получение данных пользователя...';
                try {
                    const meRes = await fetch('/api/v1/auth/me', { headers: { 'Authorization': `Bearer ${token}` } });
                    if (!meRes.ok) throw new Error('Auth failed');
                    const meData = await meRes.json();
                    
                    const userRes = await fetch(`/api/v1/users/username/${meData.username}/`, { headers: { 'Authorization': `Bearer ${token}` } });
                    if (!userRes.ok) throw new Error('User fetch failed');
                    const userData = await userRes.json();
                    
                    userId = userData.id;
                    localStorage.setItem('user_id', userId);
                } catch (e) {
                    console.error(e);
                    if (orderMsg) {
                        orderMsg.textContent = 'Ошибка авторизации. Перезайдите.';
                        orderMsg.style.color = 'red';
                    }
                    return;
                }
            }

            if (!frontData.filename && !backData.filename) {
                if (orderMsg) {
                    orderMsg.textContent = 'Добавьте принт хотя бы на одну сторону';
                    orderMsg.style.color = 'orange';
                }
                return;
            }

            if (orderMsg) {
                orderMsg.textContent = 'Оформление заказа...';
                orderMsg.style.color = '#e0e0e0';
            }

            const body = {
                user_id: parseInt(userId),
                front_side_url: frontData.filename || '',
                back_side_url: backData.filename || '',
                status: 'in_queue',
                delivery_time: new Date(Date.now() + 7 * 24 * 60 * 60 * 1000).toISOString(),
                price: 2500.00
            };

            try {
                let res;
                res = await fetch('/api/v1/requests/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'Authorization': `Bearer ${token}`
                    },
                    body: JSON.stringify(body)
                });

                if (res && res.ok) {
                    if (orderMsg) {
                        orderMsg.textContent = 'Заказ успешно создан!';
                        orderMsg.style.color = '#4caf50';
                    }
                    setTimeout(() => {
                        window.location.href = 'profile.html';
                    }, 1500);
                } else {
                    console.error('Order failed:', res ? res.status : 'No response');
                    const errData = await res.json().catch(() => ({}));
                    if (orderMsg) {
                        orderMsg.textContent = 'Ошибка: ' + (errData.detail || 'Не удалось создать заказ');
                        orderMsg.style.color = 'red';
                    }
                }
            } catch (e) {
                console.error(e);
                if (orderMsg) {
                    orderMsg.textContent = 'Ошибка сети при заказе';
                    orderMsg.style.color = 'red';
                }
            }
        });
    }
});