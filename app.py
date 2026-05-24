import streamlit as st
# استيراد المكتبة الرسمية الحديثة لـ Gemini من جوجل
from google import genai

# إعدادات الصفحة العامة
st.set_page_config(
    page_title="احترف جيمني | Gemini Hub",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# إضافة تنسيقات الـ CSS للمظهر وضمان دعم اللغة العربية (RTL)
st.markdown("""
    <style>
    h1, h2, h3, h4, p, div { text-align: right; direction: rtl; font-family: 'Cairo', sans-serif; }
    .stButton>button { width: 100%; font-weight: bold; }
    .adult-header { color: #1E3A8A; border-bottom: 2px solid #1E3A8A; padding-bottom: 10px; }
    .kids-header { color: #D97706; border-bottom: 2px solid #D97706; padding-bottom: 10px; }
    .chat-box { background-color: #f0f2f6; padding: 15px; border-radius: 10px; margin-bottom: 10px; }
    </style>
    """, unsafe_allow_html=True)

# --- إعداد مفتاح الـ API لـ Gemini ---
# لتشغيل الذكاء الاصطناعي، نحتاج لمفتاح حماية (API Key)
# يمكنك الحصول عليه مجاناً من Google AI Studio ووضعه هنا مكان "YOUR_API_KEY"
API_KEY = "AIzaSyAS2TdHeCt6fM7D14mQYJcfWzd0fTibs6M" 

def ask_gemini(prompt_text, system_instruction=""):
    """دالة للاتصال بـ Gemini وجلب الإجابة فوراً باستخدام النموذج السريع والمجاني"""
    if API_KEY == "YOUR_API_KEY":
        return "⚙️ أهلاً بك! لتفعيل تجربة التحدث الحية مع جيمني، يرجى إضافة الـ API Key الخاص بك في الكود."
    try:
        # استخدام العميل الرسمي الجديد
        client = genai.Client(api_key=API_KEY)
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt_text,
            # لتوجيه سلوك الذكاء الاصطناعي (كبير أو طفل)
            config={'system_instruction': system_instruction} if system_instruction else None
        )
        return response.text
    except Exception as e:
        return f"عذراً، حدث خطأ أثناء الاتصال بـ Gemini: {str(e)}"


# --- القائمة الجانبية (Sidebar) ---
st.sidebar.markdown("<h2 style='text-align: center;'>🌐 Gemini Hub</h2>", unsafe_allow_html=True)
st.sidebar.markdown("<p style='text-align: center;'>اختر النسخة المناسبة لك:</p>", unsafe_allow_html=True)

version = st.sidebar.radio(
    "",
    ("🧑‍💻 نسخة البالغين (عمل وتطوير)", "🎒 نسخة الأطفال (مرح واستكشاف)"),
    label_visibility="collapsed"
)

st.sidebar.markdown("---")
st.sidebar.markdown("<p style='text-align: center; font-size: 12px;'>جميع الحقوق محفوظة © 2026</p>", unsafe_allow_html=True)


# =========================================================
# 🧑‍💻 نسخة البالغين (تطوير وعمل + تجربة حية)
# =========================================================
if "🧑‍💻" in version:
    st.markdown("<h1 class='adult-header'>🚀 احترف جيمني | بوابة البالغين</h1>", unsafe_allow_html=True)
    st.markdown("### *\"اجعل الذكاء الاصطناعي شريكك الأول في النجاح اليومي والمهني.\"*")
    
    # أقسام الخدمات الثلاثة (المجانية والمتقدمة والتفاعلية)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("#### ⚡ المساعد الذكي (Gemini Flash)")
        st.info("تلخيص الملفات، كتابة الإيميلات، وتنظيم الجداول اليومية بسرعة فائقة.")
    with col2:
        st.markdown("#### 🧠 التحليل العميق (Gemini Pro)")
        st.success("المهام المعقدة، كتابة وتحسين الأكواد، وتحليل البيانات الكبيرة.")
    with col3:
        st.markdown("#### 🎬 الميزات التفاعلية")
        st.warning("إنشاء مقاطع توضيحية قصيرة بصوت مسموع، وتكبير الصور عالية الدقة.")

    st.write("---")
    
    # 🤖 القسم التفاعلي الجديد للبالغين
    st.subheader("💻 مختبر الأوامر والتجربة الحية (للبالغين)")
    st.write("اكتب أمرك (Prompt) بالأسفل ودع جيمني يحلل البيانات أو يكتب الكود لك مباشرة:")
    
    # نظام توجيه جيمني ليتحدث كخبير مهني
    adult_instruction = "أنت مساعد ذكي خبير ومحترف. تجيب بدقة وعمق، وتوفر أكواداً برمجية وحلولاً عملية مهنية ممتازة باللغة العربية."
    
    adult_input = st.text_area("أدخل سياق العمل أو الأمر هنا:", placeholder="مثال: اكتب لي كود بايثون لتنظيف البيانات، أو لخص لي نقاط مشروع تفصيلي...")
    if st.button("🚀 تنفيذ الأمر عبر جيمني"):
        if adult_input:
            with st.spinner("جاري تحليل البيانات وتوليد الاستجابة..."):
                result = ask_gemini(adult_input, system_instruction=adult_instruction)
                st.markdown("### 📝 استجابة جيمني المهنية:")
                st.info(result)
        else:
            st.error("الرجاء كتابة أمر أولاً لتنفيذه!")


