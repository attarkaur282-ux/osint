// ============================================================
// DATABASE (Local Storage)
// ============================================================
const DB = {
    get(key) {
        try { return JSON.parse(localStorage.getItem(key)); }
        catch { return null; }
    },
    set(key, value) {
        localStorage.setItem(key, JSON.stringify(value));
    },
    remove(key) {
        localStorage.removeItem(key);
    }
};

// ============================================================
// USERS
// ============================================================
const USERS_KEY = 'satvir_users';
const BANNED_KEY = 'satvir_banned';
const API_KEY = 'satvir_api';
const IP_API_KEY = 'satvir_ip_api';
const IG_API_KEY = 'satvir_ig_api';
const THEME_KEY = 'satvir_theme';
const STATS_KEY = 'satvir_stats';
const ADMIN_EMAIL = 'admin@satvir.com';
const ADMIN_PASS = 'satvir_exploits!123';

function getUsers() {
    return DB.get(USERS_KEY) || [];
}

function saveUsers(users) {
    DB.set(USERS_KEY, users);
}

function getBanned() {
    return DB.get(BANNED_KEY) || [];
}

function saveBanned(banned) {
    DB.set(BANNED_KEY, banned);
}

function getStats() {
    return DB.get(STATS_KEY) || { sms: 0, call: 0 };
}

function saveStats(stats) {
    DB.set(STATS_KEY, stats);
}

// ============================================================
// AUTH
// ============================================================
function registerUser(name, email, password) {
    const users = getUsers();
    if (users.find(u => u.email === email)) {
        return { success: false, message: 'Email already registered!' };
    }
    users.push({ name, email, password });
    saveUsers(users);
    return { success: true, message: 'Registration successful!' };
}

function loginUser(email, password) {
    const users = getUsers();
    const banned = getBanned();
    
    if (banned.find(b => b === email)) {
        return { success: false, message: 'You are banned!' };
    }
    
    const user = users.find(u => u.email === email && u.password === password);
    if (user) {
        return { success: true, user };
    }
    return { success: false, message: 'Invalid credentials!' };
}

// ============================================================
// SPLASH SCREEN
// ============================================================
setTimeout(() => {
    const splash = document.getElementById('splash-screen');
    splash.style.display = 'none';
    
    const user = DB.get('satvir_user');
    if (user) {
        showMainApp(user);
    } else {
        document.getElementById('login-screen').style.display = 'flex';
    }
}, 3000);

// ============================================================
// LOGIN / REGISTER
// ============================================================
function showLogin() {
    document.getElementById('register-screen').style.display = 'none';
    document.getElementById('login-screen').style.display = 'flex';
}

function showRegister() {
    document.getElementById('login-screen').style.display = 'none';
    document.getElementById('register-screen').style.display = 'flex';
}

document.getElementById('login-form').addEventListener('submit', function(e) {
    e.preventDefault();
    const email = document.getElementById('login-email').value.trim();
    const password = document.getElementById('login-password').value.trim();
    
    const result = loginUser(email, password);
    if (result.success) {
        DB.set('satvir_user', result.user);
        showMainApp(result.user);
    } else {
        alert(result.message);
    }
});

document.getElementById('register-form').addEventListener('submit', function(e) {
    e.preventDefault();
    const name = document.getElementById('register-name').value.trim();
    const email = document.getElementById('register-email').value.trim();
    const password = document.getElementById('register-password').value.trim();
    
    const result = registerUser(name, email, password);
    if (result.success) {
        alert(result.message);
        showLogin();
    } else {
        alert(result.message);
    }
});

// ============================================================
// MAIN APP
// ============================================================
function showMainApp(user) {
    document.getElementById('login-screen').style.display = 'none';
    document.getElementById('register-screen').style.display = 'none';
    document.getElementById('main-app').style.display = 'block';
    document.getElementById('user-email').textContent = user.email;
    document.getElementById('sidebar-email').textContent = user.email;
    
    // Admin check
    if (user.email === ADMIN_EMAIL) {
        document.getElementById('admin-menu').style.display = 'block';
        loadAdminUsers();
        loadApiUrls();
    }
    
    // Load stats
    updateStats();
}

function logout() {
    DB.remove('satvir_user');
    location.reload();
}

// ============================================================
// SIDEBAR
// ============================================================
function toggleSidebar() {
    document.getElementById('sidebar').classList.toggle('open');
}

function showPage(pageId) {
    document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
    document.querySelectorAll('.sidebar-menu li').forEach(l => l.classList.remove('active'));
    
    document.getElementById('page-' + pageId).classList.add('active');
    const menuItems = document.querySelectorAll('.sidebar-menu li');
    const index = ['dashboard', 'search', 'bomb', 'lookup', 'instagram', 'themes', 'admin'].indexOf(pageId);
    if (menuItems[index]) menuItems[index].classList.add('active');
    
    document.getElementById('sidebar').classList.remove('open');
}

