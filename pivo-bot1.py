import telebot
from telebot import types
import os
from datetime import datetime

# -----------------------
#  CONFIGURATION
# -----------------------
TOKEN = "8446946980:AAE9RwkRUyvkTfrRsCDf_Qp6fS3qYMkx0Iw"  # o'zgartiring agar kerak bo'lsa
ADMIN_IDS = [6201099656, 1838286680]  # admin telegram IDlari
ADMIN_PHONE = "+998938983322"  # admin telefon (faqat ko'rsatish uchun)
CARD_NUMBER = "9860 3501 4998 6456"
CARD_OWNER = "MUHAMADALIYEV OYBEK"

bot = telebot.TeleBot(TOKEN)

# -----------------------
#  MAHSULOTLAR (to'liq)
# -----------------------

# Pivo
pivo_products = [
    {"name": "Carlsberg Pilsner CAN 0.45L", "price": 17000},
    {"name": "Zatecky Gus Krepky CAN 0.45L", "price": 15000},
    {"name": "Zatecky Gus Neftfiltrivany CAN 0.45L", "price": 15000},
    {"name": "Zatecky Gus Eksportny CAN 0.45L", "price": 15000},
    {"name": "Zatecky Gus Svejiy CAN 0.45L", "price": 15000},
    {"name": "Tuborg Gold CAN 0.45L", "price": 15000},
    {"name": "Tuborg Green CAN 0.45L", "price": 15000},
    {"name": "Sarbast Special CAN 0.45L", "price": 15000},
    {"name": "Sarbast Original CAN 0.45L", "price": 13000},
    {"name": "Sarbast Aroma CAN 0.45L", "price": 13000},
    {"name": "Sarbast Lite CAN 0.45L", "price": 13000},
    {"name": "Sarbast Original Unfiltered CAN 0.45L", "price": 13000},
    {"name": "Zatecky Gus Svejiy RGB 0.5L", "price": 15000},
    {"name": "Zatecky Gus Eksportny RGB 0.5L", "price": 15000},
    {"name": "Tuborg Green RGB 0.5L", "price": 15000},
    {"name": "Sarbast Special RGB (New) 0.5L", "price": 13000},
    {"name": "Sarbast Original RGB 0.5L", "price": 13000},
    {"name": "Sarbast Lite RGB 0.5L", "price": 13000},
    {"name": "Sarbast Special PET 1.5L", "price": 20000},
    {"name": "Sarbast Original PET 1.5L", "price": 20000},
    {"name": "Sarbast Lite PET 1.5L", "price": 20000},
    {"name": "Kronenbourg 1664 Blanc RGB 0.46L", "price": 32000}
]

# Ichimliklar
drinks_products = [
    {"name": "Coca-Cola 0.5L", "price": 7000},
    {"name": "Coca-Cola 1L", "price": 11000},
    {"name": "Coca-Cola 1.5L", "price": 15000},
    {"name": "Coca-Cola 2L", "price": 19000},
    {"name": "Coca-Cola Banichniy 0.45L", "price": 9000},
    {"name": "Fanta 0.5L", "price": 7000},
    {"name": "Fanta 1L", "price": 11000},
    {"name": "Fanta 1.5L", "price": 15000},
    {"name": "Fanta 2L", "price": 19000},
    {"name": "Fanta Banichniy 0.45L", "price": 9000},
    {"name": "Sprite 0.5L", "price": 7000},
    {"name": "Sprite 1L", "price": 11000},
    {"name": "Sprite 1.5L", "price": 15000}
]

# Sneklar
snacks_products = [
    {"name": "Sirniy Palichka 50gr", "price": 10000},
    {"name": "Pista 10gr", "price": 10000},
    {"name": "Keshu 10gr", "price": 10000},
    {"name": "Bodom 10gr", "price": 10000},
    {"name": "Grenki 60gr", "price": 6000},
    {"name": "Grenki 90gr", "price": 10000},
    {"name": "Grenki 100gr", "price": 10000},
    {"name": "Chips Grizzly 110gr", "price": 14000},
    {"name": "Chips Grizzly 55gr", "price": 10000},
]

