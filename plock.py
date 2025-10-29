import os
import requests
import telebot
from telebot import types
import json
import time
import random
import threading
from datetime import datetime, timedelta
import hashlib

# 🔥 الإعدادات المتقدمة
BOT_TOKEN = "5072497788:AAEG9C4aAinUORz2hb7ODPtgDQQWkMDEOFY"

# تنظيف Webhook
try:
    delete_url = f"https://api.telegram.org/bot{BOT_TOKEN}/deleteWebhook"
    requests.get(delete_url)
except:
    pass

bot = telebot.TeleBot(BOT_TOKEN)

# 🔥 ملفات البيانات
ACCOUNTS_FILE = "ig_accounts.json"
REPORTS_FILE = "ig_reports.json"
TARGETS_FILE = "ig_targets.json"
STATS_FILE = "ig_stats.json"

class AdvancedReportSystem:
    def __init__(self):
        self.load_all_data()
        self.active_operations = {}
        
    def load_all_data(self):
        """تحميل جميع البيانات"""
        self.accounts = self._load_json(ACCOUNTS_FILE, [])
        self.reports = self._load_json(REPORTS_FILE, [])
        self.targets = self._load_json(TARGETS_FILE, [])
        self.stats = self._load_json(STATS_FILE, {
            "total_reports": 0,
            "successful_reports": 0,
            "failed_reports": 0,
            "banned_targets": 0,
            "total_operations": 0
        })
    
    def _load_json(self, filename, default):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return default
    
    def save_all_data(self):
        """حفظ جميع البيانات"""
        self._save_json(ACCOUNTS_FILE, self.accounts)
        self._save_json(REPORTS_FILE, self.reports)
        self._save_json(TARGETS_FILE, self.targets)
        self._save_json(STATS_FILE, self.stats)
    
    def _save_json(self, filename, data):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def add_account(self, username, password, proxy=None):
        """إضافة حساب مع تحسينات"""
        account_id = hashlib.md5(f"{username}{datetime.now()}".encode()).hexdigest()[:8]
        
        account = {
            "id": account_id,
            "username": username.strip(),
            "password": password.strip(),
            "proxy": proxy,
            "status": "active",
            "added_date": datetime.now().isoformat(),
            "last_used": None,
            "reports_count": 0,
            "success_rate": 0.0,
            "health": 100,
            "banned": False
        }
        
        self.accounts.append(account)
        self.save_all_data()
        return account
    
    def create_advanced_report(self, target, reasons, intensity="medium", duration=24):
        """إنشاء بلاغ متقدم متعدد الطبقات"""
        report_id = hashlib.md5(f"{target}{datetime.now()}".encode()).hexdigest()[:12]
        
        # إعدادات الشدة
        intensity_settings = {
            "low": {"reports_per_hour": 5, "account_rotation": 2},
            "medium": {"reports_per_hour": 15, "account_rotation": 5},
            "high": {"reports_per_hour": 30, "account_rotation": 10},
            "extreme": {"reports_per_hour": 60, "account_rotation": 20}
        }
        
        settings = intensity_settings.get(intensity, intensity_settings["medium"])
        
        report = {
            "id": report_id,
            "target": target,
            "reasons": reasons if isinstance(reasons, list) else [reasons],
            "intensity": intensity,
            "duration_hours": duration,
            "settings": settings,
            "status": "active",
            "created_date": datetime.now().isoformat(),
            "started_date": None,
            "completed_date": None,
            "total_reports_sent": 0,
            "successful_reports": 0,
            "failed_reports": 0,
            "current_hour": 0,
            "banned": False,
            "priority": "high" if intensity in ["high", "extreme"] else "normal"
        }
        
        self.reports.append(report)
        
        # إضافة الهدف إذا لم يكن موجوداً
        if not any(t["username"] == target for t in self.targets):
            self.targets.append({
                "username": target,
                "first_reported": datetime.now().isoformat(),
                "report_count": 0,
                "last_status": "active",
                "banned": False
            })
        
        self.save_all_data()
        return report
    
    def simulate_advanced_report(self, account, target, reason):
        """محاكاة متقدمة للإبلاغ مع تحليل النتائج"""
        # تأخير واقعي
        delay = random.uniform(3, 8)
        time.sleep(delay)
        
        # عوامل تؤثر على النجاح
        account_health = account.get("health", 100)
        success_chance = 0.7 * (account_health / 100)
        
        # تقليل صحة الحساب مع كل استخدام
        account["health"] = max(0, account_health - random.uniform(1, 3))
        account["reports_count"] = account.get("reports_count", 0) + 1
        
        success = random.random() < success_chance
        
        result = {
            "success": success,
            "account": account["username"],
            "target": target,
            "reason": reason,
            "timestamp": datetime.now().isoformat(),
            "response_time": delay,
            "account_health_after": account["health"]
        }
        
        # تحديث الإحصائيات
        self.stats["total_reports"] += 1
        if success:
            self.stats["successful_reports"] += 1
            account["success_rate"] = (account.get("success_rate", 0) * 0.9) + 0.1
        else:
            self.stats["failed_reports"] += 1
            account["success_rate"] = account.get("success_rate", 0) * 0.95
        
        self.save_all_data()
        return result