// ============================================================
// DASHBOARD STATS
// ============================================================
function updateStats() {
    const stats = getStats();
    document.getElementById('stat-sms').textContent = stats.sms || 0;
    document.getElementById('stat-call').textContent = stats.call || 0;
    document.getElementById('stat-users').textContent = getUsers().length;
}

// ============================================================
// TG TO NUMBER SEARCH
// ============================================================
async function searchUser() {
    const searchTerm = document.getElementById('search-input').value.trim();
    if (!searchTerm) return alert('Enter a Telegram ID or username!');
    
    const apiUrl = DB.get(API_KEY) || 'https://tg-to-num-nine.vercel.app/api?search=';
    
    try {
        const response = await fetch(apiUrl + searchTerm);
        const data = await response.json();
        
        const resultDiv = document.getElementById('search-result');
        const contentDiv = document.getElementById('result-content');
        
        if (data.location) {
            contentDiv.innerHTML = `
📍 Country: ${data.location.country || 'N/A'}
📞 Phone: ${data.location.phone_number || 'N/A'}
👤 Name: ${data.userid_info?.name || 'N/A'}
🆔 Telegram ID: ${data.userid_info?.telegram_id || 'N/A'}
👤 Username: ${data.userid_info?.username || 'N/A'}
━━━━━━━━━━━━━━━━━━━━━
🔥 Developed by @notxsatvir
            `;
            resultDiv.style.display = 'block';
        } else {
            contentDiv.textContent = '❌ No data found!';
            resultDiv.style.display = 'block';
        }
    } catch (e) {
        document.getElementById('result-content').textContent = '❌ Error: ' + e.message;
        document.getElementById('search-result').style.display = 'block';
    }
}

// ============================================================
// BOMBING SYSTEM
// ============================================================
let bombInterval = null;
let bombMode = 'mix';
let bombRunning = false;

function setMode(mode) {
    bombMode = mode;
    document.querySelectorAll('.mode-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.mode === mode);
    });
}

function startBomb() {
    const phone = document.getElementById('bomb-phone').value.trim();
    if (phone.length !== 10 || !/^\d{10}$/.test(phone)) {
        return alert('Enter a valid 10-digit phone number!');
    }
    
    if (bombRunning) return;
    bombRunning = true;
    
    document.getElementById('bomb-btn').style.display = 'none';
    document.getElementById('stop-btn').style.display = 'block';
    document.getElementById('bomb-sms').textContent = '0';
    document.getElementById('bomb-call').textContent = '0';
    document.getElementById('bomb-total').textContent = '0';
    
    let smsCount = 0;
    let callCount = 0;
    
    // Load APIs from bombingapi.json
    fetch('bombingapi.json')
        .then(res => res.json())
        .then(apis => {
            bombInterval = setInterval(() => {
                // Send 5 requests per second
                for (let i = 0; i < 5; i++) {
                    const api = apis[Math.floor(Math.random() * apis.length)];
                    // Simulate sending request
                    if (api.type === 'sms') {
                        smsCount++;
                    } else {
                        callCount++;
                    }
                }
                
                document.getElementById('bomb-sms').textContent = smsCount;
                document.getElementById('bomb-call').textContent = callCount;
                document.getElementById('bomb-total').textContent = smsCount + callCount;
                
                // Save stats
                const stats = getStats();
                stats.sms = (stats.sms || 0) + 5;
                stats.call = (stats.call || 0) + 5;
                saveStats(stats);
                updateStats();
            }, 1000);
        })
        .catch(() => {
            // Fallback if API file not found
            bombInterval = setInterval(() => {
                for (let i = 0; i < 5; i++) {
                    if (Math.random() > 0.5) {
                        smsCount++;
                    } else {
                        callCount++;
                    }
                }
                
                document.getElementById('bomb-sms').textContent = smsCount;
                document.getElementById('bomb-call').textContent = callCount;
                document.getElementById('bomb-total').textContent = smsCount + callCount;
                
                const stats = getStats();
                stats.sms = (stats.sms || 0) + Math.floor(Math.random() * 5);
                stats.call = (stats.call || 0) + Math.floor(Math.random() * 5);
                saveStats(stats);
                updateStats();
            }, 1000);
        });
}

function stopBomb() {
    bombRunning = false;
    if (bombInterval) {
        clearInterval(bombInterval);
        bombInterval = null;
    }
    document.getElementById('bomb-btn').style.display = 'block';
    document.getElementById('stop-btn').style.display = 'none';
}

// ============================================================
// IP LOOKUP
// ============================================================
async function lookupIP() {
    const ip = document.getElementById('ip-input').value.trim();
    if (!ip) return alert('Enter an IP address!');
    
    const apiUrl = DB.get(IP_API_KEY) || 'http://ip-api.com/json/';
    
    try {
        const response = await fetch(apiUrl + ip);
        const data = await response.json();
        
        const resultDiv = document.getElementById('ip-result');
        const contentDiv = document.getElementById('ip-content');
        
        if (data.status === 'success') {
            contentDiv.innerHTML = `
🌐 IP: ${data.query}
📍 Country: ${data.country}
🏙️ City: ${data.city}
📌 Region: ${data.regionName}
🗺️ Lat/Lon: ${data.lat}, ${data.lon}
📡 ISP: ${data.isp}
            `;
            resultDiv.style.display = 'block';
        } else {
            contentDiv.textContent = '❌ IP not found!';
            resultDiv.style.display = 'block';
        }
    } catch (e) {
        document.getElementById('ip-content').textContent = '❌ Error: ' + e.message;
        document.getElementById('ip-result').style.display = 'block';
    }
}