# Vodka (to'liq siz bergan ro'yxat)
vodka_products = {
    "0.25L": [
        {"name": "NAPOLEON 0.2L", "price": 15000},
        {"name": "PXT Vodka 0.25L", "price": 16000},
        {"name": "CALIBRE PULYA 0.25L", "price": 18000},
        {"name": "TPAKTИPЬ 0.2L", "price": 18000},
        {"name": "XO'JAYIN 0.25L", "price": 18000},
        {"name": "ЧЩЙХОНА 0.25L", "price": 19000},
        {"name": "PARLAMENT 0.25L", "price": 19000},
        {"name": "CAMOBAP 0.25L", "price": 19000},
        {"name": "MAGNAT 0.375L", "price": 19000},
        {"name": "ARCHA 0.25L", "price": 19000},
        {"name": "ЧЁТКАЯ 0.25L", "price": 20000},
        {"name": "БEЛЫЙ AMYP 0.25L", "price": 21000},
        {"name": "AЛATOO BANKA 0.25L", "price": 21000},
        {"name": "TOSHKENT MAXSUS 1867 0.25L", "price": 22000},
        {"name": "МЕЛНЬНИЦА 0.25L", "price": 22000},
        {"name": "ORGANIC 0.25L", "price": 24000},
        {"name": "PREMIUM VODKA 0.25L", "price": 24000},
        {"name": "NALEYKA 0.25L", "price": 24000},
        {"name": "DIKAYA UTKA PLATINUM 0.25L", "price": 25000},
        {"name": "DIKAYA UTKA PREMIUM 0.25L", "price": 25000}, 
        {"name": "АМБАРНАЯ SKY 0.2L", "price": 30000},
        {"name": "TUNDRA 0.25L", "price": 35000},
    ],
    "0.5L": [
        {"name": "Royal Elite 0.5L", "price": 71000},
        {"name": "Bali 0.5L", "price": 42000},
        {"name": "IDEAL 0.5L", "price": 65000},
        {"name": "OXXO Vodka 0.5L", "price": 48000},
        {"name": "OK ОЛТИН 0.5L", "price": 78000},
        {"name": "VODKA РАХМАТ 0.5L", "price": 30000},
        {"name": "ARCHA 0.5L", "price": 34000},
        {"name": "ЧОЙХОНА 0.5L", "price": 34000},
        {"name": "TOP MOUNT 0.5L", "price": 15000},
        {"name": "ALFA N1 0.5L", "price": 62000},
        {"name": "O'ZBEKONA 0.5L", "price": 50000},
        {"name": "QARAW 0.5L", "price": 46000},
        {"name": "ЗЕЛЁНЯ МАРКА 0.5L", "price": 60000},
        {"name": "ДОМАШНИЙ ДОКТОР ВОДКА 0.5L", "price": 58000},
        {"name": "ЛЕДНИК ВОДКА 0.5L", "price": 63000},
        {"name": "КОНОПЛЯНКА ВОДКА 0.5L", "price": 58000},
        {"name": "ЦАРЬ ВОДКА 0.5L", "price": 63000},
        {"name": "ЦАРСКАЯ ВОДКА 0.5L", "price": 54000},
        {"name": "BERINGOFF 0.5L", "price": 72000},
        {"name": "KALASHNIKOV ВОДКА 0.5L", "price": 63000},
        {"name": "E-FACTOR 0.5L", "price": 64000},
        {"name": "АМБАРНАЯ SKY 0.5L", "price": 58000},
        {"name": "TUNDRA 0.5L", "price": 62000},
        {"name": "ЧЁТКАЯ ORGANIK 0.5L", "price": 37000},
        {"name": "ЧЁТКАЯ GOLD 0.5L", "price": 51000},
        {"name": "AURUM 0.5L", "price": 79000},
        {"name": "ТОШКЕНТ ОКШОМ 0.5L", "price": 50000},
        {"name": "MAGNAT 0.5L", "price": 25000},
        {"name": "EXLUSIVE 0.5L", "price": 36000},
        {"name": "1867 0.5L", "price": 50000},
        {"name": "N1 VODKA 0.5L", "price": 44000},
        {"name": "VODKA РУССКАЯ 0.5L", "price": 32000},
        {"name": "STOLITSA VODKA 0.5L", "price": 38000},
        {"name": "CALLIBRE PULYA 0.5L", "price": 31000},
        {"name": "БЕЛОЕ ЗОЛОТО 0.5L", "price": 68000},
        {"name": "МЕЛНЬНИЦА 0.5L", "price": 54000},
        {"name": "NALEYKA 0.5L", "price": 50000},
        {"name": "DIKAYA UTKA ORGANIC 0.5L", "price": 46000},
        {"name": "CRYSTAL ICE VODKA 0.5L", "price": 54000},
        {"name": "ZERNOFF GOLLD VODKA 0.5L", "price": 60000},
        {"name": "ТОШКЕНТСКАЯ ПШЕНИЧНАЯ 0.5L", "price": 46000},
        {"name": "ONIX 0.5L", "price": 39000},
        {"name": "AЛATOO 0.5L", "price": 39000},
    ],
    "0.7L": [
        {"name": "Royal Elite 0.7L", "price": 93000},
        {"name": "Bali 0.7L", "price": 41000},
        {"name": "IDEAL 0.7L", "price": 46000},
        {"name": "OXXO 0.7L", "price": 48000},
        {"name": "OK ОЛТИН 0.7L", "price": 98000},
        {"name": "TOSHKENT MAXSUS 1867 0.7L", "price": 63000},
        {"name": "ARCHA 0.7L", "price": 45000},
        {"name": "ЧОЙХОНА 0.7L", "price": 45000},
        {"name": "TOP MAUNT 0.7L", "price": 210000},
        {"name": "ALFA N1 0.7L", "price": 80000},
        {"name": "NEW UZBEKISTAN 0.7L", "price": 92000},
        {"name": "NEW UZBEKISTAN GOLD 0.7L", "price": 206000},
        {"name": "KAPATAY 0.7L", "price": 60000},
        {"name": "ЦАРЬ ВОДКА 0.7L", "price": 78000},
        {"name": "KALASHNIKOV ВОДКА 0.7L", "price": 82000},
        {"name": "ZING 0.7L", "price": 130000},
        {"name": "E-FACTOR 0.7L", "price": 80000},
        {"name": "АМБАРНАЯ SKY 0.7L", "price": 81000},
        {"name": "TUNDRA 0.7L", "price": 79000},
        {"name": "ЧЁТКАЯ ORGANIK 0.7L", "price": 48000},
        {"name": "ЧЁТКАЯ GOLD 0.7L", "price": 62000},
        {"name": "YANGI O'ZBEKISTON 0.7L", "price": 90000},
        {"name": "ТОШКЕНТ ОКШОМ 0.7L", "price": 66000},
        {"name": "MAGNAT 0.7L", "price": 38000},
        {"name": "EXLUSIVE 0.7L", "price": 48000},
        {"name": "1867 0.7L", "price": 67000},
        {"name": "TAЛKA 0.7L", "price": 88000},
        {"name": "БЕЛОЕ ЗОЛОТО 0.7L", "price": 86000},
        {"name": "МЕЛНЬНИЦА 0.7L", "price": 54000},
        {"name": "NALEYKA 0.7L", "price": 67000},
        {"name": "DIKAYA UTKA PREMIUM 0.7L", "price": 57000},
    ],
    "1L": [
        {"name": "Bali 1L", "price": 58000},
        {"name": "IDEAL 1L", "price": 62000},
        {"name": "OXXO 1L", "price": 67000},
        {"name": "TOSHKENT MAXSUS 1867 1L", "price": 86000},
        {"name": "VODKA KATTA PAXMAT 1L", "price": 68000},
        {"name": "OK ОЛТИН 1L", "price": 121000},
        {"name": "ARCHA 1L", "price": 62000},
        {"name": "ЧОЙХОНА 1L", "price": 63000},
        {"name": "O'ZBEKONA 1L", "price": 75000},
        {"name": "KAPATY 1L", "price": 116000},
        {"name": "ЗЕЛЁНЯ МАРКА 1L", "price": 116000},
        {"name": "КОНОПЛЯНКА ВОДКА 1L", "price": 108000},
        {"name": "ЦАРЬ ВОДКА 1L", "price": 111000},
        {"name": "АМБАРНАЯ SKY 1L", "price": 108000},
        {"name": "TUNDRA 1L", "price": 108000},
        {"name": "ЧЁТКАЯ ORGANIK 1L", "price": 67000},
        {"name": "ТОШКЕНТ ОКШОМ 1L", "price": 90000},
        {"name": "EXLUSIVE 1L", "price": 67000},
        {"name": "TAЛKA 1L", "price": 120000},
        {"name": "БЕЛОЕ ЗОЛОТО 1L", "price": 107000},
        {"name": "МЕЛНЬНИЦА 1L", "price": 68000},
        {"name": "NALEYKA 1L", "price": 95000},
        {"name": "DIKAYA UTKA PREMIUM 1L", "price": 75000},
        {"name": "DIKAYA UTKA PLATINUM 1L", "price": 75000},
        {"name": "DIKAYA UTKA ORGANIC 1L", "price": 77000},
    ]
}

