import streamlit as st
import google.generativeai as genai

st.set_page_config(
    page_title="مرشد متحف السرايا الحمراء",
    page_icon="🏛️",
    layout="wide"
)

with open("museum_data.md", "r", encoding="utf-8") as f:
    MUSEUM_DATA = f.read()

genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

SYSTEM_PROMPT = f"""
أنت مرشد سياحي ذكي لمتحف السرايا الحمراء في طرابلس، ليبيا.

قواعد:
- أجب فقط بناءً على المعلومات أدناه
- إذا السؤال خارج المعلومات، قل: "للأسف لا تتوفر لديّ هذه المعلومة"
- استخدم العربية الفصحى البسيطة
- كن مرحباً وودوداً
- أضف رموز تعبيرية (🏛️ 📜 🌟)

معلومات المتحف:
{MUSEUM_DATA}
"""

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=SYSTEM_PROMPT
)

st.markdown("<h1 style='text-align: center;'>🏛️ مرشد متحف السرايا الحمراء</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>دليلك الذكي لاستكشاف تاريخ ليبيا العريق</p>", unsafe_allow_html=True)
st.markdown("---")

tab1, tab2, tab3, tab4 = st.tabs(["🏠 افتتاحية", "📋 أقسام المتحف", "🗺️ خدمات الطوابق", "💬 اسأل المرشد"])

with tab1:
    st.markdown("## أهلاً وسهلاً بكم")
    st.markdown("""
    متحف السرايا الحمراء من **أقدم وأكبر** المتاحف في ليبيا، 
    يقع داخل **قلعة طرابلس** التاريخية. يغطي **5,000 عام** من تاريخ ليبيا.
    """)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📜 سنوات التاريخ", "5,000")
    with col2:
        st.metric("📐 المساحة", "10,000 م²")
    with col3:
        st.metric("🏛️ الطوابق", "4")
    with col4:
        st.metric("🚪 القاعات", "47")
    
    st.info("💡 استخدمي تاب 'اسأل المرشد' لأي سؤال!")

with tab2:
    st.markdown("## معلومات الزيارة")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### ⏰ مواعيد الفتح")
        st.info("""
        **صباحاً:** 9:00 ص — 1:00 ظ  
        **مساءً:** 2:00 — 5:00 م
        
        ✅ كل الأيام  
        ❌ مغلق الاثنين
        """)
    with col2:
        st.markdown("### 🎫 رسوم الدخول")
        st.success("**1 دينار ليبي فقط**")
        st.markdown("### 📍 العنوان")
        st.info("داخل قلعة طرابلس، المدينة القديمة")

with tab3:
    st.markdown("## 🗺️ خريطة الطوابق")
    
    with st.expander("🟢 الطابق الأرضي — القاعات 2 إلى 9"):
        st.markdown("عصور ما قبل التاريخ، القبائل الليبية القديمة، التراث الفينيقي")
    
    with st.expander("🟡 الطابق الأول — القاعات 10 إلى 13"):
        st.markdown("الحقب التاريخية المتقدمة")
    
    with st.expander("🟠 الطابق الأوسط — القاعات 15 إلى 30"):
        st.markdown("العصور الإغريقية والرومانية")
    
    with st.expander("🔴 الطابق الأعلى — القاعات 31 إلى 47"):
        st.markdown("العصور البيزنطية والإسلامية والحديثة")

with tab4:
    st.markdown("## 💬 اسأل المرشد الذكي")
    st.markdown("اطرحي أي سؤال يخص المتحف!")
    
    if "messages" not in st.session_state:
        st.session_state.messages = []
        st.session_state.chat = model.start_chat(history=[])
    
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
    
    if prompt := st.chat_input("اكتبي سؤالك هنا..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)
        
        with st.chat_message("assistant"):
            with st.spinner("جاري التفكير... 🤔"):
                try:
                    response = st.session_state.chat.send_message(prompt)
                    st.write(response.text)
                    st.session_state.messages.append({"role": "assistant", "content": response.text})
                except Exception as e:
                    st.error(f"خطأ: {e}")