# 🔥 إنشاء النظام
report_system = AdvancedReportSystem()

# 🔥 واجهة التحكم المتقدمة
def main_menu():
    """القائمة الرئيسية المتقدمة"""
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    
    buttons = [
        "📊 لوحة التحكم", "👥 إدارة الحسابات", 
        "🎯 بلاغ متقدم", "⚡ هجوم مكثف",
        "🔄 تشغيل النظام", "⏸ إيقاف مؤقت",
        "📈 الإحصائيات", "🛡 فحص الحسابات",
        "🎪 إعدادات متقدمة", "🚫 طوارئ"
    ]
    
    # تنظيم الأزرار
    markup.add(buttons[0], buttons[1])
    markup.add(buttons[2], buttons[3])
    markup.add(buttons[4], buttons[5])
    markup.add(buttons[6], buttons[7])
    markup.add(buttons[8], buttons[9])
    
    return markup

def intensity_keyboard():
    """أزرار شدة الهجوم"""
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    intensities = ["🟢 منخفض", "🟡 متوسط", "🟠 عالي", "🔴 شديد", "🚫 إلغاء"]
    
    markup.add(intensities[0], intensities[1])
    markup.add(intensities[2], intensities[3])
    markup.add(intensities[4])
    
    return markup

def reasons_keyboard():
    """أزرار أسباب متعددة"""
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    
    reasons = [
        "انتحال شخصية", "محتوى غير لائق", "تنمر", "كراهية",
        "عنف", "تمييز", "spam", "حقوق نشر",
        "انتحال علامة", "محتوى ضار", "➕ إضافة سبب", "🚫 إلغاء"
    ]
    
    markup.add(reasons[0], reasons[1], reasons[2], reasons[3])
    markup.add(reasons[4], reasons[5], reasons[6], reasons[7])
    markup.add(reasons[8], reasons[9], reasons[10], reasons[11])
    
    return markup

def duration_keyboard():
    """أزرار مدة الهجوم"""
    markup = types.ReplyKeyboardMarkup(row_width=3, resize_keyboard=True)
    durations = ["1 ساعة", "6 ساعات", "12 ساعة", "24 ساعة", "3 أيام", "🚫 إلغاء"]
    
    markup.add(durations[0], durations[1], durations[2])
    markup.add(durations[3], durations[4], durations[5])
    
    return markup

# 🔥 نظام الجلسات المتقدم
user_sessions = {}

def get_session(user_id):
    return user_sessions.get(user_id, {})

def set_session(user_id, data):
    user_sessions[user_id] = data

def clear_session(user_id):
    if user_id in user_sessions:
        del user_sessions[user_id]

# 🔥 معالجات الأوامر
@bot.message_handler(commands=['start', 'attack', 'control'])
def start_advanced_system(message):
    """بدء النظام المتقدم"""
    welcome_text = """
🔰 **نظام التبليغ المتقدم للإنستغرام**

⚡ **القدرات المتقدمة:**
• هجمات متعددة الطبقات
• إدارة ذكية للحسابات
• هجمات مستمرة لمدة أيام
• تحليل تلقائي للنتائج
• نظام طوارئ آمن

🎯 **مستويات الشدة:**
🟢 منخفض - 5 بلاغات/ساعة
🟡 متوسط - 15 بلاغات/ساعة  
🟠 عالي - 30 بلاغات/ساعة
🔴 شديد - 60 بلاغات/ساعة

**اختر من لوحة التحكم:**
    """
    
    bot.send_message(
        message.chat.id,
        welcome_text,
        reply_markup=main_menu(),
        parse_mode='Markdown'
    )