# Vino
vino_products = [
    {"name": "CAMAPKAND 0.75L", "price": 43000},
    {"name": "KABKAЗCKOE ЗATOЛЬE 0.75L", "price": 43000},
    {"name": "PORTO 53 0.45L", "price": 22000},
]

# Viski
viski_products = [
    {"name": "ДЖОН БЛЕЙК 5ЛЕТ 0.5L", "price": 130000},
    {"name": "ЗАМОК ЛАМБРОН 3 ЛЕТ 0.5L", "price": 130000},
]

# Konyak
konyak_products = [
    {"name": "TOSHKENT EXTRA OLD XO 0.5L", "price": 105000},
    {"name": "O'ZBEKISTON 0.5L", "price": 85000},
    {"name": "GLORIA 0.7L", "price": 51000},
    {"name": "ELSUN SAMARKAND 0.5L", "price": 38000},
    {"name": "ФPAYЦУЗKИЙ STAHДAPT 0.5L", "price": 32000},
    {"name": "ФPAYЦУЗKИЙ STAHДAPT 0.25L", "price": 18000},
    {"name": "SAMARQAND 0.25L", "price": 18000},
    {"name": "ФPAYЦУЗKИЙ STAHДAPT 0.375L", "price": 28000},
    {"name": "O'ZBEKISTON 0.1L", "price": 17000},
    {"name": "NAPOLEON 0.25L", "price": 38000},
    {"name": "ALEKSANDRIYA 0.5L", "price": 36000},
    {"name": "ELSUN CAMAPKANД banka 0.45L ", "price": 30000},
]