# =========================================================
# 🎒 نسخة الأطفال (مرح واستكشاف + تفاعل مباشر)
# =========================================================
else:
    st.markdown("<h1 class='kids-header'>🎒 واحة الأطفال | استكشف مع جيمني</h1>", unsafe_allow_html=True)
    st.markdown("### *\"مرحباً بك يا بطل! جاهز لتستكشف العالم مع صديقك الذكي جيمني؟\"*")
    
    # ميزات الأطفال
    k_col1, k_col2, k_col3 = st.columns(3)
    with k_col1:
        st.markdown("#### 🦖 المعلم الصبور والمرح")
        st.info("يجيبك على أسئلتك المحيرة مثل 'لماذا السماء زرقاء؟' بقصص ممتعة.")
    with k_col2:
        st.markdown("#### 📺 الفيديوهات والرسوم")
        st.success("شرح الدروس بفيديوهات تفاعلية قصيرة تتحدث إليك وتريك التفاصيل.")
    with k_col3:
        st.markdown("#### ✏️ مساعد الواجبات")
        st.warning("يشرح لك خطوات حل مسائل الرياضيات الصعبة لتصبح أشطر طلاب فصلك.")

    st.write("---")
    
    # 🪄 القسم التفاعلي الجديد للأطفال
    st.subheader("🤖 صندوق الألعاب السحري مع جيمني")
    st.write("تحدث مع صديقك الروبوت جيمني! اطلب منه قصة، أو فزورة، أو اسأله عن أي سر في العالم:")
    
    # نظام توجيه جيمني ليتحدث كصديق ومعلم للأطفال
    kids_instruction = "أنت صديق مرح وروبوت ذكي للأطفال اسمه جيمني. تتحدث بأسلوب ممتع، مشجع، ومليء بالرموز التعبيرية 🌟🤖. تشرح العلوم بتبسيط شديد وتصنع قصصاً خيالية رائعة وتكتب دائماً باللغة العربية السهلة المناسبة للأعمار بين 6 إلى 12 سنة."
    
    kids_input = st.text_input("ماذا تريد أن تسأل جيمني اليوم يا بطل؟", placeholder="مثال: احكِ لي قصة عن رائد فضاء... أو لماذا ينام الدلفين وعينه مفتوحة؟")
    if st.button("🪄 أطلق السحر!"):
        if kids_input:
            with st.spinner("جاري التفكير والتلوين بصندوق السحر الخاص بجيمني... 🎈"):
                result = ask_gemini(kids_input, system_instruction=kids_instruction)
                st.markdown("### 🤖 صديقك جيمني يقول لك:")
                st.warning(result)
        else:
            st.error("اكتب لجيمني أي سؤال ليرد عليك فوراً!")

# --- تذييل الصفحة الموحد ---
st.write("---")
st.markdown("<p style='text-align: center; color: gray; font-size: 14px;'>⚠️ نصيحة أمان: تذكر دائماً أن جيمني موجود لمساعدتك وتوجيهك، لكن مراجعة المعلومات والتفكير النقدي هما أساس المعرفة.</p>", unsafe_allow_html=True)