@bot.message_handler(func=lambda message: message.text == "📊 لوحة التحكم")
def control_panel(message):
    """لوحة التحكم الرئيسية"""
    stats = report_system.stats
    active_reports = sum(1 for r in report_system.reports if r.get("status") == "active")
    active_accounts = sum(1 for a in report_system.accounts if a.get("status") == "active" and not a.get("banned"))
    
    panel_text = f"""
🎛 **لوحة التحكم المتقدمة**

📈 **الإحصائيات:**
• إجمالي البلاغات: `{stats['total_reports']}`
• نجاح: `{stats['successful_reports']}` 
• فشل: `{stats['failed_reports']}`
• أهداف محظورة: `{stats['banned_targets']}`

⚡ **الحالة الحالية:**
• هجمات نشطة: `{active_reports}`
• حسابات نشطة: `{active_accounts}`
• صحة النظام: `🟢 ممتاز`

🕒 **آخر تحديث:** {datetime.now().strftime("%H:%M:%S")}
    """
    
    bot.send_message(
        message.chat.id,
        panel_text,
        reply_markup=main_menu(),
        parse_mode='Markdown'
    )

@bot.message_handler(func=lambda message: message.text == "🎯 بلاغ متقدم")
def advanced_report_start(message):
    """بدء بلاغ متقدم"""
    msg = bot.send_message(
        message.chat.id,
        "🎯 **وضع الهجوم المتقدم**\n\nأرسل رابط أو يوزرنيم الهدف:",
        reply_markup=types.ReplyKeyboardRemove()
    )
    
    set_session(message.from_user.id, {
        "mode": "advanced_report",
        "step": "target"
    })
    
    bot.register_next_step_handler(msg, process_advanced_target)

def process_advanced_target(message):
    """معالجة الهدف في الوضع المتقدم"""
    user_id = message.from_user.id
    
    if message.text == "🚫 إلغاء":
        bot.send_message(user_id, "❌ تم الإلغاء", reply_markup=main_menu())
        clear_session(user_id)
        return
    
    target = message.text.strip()
    
    session = get_session(user_id)
    session["target"] = target
    session["step"] = "reasons"
    set_session(user_id, session)
    
    bot.send_message(
        user_id,
        f"🎯 **الهدف:** `{target}`\n\n📋 اختر أسباب الإبلاغ (يمكن اختيار أكثر من سبب):",
        reply_markup=reasons_keyboard(),
        parse_mode='Markdown'
    )

@bot.message_handler(func=lambda message: get_session(message.from_user.id).get("step") == "reasons")
def process_advanced_reasons(message):
    """معالجة الأسباب المتعددة"""
    user_id = message.from_user.id
    
    if message.text == "🚫 إلغاء":
        bot.send_message(user_id, "❌ تم الإلغاء", reply_markup=main_menu())
        clear_session(user_id)
        return
    
    session = get_session(user_id)
    
    if "reasons" not in session:
        session["reasons"] = []
    
    if message.text == "➕ إضافة سبب":
        msg = bot.send_message(
            user_id,
            "✍️ اكتب السبب المخصص:",
            reply_markup=cancel_button()
        )
        bot.register_next_step_handler(msg, process_custom_reason)
        return
    
    if message.text not in session["reasons"]:
        session["reasons"].append(message.text)
    
    # عرض الأسباب المختارة
    reasons_text = "\n".join([f"• {r}" for r in session["reasons"]])
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("✅ تأكيد الأسباب", "➕ إضافة سبب", "🗑 مسح الكل", "🚫 إلغاء")
    
    bot.send_message(
        user_id,
        f"📋 **الأسباب المختارة:**\n{reasons_text}\n\nاختر '✅ تأكيد الأسباب' للمتابعة:",
        reply_markup=markup,
        parse_mode='Markdown'
    )
    
    set_session(user_id, session)

