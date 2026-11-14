import asyncio
import logging
import os
import uuid
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton, FSInputFile
import yt_dlp

TOKEN = "8601863874:AAEyez6U1TgOQUk9IXetzt-dRqTe9vpQMMA"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# محتوى ملف الكوكيز الشامل والموحد لكل المنصات (تيك توك، فيسبوك، إنستغرام، وتويتر)
COOKIES_CONTENT = """# Netscape HTTP Cookie File
# https://curl.haxx.se/rfc/cookie_spec.html
# This is a generated file! Do not edit.

# --- TikTok ---
.www.tiktok.com	TRUE	/	TRUE	1817716318	tiktok_webapp_theme_source	auto
.www.tiktok.com	TRUE	/	TRUE	1812671582	delay_guest_mode_vid	5
.tiktok.com	TRUE	/	TRUE	1825399000	_ttp	3IQomuaq56e05Yb1NIFKVziAf98
www.tiktok.com	FALSE	/	FALSE	1799572276	last_login_method	QRcode
www.tiktok.com	FALSE	/	FALSE	1819575836	living_user_id	531991646362
www.tiktok.com	FALSE	/	FALSE	1819712166	guest_mode_flag	1
.tiktok.com	TRUE	/	TRUE	1794274037	use_live_desktop_arch	edenx3
.tiktok.com	TRUE	/	TRUE	1807348318	tt_chain_token	cdrhwS2pyXKS+mIqxcKqJw==
.tiktok.com	TRUE	/	TRUE	0	tt_csrf_token	QDZPSuLq-TmRKchlUcffhEPt48TR0oEJWErI
.www.tiktok.com	TRUE	/	TRUE	1817716318	tiktok_webapp_theme	light
www.tiktok.com	FALSE	/	FALSE	1791882271	tt_ticket_guard_has_set_public_key	1
.www.tiktok.com	TRUE	/	TRUE	1792400908	perf_feed_cache	{%22expireTimestamp%22:0%2C%22itemIds%22:[%227682769332027264273%22%2C%227695294784918899981%22%2C%22%22]}
.www.tiktok.com	TRUE	/	FALSE	0	passport_fe_beating_status	true
.tiktok.com	TRUE	/	TRUE	0	s_v_web_id	verify_mv5156u1_LNgQ21UR_EVtQ_4JoF_8Cug_UcuyiRsJo7cp
www.tiktok.com	FALSE	/	FALSE	1807348117	g_state	{"i_l":0,"i_ll":1791796117965,"i_b":"yL4Ijp/q0c33xnx5aH3JnvxelGmakDzAPKRyr1KXQ7g","i_e":{"enable_itp_optimization":24},"i_et":1791796117965}
.tiktok.com	TRUE	/	FALSE	1823332275	d_ticket	92da6a544490557a5934501812c9208eda677
.tiktok.com	TRUE	/	TRUE	1796980277	multi_sids	7695705935810298900%3A4916eaf1caa6b32f40788744ac4e3ac8
.tiktok.com	TRUE	/	TRUE	1796980277	cmpl_token	AgQYAPMv_hfkTtK68k1h7-RdLfAeM2fV3f-SpGCkNZM
.tiktok.com	TRUE	/	TRUE	1822900277	sid_guard	8fc2bcefb967a28a8fb0395ebf532b4c%7C1791796274%7C15552000%7CSat%2C+10-Apr-2027+09%3A11%3A14+GMT
.tiktok.com	TRUE	/	TRUE	1807348277	uid_tt	497fe3f6383befef683a235a2df916205cd6621d24a89adb7694d4a62917a300
.tiktok.com	TRUE	/	TRUE	1807348277	uid_tt_ss	497fe3f6383befef683a235a2df916205cd6621d24a89adb7694d4a62917a300
.tiktok.com	TRUE	/	TRUE	1807348277	sid_tt	8fc2bcefb967a28a8fb0395ebf532b4c
.tiktok.com	TRUE	/	TRUE	1807348277	sessionid	8fc2bcefb967a28a8fb0395ebf532b4c
.tiktok.com	TRUE	/	TRUE	1807348277	sessionid_ss	8fc2bcefb967a28a8fb0395ebf532b4c
.tiktok.com	TRUE	/	TRUE	1807348277	tt_session_tlb_tag	sttt%7C1%7Cj8K877lnooqPsDlev1MrTP_________QUQ7ZDY1kDwX7yS-TH6Zqfj5qSlgTtMwsbKrflG04_Z8%3D
.tiktok.com	TRUE	/	TRUE	1807348277	sid_ucp_v1	1.0.1-KDQ1NWJmMDZiZTA4MTQ1MGU4ZTNiOWI0NGYyYTQ5MDcyNmJiZWY1MGEKIgiUiNq-5vio5moQssiy1gYYswsgDDDex7LWBjgHQPQHSAQQAxoDc2cxIiA4ZmMyYmNlZmI5NjdhMjhhOGZiMDM5NWViZjUzMmI0YzJOCiC2VCIDe5oA_BAqtMI0wiO6XhsdL-v54Gi-Hz6kT8oruxIgPyx8KsVp9wYdk1Ci_ySTUHbmy2nkhizga69tG5sK20EYAiIGdGlrdG9r
.tiktok.com	TRUE	/	TRUE	1807348277	ssid_ucp_v1	1.0.1-KDQ1NWJmMDZiZTA4MTQ1MGU4ZTNiOWI0NGYyYTQ5MDcyNmJiZWY1MGEKIgiUiNq-5vio5moQssiy1gYYswsgDDDex7LWBjgHQPQHSAQQAxoDc2cxIiA4ZmMyYmNlZmI5NjdhMjhhOGZiMDM5NWViZjUzMmI0YzJOCiC2VCIDe5oA_BAqtMI0wiO6XhsdL-v54Gi-Hz6kT8oruxIgPyx8KsVp9wYdk1Ci_ySTUHbmy2nkhizga69tG5sK20EYAiIGdGlrdG9r
.tiktok.com	TRUE	/	FALSE	1807348277	store-idc	alisg
.tiktok.com	TRUE	/	FALSE	1807348277	store-country-code	dz
.tiktok.com	TRUE	/	FALSE	1807348277	store-country-code-src	uid
.tiktok.com	TRUE	/	FALSE	1807348277	tt-target-idc	alisg
.tiktok.com	TRUE	/	FALSE	1823332320	tt-target-idc-sign	Ou-uKXQqPxN5l85p53eEX4xsa7qdppZcT0jqZamlegeSUozXUgUbs9_Ps0rPEjRIHLv4UV3zwLHXD77Afae0k-0EbvEqCoKcgdkN1e5qi8mOXGqy5M8QIwgnC1hr77mIwv7J_kPWzlaiPhod_PTlILSJlUHHgl_lBsnldA6PHN3YZdQ_xVcf7LJ4uBMHuEEPJZm-yVowIVDCXxSf-L7_AnwyAZq6ngCeA743He800gY5-9--68AJfnoAMDsoS-gTpaZFv2pTEHE2GBbg5lrDggpjs7ePsAUnJh_Bb-t37Z0oeblPwXogJGEObmWKthyNUvppHABEntjcvoZqumlP5eX4PPq079naQQVj00sy3PhVOxZ3ICl4gYeFaOlWZ86pHFReYIjYAns7j6lCQLN2ZqwsrcWzElCeioDXaHjRsJityJlxEdPg8WKx5ztu6PIGbBib7JQtnbRCdZ8zZiwF3NgpIxz8QFVD9V8o9DQpP_8bI7-UltBwoaghw4jTbGe5
.tiktok.com	TRUE	/	TRUE	1823332319	ttwid	1%7C-lgyXLklSa6kmMMSR3gbZCwMYGWHSu5RdvWad5La-os%7C1791796317%7Cede47c9262ff1b9f7d110310ff1c9bb2cd56f014ac08c7091e9973d598e784a6
.tiktok.com	TRUE	/	TRUE	1792660322	msToken	cCFtXP0g7vcoU9_brI7SvBq39zL6XX0hvjpO6vosMv2-0ZHvUFu_wfvU61rjOQqgi_ZVr3foVQ-g87W2F4UPvphv7klUvd1ENqWBCeWnVCH7pujCO1cunCY4u1oFVuFD9OhKBStUllKIKJT5WNZaLAvPdBaOGqcD
www.tiktok.com	FALSE	/	FALSE	1799572322	msToken	cCFtXP0g7vcoU9_brI7SvBq39zL6XX0hvjpO6vosMv2-0ZHvUFu_wfvU61rjOQqgi_ZVr3foVQ-g87W2F4UPvphv7klUvd1ENqWBCeWnVCH7pujCO1cunCY4u1oFVuFD9OhKBStUllKIKJT5WNZaLAvPdBaOGqcD
.tiktok.com	TRUE	/	FALSE	1807348277	store-country-sign	MEIEDDqe9-AqYcZXdY-bvQQgwQLQaLAQ5vUMEJLYs46xUkxDMyZxUMz-fVJz9ht4J1YEEHbknyDNVQNWFd9zLmXwDz8
.tiktok.com	TRUE	/	FALSE	1823332330	odin_tt	6effc21f4de008b3d103a8324704d450308f9fdf67a16083a7aab798cd52b904eab24f75995ecfec31dc96c129e9133ed1e8a456f817854f1d6e3f9fc2e720dc77f83b78fe120fa14cb72383d9fc8b14

# --- Facebook ---
.facebook.com	TRUE	/	TRUE	1821308389	datr	5J1_anReXSwA-CnWwh-wr7r9
.facebook.com	TRUE	/	TRUE	1821308392	ps_l	1
.facebook.com	TRUE	/	TRUE	1821308392	ps_n	1
.facebook.com	TRUE	/	TRUE	1826359292	sb	551_as34sLb4N06ThhJ15-rA
.facebook.com	TRUE	/	TRUE	1792182390	locale	en_US
.facebook.com	TRUE	/	TRUE	1792404133	wd	1920x953
.facebook.com	TRUE	/	TRUE	1823335322	c_user	61595244664429
.facebook.com	TRUE	/	TRUE	1823335322	xs	31%3AzcpFVLQZFHEUwQ%3A2%3A1791799289%3A-1%3A-1%3A%3AAcztmQUF38mnfQTruTcHZqRLsi6nWaKggENv5tTUxA
.facebook.com	TRUE	/	TRUE	1799575325	fr	1G2j5fItifxZ7sDhY.AWet-Z-MTVKQfrfBOYYmBBY6DF4W_CIY487zl_Br1eLvoZMoMsY.BqzLAT..AAA.0.0.BqzLAb.AWcbsLlytnQ5YNNRo9d518o_CeY
.facebook.com	TRUE	/	TRUE	0	presence	C%7B%22t3%22%3A%5B%5D%2C%22utc3%22%3A1791799333564%2C%22v%22%3A1%7D

# --- Instagram ---
.instagram.com	TRUE	/	TRUE	1821225873	datr	j1t-auulHzdm_LAk-ymsMvND
.instagram.com	TRUE	/	TRUE	1818201873	ig_did	9302E6EE-2BDB-4B5D-A0E7-A52D9645E630
.instagram.com	TRUE	/	TRUE	1821225873	mid	an5bjwALAAEy_5OjOrO90bfnzkTW
.instagram.com	TRUE	/	TRUE	1822110195	ps_l	1
.instagram.com	TRUE	/	TRUE	1822110195	ps_n	1
.instagram.com	TRUE	/	TRUE	1792403898	wd	1920x953
.instagram.com	TRUE	/	TRUE	1799575102	ds_user_id	20956877812
.instagram.com	TRUE	/	TRUE	1823335090	sessionid	20956877812%3AKzyHud8KVOUqmW%3A20%3AAYlxIIf1u3se2CjuZbU7LgAYjgVAYIJiTt62p54FUQ
.instagram.com	TRUE	/	TRUE	1826359102	csrftoken	7CBxVfKDI66brFQ0tEFFheQed3TO5Ntk
.instagram.com	TRUE	/	TRUE	0	rur	LDC%2C17841421054369609%2C1793008700%3A01ff15b9c7cd21af7fddb5700cfbf6f39915387a941b526193ccbe5065f0bb8326b296f3

# --- Twitter (X) ---
.x.com	TRUE	/	TRUE	1821229081	personalization_id	"v1_JrciTX7x4Hpuay/7ePoD1A=="
x.com	FALSE	/	FALSE	1826359164	__cuid	b195bcec-fb60-4039-b193-8c97a3a4df94
.x.com	TRUE	/	FALSE	1826359164	__cuid	b195bcec-fb60-4039-b193-8c97a3a4df94
x.com	FALSE	/	FALSE	1803519364	g_state	{"i_l":0,"i_ll":1787967364159,"i_b":"3i+YpMD7OPQ9Ji6oiNt4jc6ekqDAGrTdCZaHy7gQKVk","i_e":{"enable_itp_optimization":24},"i_et":1787967364159}
x.com	FALSE	/	FALSE	0	lang	en
.x.com	TRUE	/	TRUE	1826359151	ads_prefs	"HBERAAA="
.x.com	TRUE	/	TRUE	1826359165	auth_multi	"1931345846999683072:759af72537ef10420f7f5fe90597eb983346b671"
.x.com	TRUE	/	TRUE	1826359151	auth_token	39fe169aebd53aadc4d27918fdc8d11618d58943
.x.com	TRUE	/	TRUE	1826359164	guest_id_ads	v1%3A179179914926070898
.x.com	TRUE	/	TRUE	1826359164	guest_id_marketing	v1%3A179179914926070898
.x.com	TRUE	/	TRUE	1826359151	guest_id	v1%3A179179914926070898
.x.com	TRUE	/	TRUE	1823335164	twid	u%3D1441353683409723393
.x.com	TRUE	/	TRUE	1826359151	ct0	aca264cc16e4e9b10650de103f6a53b7b510e018203640542c17a17026fe07684403586d54b3e8f35d5827625081c8dc36f9d305fe5c828dce5efc2a33612554c09d0ce94c5c32d29eafa457b4dcc8ac
.x.com	TRUE	/	TRUE	1791800964	__cf_bm	QVlqEJRuX_qwfeSPtNVBsaBDcyE_HfgepetrHSjR0HE-1791799162.4500017-1.0.1.1-eSJx8z0XpoFuXwv972h.y7.iO1.8ZXARd8FO9dKVT9CcK_z6XUqGFvZlcSxalNZtD7A5Js2jqasuKnX32P.YBg.XTrcjpzUlHSUQT91hecjmkpBwzbshVOwQdv6CoiZ5
.x.com	TRUE	/	TRUE	1823335164	cf_clearance	_kq9Vv6E0giutvEK47zmjWQYx_SVXpWXyM2wehKSw04-1791799162-1.2.1.1-XMqfYva39HvZniJAdBaLm7XkSiz.sccx9WMSROUpszfra1OI7AC26AglwO7IcZBZGQEauwJ2gBEvFTqLrGe3DypM4gd5J36KJAgnwieYb4XRX7zPCW3Nx_KWceW72wBHUJ2y.9zTkIWOK0jHm3NO.K9RwCTjMrDxa.0GG0bfw0PBjjLKVS_gg_ObdB92z.LYBrZF4qGZ7TUem2Rs6p5ATAm3s1KVlfxk218vnhgrWYke4YrziZVyj7PRqGUdWqg7MLE8g18LCIKhLJB0Q_wKBCMZkedke9q5DKuT2DEwdKJkcYDdJiJQmya2BbIKCiQw36NX_hak62CKTWJ56xBPfC20BP1UmVE5pkKPke96LTI"""

