document.addEventListener('DOMContentLoaded', async () => {
    const token = localStorage.getItem('access_token');
    if (!token) {
        window.location.href = 'login.html';
        return;
    }

    const ordersHeader = document.querySelector('.orders-section h3');
    if (ordersHeader) {
        const refreshBtn = document.createElement('button');
        refreshBtn.textContent = 'Обновить';
        refreshBtn.className = 'submit-btn';
        refreshBtn.style.padding = '5px 15px';
        refreshBtn.style.fontSize = '0.8rem';
        refreshBtn.style.marginLeft = '15px';
        refreshBtn.onclick = loadData;
        ordersHeader.appendChild(refreshBtn);
    }

    loadData();
});

async function loadData() {
    const token = localStorage.getItem('access_token');
    const ordersList = document.getElementById('orders-list');
    
    if (!ordersList) return;

    ordersList.innerHTML = '<p>Загрузка данных...</p>';

    try {
        const meRes = await fetch('/api/v1/auth/me', {
            headers: { 'Authorization': `Bearer ${token}` }
        });

        if (!meRes.ok) throw new Error('Auth failed');
        const meData = await meRes.json();

        const usernameEl = document.getElementById('profile-username');
        const emailEl = document.getElementById('profile-email');
        if (usernameEl) usernameEl.textContent = meData.username;
        if (emailEl) emailEl.textContent = meData.email;

        let userId = localStorage.getItem('user_id');
        
        const userRes = await fetch(`/api/v1/users/username/${meData.username}/`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        if (userRes.ok) {
            const userData = await userRes.json();
            userId = userData.id;
            localStorage.setItem('user_id', userId);
        }

        if (!userId) throw new Error('User ID not found');

        const reqRes = await fetch('/api/v1/requests/', {
            headers: { 'Authorization': `Bearer ${token}` }
        });

        if (!reqRes.ok) throw new Error('Requests fetch failed');
        const allRequests = await reqRes.json();

        const myRequests = allRequests.filter(req => req.user_id == userId);

        renderOrders(myRequests);

    } catch (e) {
        console.error(e);
        ordersList.innerHTML = `<p style="color:red">Ошибка: ${e.message}</p>`;
        if (e.message === 'Auth failed') {
            setTimeout(() => window.location.href = 'login.html', 2000);
        }
    }
}

function renderOrders(orders) {
    const container = document.getElementById('orders-list');
    if (!container) return;

    if (orders.length === 0) {
        container.innerHTML = '<p>У вас пока нет заказов.</p>';
        return;
    }

    orders.sort((a, b) => b.id - a.id);

    container.innerHTML = orders.map(order => `
        <div class="order-card fade-in" id="order-${order.id}">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom: 10px;">
                <span class="status-badge status-${order.status}">${formatStatus(order.status)}</span>
                <div>
                    <span style="color: #888; font-size: 0.9em; margin-right: 10px;">Заказ #${order.id}</span>
                    <button class="delete-btn" onclick="deleteOrder(${order.id})" title="Удалить заказ" style="background:none; border:none; cursor:pointer; color:#ff4500;">
                        &#10006;
                    </button>
                </div>
            </div>

            <div class="order-images">
                ${order.front_side_url ? `<img src="/api/v1/files/${order.front_side_url}" class="order-img" alt="Front" onerror="this.onerror=null;this.src='/static/pictures/LOGO/AniPrint_logo2.png';">` : ''}
                ${order.back_side_url ? `<img src="/api/v1/files/${order.back_side_url}" class="order-img" alt="Back" onerror="this.onerror=null;this.src='/static/pictures/LOGO/AniPrint_logo2.png';">` : ''}
            </div>

            <div class="order-details">
                <p>Доставка: ${new Date(order.delivery_time).toLocaleDateString()}</p>
                <p class="price">${order.price} ₽</p>
            </div>
        </div>
    `).join('');
}

async function deleteOrder(orderId) {
    if (!confirm('Вы уверены, что хотите удалить этот заказ?')) return;

    const token = localStorage.getItem('access_token');
    try {
        const res = await fetch(`/api/v1/requests/${orderId}/`, {
            method: 'DELETE',
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });

        if (res.ok) {
            const el = document.getElementById(`order-${orderId}`);
            if (el) {
                el.style.opacity = '0';
                setTimeout(() => el.remove(), 300);
            }
        } else {
            alert('Не удалось удалить заказ');
        }
    } catch (e) {
        console.error(e);
        alert('Ошибка сети');
    }
}

function formatStatus(status) {
    const map = {
        'in_queue': 'В очереди',
        'at_work': 'В работе',
        'in_delivery': 'Доставляется',
        'completed': 'Выполнен'
    };
    return map[status] || status;
}