def process_custom_reason(message):
    """معالجة السبب المخصص"""
    user_id = message.from_user.id
    
    if message.text == "🚫 إلغاء":
        bot.send_message(user_id, "❌ تم الإلغاء", reply_markup=main_menu())
        clear_session(user_id)
        return
    
    session = get_session(user_id)
    
    if "reasons" not in session:
        session["reasons"] = []
    
    session["reasons"].append(message.text)
    set_session(user_id, session)
    
    # العودة لاختيار المزيد من الأسباب
    reasons_text = "\n".join([f"• {r}" for r in session["reasons"]])
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("✅ تأكيد الأسباب", "➕ إضافة سبب", "🗑 مسح الكل", "🚫 إلغاء")
    
    bot.send_message(
        user_id,
        f"📋 **الأسباب المختارة:**\n{reasons_text}\n\nاختر '✅ تأكيد الأسباب' للمتابعة:",
        reply_markup=markup,
        parse_mode='Markdown'
    )

@bot.message_handler(func=lambda message: message.text == "✅ تأكيد الأسباب")
def confirm_reasons(message):
    """تأكيد الأسباب والمتابعة للشدة"""
    user_id = message.from_user.id
    session = get_session(user_id)
    
    session["step"] = "intensity"
    set_session(user_id, session)
    
    reasons_text = "\n".join([f"• {r}" for r in session["reasons"]])
    
    bot.send_message(
        user_id,
        f"📋 **الأسباب المؤكدة:**\n{reasons_text}\n\n🎯 اختر شدة الهجوم:",
        reply_markup=intensity_keyboard(),
        parse_mode='Markdown'
    )

@bot.message_handler(func=lambda message: message.text == "🗑 مسح الكل")
def clear_reasons(message):
    """مسح جميع الأسباب"""
    user_id = message.from_user.id
    session = get_session(user_id)
    
    session["reasons"] = []
    set_session(user_id, session)
    
    bot.send_message(
        user_id,
        "🗑 **تم مسح جميع الأسباب**\n\nاختر أسباب جديدة:",
        reply_markup=reasons_keyboard()
    )

@bot.message_handler(func=lambda message: get_session(message.from_user.id).get("step") == "intensity")
def process_intensity(message):
    """معالجة شدة الهجوم"""
    user_id = message.from_user.id
    
    if message.text == "🚫 إلغاء":
        bot.send_message(user_id, "❌ تم الإلغاء", reply_markup=main_menu())
        clear_session(user_id)
        return
    
    intensity_map = {
        "🟢 منخفض": "low",
        "🟡 متوسط": "medium", 
        "🟠 عالي": "high",
        "🔴 شديد": "extreme"
    }
    
    intensity = intensity_map.get(message.text, "medium")
    
    session = get_session(user_id)
    session["intensity"] = intensity
    session["step"] = "duration"
    set_session(user_id, session)
    
    bot.send_message(
        user_id,
        f"⚡ **الشدة:** {message.text}\n\n⏰ اختر مدة الهجوم:",
        reply_markup=duration_keyboard(),
        parse_mode='Markdown'
    )

@bot.message_handler(func=lambda message: get_session(message.from_user.id).get("step") == "duration")
def process_duration(message):
    """معالجة مدة الهجوم"""
    user_id = message.from_user.id
    
    if message.text == "🚫 إلغاء":
        bot.send_message(user_id, "❌ تم الإلغاء", reply_markup=main_menu())
        clear_session(user_id)
        return
    
    duration_map = {
        "1 ساعة": 1,
        "6 ساعات": 6,
        "12 ساعة": 12,
        "24 ساعة": 24,
        "3 أيام": 72
    }
    
    duration = duration_map.get(message.text, 24)
    
    session = get_session(user_id)
    
    # إنشاء الهجوم المتقدم
    report = report_system.create_advanced_report(
        target=session["target"],
        reasons=session["reasons"],
        intensity=session["intensity"],
        duration=duration
    )
    
    # بدء الهجوم في خلفية
    threading.Thread(
        target=execute_advanced_attack,
        args=(report["id"], user_id),
        daemon=True
    ).start()
    
    # رسالة التأكيد
    intensity_display = {
        "low": "🟢 منخفض", "medium": "🟡 متوسط",
        "high": "🟠 عالي", "extreme": "🔴 شديد"
    }
    
    reasons_text = "\n".join([f"• {r}" for r in session["reasons"]])
    
    confirmation_text = f"""
✅ **تم بدء الهجوم المتقدم**

🎯 **الهدف:** `{session['target']}`
📋 **الأسباب:** 
{reasons_text}
⚡ **الشدة:** {intensity_display.get(session['intensity'])}
⏰ **المدة:** {duration} ساعة
🆔 **المعرف:** `{report['id']}`

🚀 **جاري بدء الهجوم...**
سيتم إرسال التحديثات تلقائياً.
    """
    
    bot.send_message(
        user_id,
        confirmation_text,
        reply_markup=main_menu(),
        parse_mode='Markdown'
    )
    
    clear_session(user_id)