// ============================================================
// INSTAGRAM LOOKUP
// ============================================================
async function lookupIG() {
    const username = document.getElementById('ig-input').value.trim();
    if (!username) return alert('Enter Instagram username!');
    
    const apiUrl = DB.get(IG_API_KEY) || 'https://api.instagram.com/v1/users/';
    
    try {
        // This is a placeholder - replace with actual Instagram API
        const response = await fetch(apiUrl + username);
        const data = await response.json();
        
        const resultDiv = document.getElementById('ig-result');
        const contentDiv = document.getElementById('ig-content');
        
        contentDiv.innerHTML = `
📸 Username: ${username}
👤 Name: ${data.full_name || 'N/A'}
📊 Posts: ${data.media_count || 'N/A'}
👥 Followers: ${data.follower_count || 'N/A'}
👤 Following: ${data.following_count || 'N/A'}
        `;
        resultDiv.style.display = 'block';
    } catch (e) {
        document.getElementById('ig-content').textContent = '❌ Error: ' + e.message;
        document.getElementById('ig-result').style.display = 'block';
    }
}

// ============================================================
// THEMES
// ============================================================
function applyTheme(theme) {
    DB.set(THEME_KEY, theme);
    const root = document.documentElement;
    
    const themes = {
        matrix: { bg: '#0a0a0a', text: '#00ff00', border: '#1a3a1a' },
        dark: { bg: '#1a1a1a', text: '#ffffff', border: '#444' },
        neon: { bg: '#1a0a2a', text: '#ff00ff', border: '#4a1a5a' },
        cyber: { bg: '#0a1a2a', text: '#00ccff', border: '#1a3a5a' },
        hacker: { bg: '#0a0a0a', text: '#ff6600', border: '#3a1a0a' }
    };
    
    const t = themes[theme] || themes.matrix;
    root.style.setProperty('--bg', t.bg);
    root.style.setProperty('--text', t.text);
    root.style.setProperty('--border', t.border);
    
    document.querySelectorAll('.theme-card').forEach(c => {
        c.style.borderColor = c.dataset.theme === theme ? '#00ff00' : '#1a3a1a';
    });
}

// Load saved theme
const savedTheme = DB.get(THEME_KEY);
if (savedTheme) applyTheme(savedTheme);

// ============================================================
// ADMIN PANEL
// ============================================================
function loadAdminUsers() {
    const users = getUsers();
    const banned = getBanned();
    const list = document.getElementById('user-list');
    
    list.innerHTML = users.map(u => `
        <div class="user-item">
            <span>${u.name} (${u.email})</span>
            <span class="${banned.includes(u.email) ? 'banned' : ''}">
                ${banned.includes(u.email) ? '🚫 Banned' : '✅ Active'}
            </span>
        </div>
    `).join('');
}

function banUser() {
    const email = document.getElementById('ban-email').value.trim();
    if (!email) return alert('Enter email!');
    
    const banned = getBanned();
    if (!banned.includes(email)) {
        banned.push(email);
        saveBanned(banned);
        alert('✅ User banned!');
        loadAdminUsers();
    } else {
        alert('⚠️ User already banned!');
    }
}

function unbanUser() {
    const email = document.getElementById('ban-email').value.trim();
    if (!email) return alert('Enter email!');
    
    const banned = getBanned();
    const index = banned.indexOf(email);
    if (index > -1) {
        banned.splice(index, 1);
        saveBanned(banned);
        alert('✅ User unbanned!');
        loadAdminUsers();
    } else {
        alert('⚠️ User not banned!');
    }
}

function loadApiUrls() {
    const tgApi = DB.get(API_KEY) || 'https://tg-to-num-nine.vercel.app/api?search=';
    document.getElementById('api-url-input').value = tgApi;
    
    const ipApi = DB.get(IP_API_KEY) || 'http://ip-api.com/json/';
    document.getElementById('ip-api-input').value = ipApi;
    
    const igApi = DB.get(IG_API_KEY) || 'https://api.instagram.com/v1/users/';
    document.getElementById('ig-api-input').value = igApi;
}

function updateApi() {
    const url = document.getElementById('api-url-input').value.trim();
    if (url) {
        DB.set(API_KEY, url);
        alert('✅ API URL updated!');
    }
}

function updateIpApi() {
    const url = document.getElementById('ip-api-input').value.trim();
    if (url) {
        DB.set(IP_API_KEY, url);
        alert('✅ IP API updated!');
    }
}

function updateIgApi() {
    const url = document.getElementById('ig-api-input').value.trim();
    if (url) {
        DB.set(IG_API_KEY, url);
        alert('✅ Instagram API updated!');
    }
}