# -----------------------
#  FOYDALANUVCHI MA'LUMOTLARI
# -----------------------
user_carts = {}       # user_id -> list of product dicts
user_phone = {}       # user_id -> phone string
user_lang = {}        # user_id -> "uz"/"ru"/"en"

# -----------------------
#  MESSAGE TEMPLATES (uz/ru/en)
# -----------------------
MESS = {
    "choose_lang": {
        "uz": "Tilni tanlang:",
        "ru": "Выберите язык:",
        "en": "Choose language:"
    },
    "send_phone": {
        "uz": "Iltimos telefon raqamingizni yuboring (📞 tugmasi orqali).",
        "ru": "Пожалуйста, отправьте номер телефона (через кнопку 📞).",
        "en": "Please send your phone number (use the 📞 button)."
    },
    "phone_received": {
        "uz": "Telefon raqamingiz qabul qilindi! Katalogdan tanlang.",
        "ru": "Ваш номер телефона принят! Выберите категорию.",
        "en": "Your phone number has been received! Choose from the catalog."
    },
    "cart_empty": {
        "uz": "Savat bo'sh.",
        "ru": "Корзина пуста.",
        "en": "Your cart is empty."
    },
    "added": {
        "uz": "savatga qo'shildi!",
        "ru": "добавлено в корзину!",
        "en": "added to cart!"
    },
    "removed": {
        "uz": "savatdan olib tashlandi!",
        "ru": "удалено из корзины!",
        "en": "removed from cart!"
    },
    "checkout_prompt": {
        "uz": "To'lov uchun pastdagi ma'lumotlarga o'ting va keyin screenshot yuboring.",
        "ru": "Для оплаты используйте указанные данные и отправьте скриншот.",
        "en": "Use the payment info below and send a screenshot after payment."
    },
    "admin_contact": {
        "uz": f"Admin bilan bog'lanish: {ADMIN_PHONE}",
        "ru": f"Связаться с админом: {ADMIN_PHONE}",
        "en": f"Contact admin: {ADMIN_PHONE}"
    }
}