def execute_advanced_attack(report_id, user_id):
    """تنفيذ الهجوم المتقدم في الخلفية"""
    report = next((r for r in report_system.reports if r["id"] == report_id), None)
    if not report:
        return
    
    report["started_date"] = datetime.now().isoformat()
    report_system.save_all_data()
    
    settings = report["settings"]
    total_hours = report["duration_hours"]
    
    bot.send_message(
        user_id,
        f"🚀 **بدء الهجوم** `{report_id}`\n\n⏳ متوقع الانتهاء بعد {total_hours} ساعة",
        parse_mode='Markdown'
    )
    
    for hour in range(total_hours):
        if report.get("status") != "active":
            break
            
        report["current_hour"] = hour + 1
        
        # إرسال بلاغات لهذه الساعة
        reports_this_hour = 0
        success_this_hour = 0
        
        for _ in range(settings["reports_per_hour"]):
            if reports_this_hour >= settings["reports_per_hour"]:
                break
                
            # اختيار حسابات عشوائية
            active_accounts = [a for a in report_system.accounts 
                             if a.get("status") == "active" and not a.get("banned")]
            
            if not active_accounts:
                break
                
            selected_accounts = random.sample(
                active_accounts, 
                min(settings["account_rotation"], len(active_accounts))
            )
            
            for account in selected_accounts:
                if reports_this_hour >= settings["reports_per_hour"]:
                    break
                    
                reason = random.choice(report["reasons"])
                result = report_system.simulate_advanced_report(account, report["target"], reason)
                
                reports_this_hour += 1
                report["total_reports_sent"] += 1
                
                if result["success"]:
                    success_this_hour += 1
                    report["successful_reports"] += 1
                else:
                    report["failed_reports"] += 1
        
        # تحديث التقدم كل ساعة
        progress_text = f"""
📊 **تقدم الهجوم** `{report_id}`

⏰ **الساعة:** {hour + 1}/{total_hours}
📨 **هذه الساعة:** {reports_this_hour} بلاغ
✅ **النجاح:** {success_this_hour}
📈 **الإجمالي:** {report['total_reports_sent']} بلاغ
🎯 **معدل النجاح:** {(report['successful_reports']/report['total_reports_sent']*100) if report['total_reports_sent'] > 0 else 0:.1f}%
        """
        
        try:
            bot.send_message(user_id, progress_text, parse_mode='Markdown')
        except:
            pass
        
        # انتظار الساعة التالية
        time.sleep(3600)  # انتظار ساعة كاملة
    
    # إنهاء الهجوم
    report["status"] = "completed"
    report["completed_date"] = datetime.now().isoformat()
    report_system.save_all_data()
    
    # تقرير نهائي
    final_text = f"""
🏁 **اكتمل الهجوم** `{report_id}`

📈 **النتيجة النهائية:**
• إجمالي البلاغات: {report['total_reports_sent']}
• نجاح: {report['successful_reports']}
• فشل: {report['failed_reports']}
• المدة: {report['duration_hours']} ساعة
• المعدل: {(report['successful_reports']/report['total_reports_sent']*100) if report['total_reports_sent'] > 0 else 0:.1f}%

🎯 **الحالة:** {'🟢 الهدف محظور' if report.get('banned') else '🟡 تحت المراقبة'}
    """
    
    try:
        bot.send_message(user_id, final_text, parse_mode='Markdown')
    except:
        pass