def create_cookie_file():
    with open("cookies.txt", "w", encoding="utf-8") as f:
        f.write(COOKIES_CONTENT)

create_cookie_file()

user_links = {}

def get_options_keyboard():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="➕ إضافة رابط آخر", callback_data="add_more"),
            InlineKeyboardButton(text="📥 تحميل الكل", callback_data="download_all")
        ]
    ])
    return keyboard

@dp.message(F.text)
async def handle_text(message: Message):
    text = message.text.strip()
    chat_id = message.chat.id
    
    if "http" in text:
        if chat_id not in user_links:
            user_links[chat_id] = []
            
        user_links[chat_id].append(text)
        count = len(user_links[chat_id])
        
        await message.answer(
            f"✅ تم حفظ الرابط بنجاح! (الروابط الحالية في القائمة: {count})\n\n"
            "ماذا تريد أن تفعل الآن؟",
            reply_markup=get_options_keyboard()
        )
    else:
        await message.answer("أهلاً بك! يرجى إرسال رابط فيديو مباشر للتحميل.")

@dp.callback_query(F.data.in_(["add_more", "download_all"]))
async def process_callback(callback: CallbackQuery):
    chat_id = callback.message.chat.id
    action = callback.data
    
    try:
        await callback.message.delete()
    except Exception:
        pass
        
    if action == "add_more":
        await callback.message.answer("حسناً، أرسل الرابط التالي 🔗")
        
    elif action == "download_all":
        links = user_links.get(chat_id, [])
        user_links[chat_id] = []  # تفريغ القائمة فوراً لمنع التكرار
        
        if not links:
            await callback.message.answer("لا توجد روابط مسجلة حالياً. أرسل رابطاً أولاً!")
            return
            
        status_msg = await callback.message.answer(f"⏳ جاري تحميل {len(links)} فيديو وإرسالها...")
        
        ydl_opts = {
            'outtmpl': 'media_%(id)s.%(ext)s',
            'format': 'best',
            'noplaylist': True,
            'cookiefile': 'cookies.txt',
            'http_headers': {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            },
            'socket_timeout': 30,
        }
        
        success_count = 0
        for link in links:
            filename = None
            try:
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(link, download=True)
                    filename = ydl.prepare_filename(info)
                
                video_file = FSInputFile(filename)
                await callback.message.answer_video(video=video_file)
                success_count += 1
                
            except Exception as e:
                await callback.message.answer(f"⚠️ عذراً، تعذر تحميل هذا الرابط:\n{link}")
                
            finally:
                if filename and os.path.exists(filename):
                    try:
                        os.remove(filename)
                    except Exception:
                        pass
        
        try:
            await bot.delete_message(chat_id=chat_id, message_id=status_msg.message_id)
        except Exception:
            pass
            
        await callback.message.answer(f"✨ تم الانتهاء من تحميل وإرسال ({success_count}) فيديو بنجاح!\n\nأهلاً بك! يرجى إرسال رابط فيديو مباشر للتحميل.")

async def main():
    logging.basicConfig(level=logging.INFO)
    print("البوت يعمل الآن بكوكيز جميع المنصات بنجاح...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