# -----------------------
#  KEYBOARDS
# -----------------------
def language_keyboard():
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row("🇺🇿 Uzbek", "🇷🇺 Русский", "🇬🇧 English")
    return kb

def main_menu_markup(lang):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    if lang == "uz":
        kb.row("🍸 Vodka", "🍺 Pivo")
        kb.row("🥤 Ichimliklar", "🍟 Sneklar")
        kb.row("🍷 Vino", "🥃 Konyak", "🥂 Viski")
        kb.row("🛒 Savat", "💳 To'lov")
        kb.row("📞 Admin bilan bog'lanish")
    elif lang == "ru":
        kb.row("🍸 Водка", "🍺 Пиво")
        kb.row("🥤 Напитки", "🍟 Снеки")
        kb.row("🍷 Вино", "🥃 Коньяк", "🥂 Виски")
        kb.row("🛒 Корзина", "💳 Оплата")
        kb.row("📞 Связаться с админом")
    else:
        kb.row("🍸 Vodka", "🍺 Beer")
        kb.row("🥤 Drinks", "🍟 Snacks")
        kb.row("🍷 Wine", "🥃 Cognac", "🥂 Whisky")
        kb.row("🛒 Show Cart", "💳 Checkout")
        kb.row("📞 Contact Admin")
    return kb

def products_inline_markup(products_list):
    # Inline keyboard: har product uchun tugma (name - price)
    kb = types.InlineKeyboardMarkup(row_width=1)
    for p in products_list:
        cb = f"add|{p['name']}"
        kb.add(types.InlineKeyboardButton(f"{p['name']} — {p['price']} so'm", callback_data=cb))
    return kb

def vodka_sizes_markup(lang):
    kb = types.InlineKeyboardMarkup(row_width=2)
    for size in vodka_products.keys():
        cb = f"vodka_size|{size}"
        kb.add(types.InlineKeyboardButton(size, callback_data=cb))
    return kb

# -----------------------
#  HELPERS
# -----------------------
def find_product_by_name(name):
    # barcha kategoriyalardan izlaydi va product dict qaytaradi yoki None
    pools = []
    pools += pivo_products
    pools += drinks_products
    pools += snacks_products
    pools += vino_products
    pools += viski_products
    pools += konyak_products
    for sub in vodka_products.values():
        pools += sub
    for p in pools:
        if p['name'] == name:
            return p
    return None

def get_user_lang(user_id):
    return user_lang.get(user_id, "uz")

# -----------------------
#  HANDLERS
# -----------------------
@bot.message_handler(commands=['start', 'help'])
def cmd_start(message):
    user_id = message.chat.id
    # so'rov: til tanlash
    bot.send_message(user_id, MESS["choose_lang"]["en"] + " / " + MESS["choose_lang"]["ru"] + " / " + MESS["choose_lang"]["uz"], reply_markup=language_keyboard())