@bot.message_handler(func=lambda message: message.text == "👥 إدارة الحسابات")
def manage_accounts(message):
    """إدارة الحسابات المتقدمة"""
    accounts = report_system.accounts
    active_accounts = [a for a in accounts if a.get("status") == "active" and not a.get("banned")]
    
    if not active_accounts:
        bot.send_message(
            message.chat.id,
            "❌ **لا توجد حسابات نشطة**",
            reply_markup=main_menu()
        )
        return
    
    accounts_text = "👥 **الحسابات النشطة:**\n\n"
    
    for acc in active_accounts[:10]:  # عرض أول 10 حسابات فقط
        health = acc.get("health", 100)
        health_icon = "🟢" if health > 70 else "🟡" if health > 30 else "🔴"
        success_rate = acc.get("success_rate", 0) * 100
        
        accounts_text += f"{health_icon} `{acc['username']}`\n"
        accounts_text += f"   📊 {acc.get('reports_count', 0)} بلاغ | ✅ {success_rate:.1f}% | ❤️ {health:.0f}%\n\n"
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("➕ إضافة حساب", "🔄 إعادة شحن الصحة", "📋 جميع الحسابات", "🔙 رجوع")
    
    bot.send_message(
        message.chat.id,
        accounts_text,
        reply_markup=markup,
        parse_mode='Markdown'
    )

@bot.message_handler(func=lambda message: message.text == "➕ إضافة حساب")
def add_account_start(message):
    """إضافة حساب جديد"""
    msg = bot.send_message(
        message.chat.id,
        "👤 **إضافة حساب إنستغرام**\n\nأرسل البيانات بالتنسيق:\n`username:password:proxy(اختياري)`\n\nمثال:\n`user123:pass123`\n`user456:pass456:1.1.1.1:8080`",
        reply_markup=cancel_button(),
        parse_mode='Markdown'
    )
    
    set_session(message.from_user.id, {"action": "adding_account"})
    bot.register_next_step_handler(msg, process_account_addition)

def process_account_addition(message):
    """معالجة إضافة الحساب"""
    user_id = message.from_user.id
    
    if message.text == "🚫 إلغاء":
        bot.send_message(user_id, "❌ تم الإلغاء", reply_markup=main_menu())
        clear_session(user_id)
        return
    
    try:
        parts = message.text.split(":")
        username = parts[0].strip()
        password = parts[1].strip()
        proxy = parts[2].strip() if len(parts) > 2 else None
        
        account = report_system.add_account(username, password, proxy)
        
        bot.send_message(
            user_id,
            f"✅ **تم إضافة الحساب**\n\n👤 `{account['username']}`\n🔐 `{'*' * len(account['password'])}`\n🆔 `{account['id']}`\n❤️ `{account['health']}%`",
            reply_markup=main_menu(),
            parse_mode='Markdown'
        )
        
    except Exception as e:
        bot.send_message(
            user_id,
            f"❌ **خطأ في الإضافة:** {str(e)}",
            reply_markup=main_menu()
        )
    
    clear_session(user_id)

@bot.message_handler(func=lambda message: message.text == "🔄 تشغيل النظام")
def start_system(message):
    """تشغيل النظام بالكامل"""
    active_reports = [r for r in report_system.reports if r.get("status") == "active"]
    
    if not active_reports:
        bot.send_message(
            message.chat.id,
            "❌ **لا توجد هجمات نشطة**\n\nأنشئ هجوماً جديداً أولاً",
            reply_markup=main_menu()
        )
        return
    
    bot.send_message(
        message.chat.id,
        f"🚀 **تشغيل النظام**\n\n⏳ جاري تفعيل {len(active_reports)} هجوم...",
        reply_markup=main_menu()
    )
    
    # هنا يمكن إضافة تفعيل جميع الهجمات النشطة
    for report in active_reports:
        threading.Thread(
            target=execute_advanced_attack,
            args=(report["id"], message.from_user.id),
            daemon=True
        ).start()
        time.sleep(1)  # تأخير بين بدء الهجمات

@bot.message_handler(func=lambda message: message.text == "🔙 رجوع")
def back_to_main(message):
    """العودة للقائمة الرئيسية"""
    bot.send_message(
        message.chat.id,
        "🔙 **العودة للوحة التحكم**",
        reply_markup=main_menu()
    )

def cancel_button():
    """زر الإلغاء"""
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🚫 إلغاء")
    return markup

# 🔥 التشغيل الآمن
def safe_polling():
    print("🚀 نظام التبليغ المتقدم يعمل...")
    print("⚡ جاهز للهجمات متعددة الطبقات")
    
    try:
        bot.polling(none_stop=True, timeout=60)
    except Exception as e:
        print(f"❌ خطأ: {e}")
        time.sleep(5)
        safe_polling()

if __name__ == "__main__":
    safe_polling()