@bot.message_handler(func=lambda m: m.text in ["🇺🇿 Uzbek", "🇷🇺 Русский", "🇬🇧 English"])
def handler_lang_select(message):
    user_id = message.chat.id
    if message.text == "🇺🇿 Uzbek":
        user_lang[user_id] = "uz"
    elif message.text == "🇷🇺 Русский":
        user_lang[user_id] = "ru"
    else:
        user_lang[user_id] = "en"
    lang = user_lang[user_id]
    # soʻng telefon so'rash
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("📞 Telefon raqamni yuborish", request_contact=True))
    bot.send_message(user_id, MESS["send_phone"][lang], reply_markup=kb)

@bot.message_handler(content_types=['contact'])
def handle_contact(message):
    user_id = message.chat.id
    contact = message.contact
    phone = contact.phone_number
    user_phone[user_id] = phone
    lang = get_user_lang(user_id)
    bot.send_message(user_id, MESS["phone_received"][lang], reply_markup=main_menu_markup(lang))
    # adminlarga xabar
    username = message.from_user.username or message.from_user.first_name or str(user_id)
    for admin in ADMIN_IDS:
        try:
            bot.send_message(admin, f"📞 @{username} telefon raqami: {phone}")
        except Exception as e:
            # agar adminga xabar jo'natib bo'lmasa, davom etamiz
            pass

# --- Menu message handler ---
@bot.message_handler(func=lambda m: True)
def main_menu_handler(message):
    user_id = message.chat.id
    text = message.text
    lang = get_user_lang(user_id)

    # Uzbek variants
    if text in ["🍸 Vodka", "🍸 Водка", "🍸 Vodka"]:
        bot.send_message(user_id, "Vodka hajmini tanlang:" if lang=="uz" else ("Выберите размер:" if lang=="ru" else "Choose vodka size:"), reply_markup=vodka_sizes_markup(lang))
        return

    # Pivo
    if text in ["🍺 Pivo", "🍺 Пиво", "🍺 Beer"]:
        kb = products_inline_markup(pivo_products)
        bot.send_message(user_id, ("Pivo katalogi:" if lang=="uz" else ("Каталог пива:" if lang=="ru" else "Beer catalog:")), reply_markup=kb)
        return

    # Ichimliklar / Drinks
    if text in ["🥤 Ichimliklar", "🥤 Напитки", "🥤 Drinks"]:
        kb = products_inline_markup(drinks_products)
        bot.send_message(user_id, ("Ichimliklar:" if lang=="uz" else ("Напитки:" if lang=="ru" else "Drinks:")), reply_markup=kb)
        return

    # Sneklar / Snacks
    if text in ["🍟 Sneklar", "🍟 Снеки", "🍟 Snacks"]:
        kb = products_inline_markup(snacks_products)
        bot.send_message(user_id, ("Sneklar:" if lang=="uz" else ("Снеки:" if lang=="ru" else "Snacks:")), reply_markup=kb)
        return

    # Vino / Wine
    if text in ["🍷 Vino", "🍷 Вино", "🍷 Wine"]:
        kb = products_inline_markup(vino_products)
        bot.send_message(user_id, ("Vino:" if lang=="uz" else ("Вино:" if lang=="ru" else "Wine:")), reply_markup=kb)
        return

    # Viski / Whisky
    if text in ["🥂 Viski", "🥂 Виски", "🥂 Whisky"]:
        kb = products_inline_markup(viski_products)
        bot.send_message(user_id, ("Viski:" if lang=="uz" else ("Виски:" if lang=="ru" else "Whisky:")), reply_markup=kb)
        return

    # Konyak / Cognac
    if text in ["🥃 Konyak", "🥃 Коньяк", "🥃 Cognac"]:
        kb = products_inline_markup(konyak_products)
        bot.send_message(user_id, ("Konyak:" if lang=="uz" else ("Коньяк:" if lang=="ru" else "Cognac:")), reply_markup=kb)
        return

    # Show cart
    if text in ["🛒 Savat", "🛒 Корзина", "🛒 Show Cart"]:
        send_cart(user_id)
        return

    # Checkout / To'lov
    if text in ["💳 To'lov", "💳 Оплата", "💳 Checkout", "💳 To'lov qilish"]:
        do_checkout(user_id)
        return

    # Admin contact
    if text in ["📞 Admin bilan bog'lanish", "📞 Связаться с админом", "📞 Contact Admin", "Admin bilan bog'lanish"]:
        bot.send_message(user_id, MESS["admin_contact"][lang], reply_markup=main_menu_markup(lang))
        return

    # Default: show main menu
    bot.send_message(user_id, ("Iltimos menyudan tanlang." if lang=="uz" else ("Пожалуйста, выберите в меню." if lang=="ru" else "Please choose from the menu.")), reply_markup=main_menu_markup(lang))

# --- Callback query handler (add to cart, vodka size) ---
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    data = call.data
    user_id = call.from_user.id
    lang = get_user_lang(user_id)

    # vodka size selected -> show products of that size
    if data.startswith("vodka_size|"):
        size = data.split("|",1)[1]
        products_list = vodka_products.get(size, [])
        if not products_list:
            bot.answer_callback_query(call.id, ("Mahsulot topilmadi." if lang=="uz" else ("Товар не найден." if lang=="ru" else "No products found.")))
            return
        kb = products_inline_markup(products_list)
        bot.send_message(user_id, (f"Vodka — {size}:" if lang=="uz" else (f"Водка — {size}:" if lang=="ru" else f"Vodka — {size}:")), reply_markup=kb)
        bot.answer_callback_query(call.id)
        return

    # add to cart
    if data.startswith("add|"):
        pname = data.split("|",1)[1]
        product = find_product_by_name(pname)
        if not product:
            bot.answer_callback_query(call.id, ("Mahsulot topilmadi." if lang=="uz" else ("Товар не найден." if lang=="ru" else "Product not found.")))
            return
        user_carts.setdefault(user_id, []).append(product)
        total = sum(p['price'] for p in user_carts[user_id])
        bot.send_message(user_id, f"✅ {pname} {MESS['added'][lang]}\n💰 Jami: {total} so'm", reply_markup=main_menu_markup(lang))
        bot.answer_callback_query(call.id, "Added")
        return

    # remove from cart (callback format: remove|index)
    if data.startswith("remove|"):
        idx_str = data.split("|",1)[1]
        try:
            idx = int(idx_str)
        except:
            bot.answer_callback_query(call.id, "Error")
            return
        cart = user_carts.get(user_id, [])
        if 0 <= idx < len(cart):
            removed = cart.pop(idx)
            bot.send_message(user_id, f"🗑️ {removed['name']} — {MESS['removed'][lang]}", reply_markup=main_menu_markup(lang))
        else:
            bot.answer_callback_query(call.id, ("Noto'g'ri indeks." if lang=="uz" else ("Неверный индекс." if lang=="ru" else "Invalid index.")))
        bot.answer_callback_query(call.id)
        return

    bot.answer_callback_query(call.id, "")  # default

# -----------------------
#  CART / CHECKOUT
# -----------------------
def send_cart(user_id):
    lang = get_user_lang(user_id)
    cart = user_carts.get(user_id, [])
    if not cart:
        bot.send_message(user_id, MESS["cart_empty"][lang], reply_markup=main_menu_markup(lang))
        return
    total = sum(item['price'] for item in cart)
    lines = []
    for i, item in enumerate(cart):
        lines.append(f"{i+1}. {item['name']} - {item['price']} so'm")
    text = "🛒 Savat:\n" + "\n".join(lines) + f"\n\n💰 Jami: {total} so'm"
    # Inline buttons: remove per item
    kb = types.InlineKeyboardMarkup(row_width=1)
    for i, item in enumerate(cart):
        kb.add(types.InlineKeyboardButton(f"❌ Olib tashla: {item['name']}", callback_data=f"remove|{i}"))
    # add checkout button
    kb.add(types.InlineKeyboardButton(("💳 To'lov" if lang=="uz" else ("💳 Оплата" if lang=="ru" else "💳 Checkout")), callback_data="do_checkout"))
    bot.send_message(user_id, text, reply_markup=kb)

def do_checkout(user_id):
    lang = get_user_lang(user_id)
    if user_id not in user_phone:
        kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
        kb.add(types.KeyboardButton("📞 Telefon raqamni yuborish", request_contact=True))
        bot.send_message(user_id, MESS["send_phone"][lang], reply_markup=kb)
        return
    cart = user_carts.get(user_id, [])
    if not cart:
        bot.send_message(user_id, MESS["cart_empty"][lang], reply_markup=main_menu_markup(lang))
        return
    total = sum(item['price'] for item in cart)
    lines = "\n".join([f"{i+1}. {x['name']} - {x['price']} so'm" for i,x in enumerate(cart)])
    payment_text = f"🛒 Savat:\n{lines}\n\n💰 Jami: {total} so'm\n\n💳 Karta orqali to'lov:\n{CARD_NUMBER}\n{CARD_OWNER}\n\n{MESS['checkout_prompt'][lang]}\n\n{MESS['admin_contact'][lang]}"
    bot.send_message(user_id, payment_text, reply_markup=main_menu_markup(lang))

# Handle inline checkout callback (if user pressed inline checkout button in cart)
@bot.callback_query_handler(func=lambda call: call.data == "do_checkout")
def callback_checkout(call):
    user_id = call.from_user.id
    do_checkout(user_id)
    bot.answer_callback_query(call.id)

# -----------------------
#  PHOTO (screenshot) handler
# -----------------------
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    user_id = message.chat.id
    cart = user_carts.get(user_id, [])
    total = sum(item['price'] for item in cart)
    username = message.from_user.username or message.from_user.first_name or str(user_id)
    # save screenshot locally (ixtiyoriy)
    try:
        user_folder = os.path.join("screenshots", f"user_{user_id}")
        os.makedirs(user_folder, exist_ok=True)
        file_info = bot.get_file(message.photo[-1].file_id)
        downloaded = bot.download_file(file_info.file_path)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = os.path.join(user_folder, f"{timestamp}.jpg")
        with open(file_path, "wb") as f:
            f.write(downloaded)
    except Exception:
        file_path = None

    # notify admins with photo and cart
    products_text = "\n".join([f"{i+1}. {x['name']} - {x['price']} so'm" for i,x in enumerate(cart)]) or "—"
    for admin in ADMIN_IDS:
        try:
            bot.send_message(admin, f"📷 @{username} to'lov screenshot yubordi.\n\n🛒 Savat:\n{products_text}\n\n💰 Jami: {total} so'm\nTelefon: {user_phone.get(user_id,'—')}")
            # send photo (as file_id) to admin
            bot.send_photo(admin, message.photo[-1].file_id)
        except Exception:
            pass

    # reply to user
    lang = get_user_lang(user_id)
    bot.send_message(user_id, ("✅ To'lov qabul qilindi! Operator tez orada bog'lanadi." if lang=="uz" else ("✅ Платеж принят! Оператор скоро свяжется." if lang=="ru" else "✅ Payment received! Operator will contact you soon.")), reply_markup=main_menu_markup(lang))
    # clear cart
    user_carts[user_id] = []

# -----------------------
#  /cart command
# -----------------------
@bot.message_handler(commands=['cart'])
def command_cart(message):
    send_cart(message.chat.id)

# -----------------------
#  ERROR HANDLING / FALLBACK
# -----------------------
# (telebot library will show errors in console if any)
# -----------------------
#  START POLLING
# -----------------------
if __name__ == "__main__":
    print("Bot is starting...")
    try:
        bot.infinity_polling(timeout=60, long_polling_timeout=60)
    except Exception as e:
        print("Polling error:", e)
