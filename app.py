import streamlit as st

st.set_page_config(page_title="قاضيك الذكي", page_icon="⚖️", layout="wide")

st.markdown("""
<style>
/* خلي الصفحة RTL */
html, body, [class*="stApp"] { direction: rtl; }

/* كل النصوص يمين */
h1, h2, h3, h4, h5, h6, p, li, label, div, span {
  text-align: right !important;
}

/* حقول الإدخال (مثل selectbox) */
input, textarea { direction: rtl !important; text-align: right !important; }
div[data-baseweb="select"] * { direction: rtl !important; text-align: right !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
html, body, [class*="stApp"] {
    direction: rtl;
}

section.main * {
    text-align: right;
}

/* Sidebar RTL */
section[data-testid="stSidebar"] {
    direction: rtl;
}
section[data-testid="stSidebar"] * {
    text-align: right;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
/* اجعل كل الصفحة RTL */
html, body, [class*="stApp"]  { direction: rtl; }

/* محاذاة النصوص لليمين */
section.main, section.main * { text-align: right; }

/* خلي السايدبار RTL */
section[data-testid="stSidebar"] { direction: rtl; }
section[data-testid="stSidebar"] * { text-align: right; }

/* (اختياري) تحسين اتجاه عناصر الإدخال */
div[data-baseweb="select"] > div { direction: rtl; }
textarea, input { direction: rtl; }
</style>
""", unsafe_allow_html=True)

# ---------- RTL + small styling ----------
st.markdown("""
<style>
/* Make main content RTL */
section.main > div {direction: rtl; text-align: right;}
/* Sidebar RTL */
section[data-testid="stSidebar"] {direction: rtl; text-align: right;}
/* Better spacing */
.block-container {padding-top: 2rem;}
/* Chips */
.chip {display:inline-block; padding:6px 10px; border-radius:999px;
       background:#f1f5f9; border:1px solid #e2e8f0; font-size:13px; margin-left:8px;}
.card {padding:16px; border-radius:16px; border:1px solid #e5e7eb; background:#ffffff;}
.muted {color:#64748b; font-size:13px;}
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.title(" قاضيك الذكي")
    st.caption("Prototype – هاكاثون ذكاء القضاء")
    st.divider()

    mode = st.radio("وضع الاستخدام", ["تشخيص سريع", "تفاصيل أكثر"], index=0)

    st.divider()
    st.markdown("**مبادئ النظام**")
    st.write("• إرشادي فقط (ليس رأيًا قانونيًا).")
    st.write("• يقلّل الأخطاء الشكلية قبل التقديم.")
    st.write("• يوجّهك للخطوة التالية بوضوح.")

    if st.button(" إعادة ضبط", use_container_width=True):
        st.session_state.clear()
        st.rerun()

# ---------- Header ----------
st.markdown("## قاضيك الذكي")
st.write("مساعد ذكي يوجّهك قبل رفع الدعوى ويقترح المسار الأنسب بناءً على إجاباتك.")
st.caption("ملاحظة: هذا النظام إرشادي فقط ولا يُعد رأيًا قانونيًا أو حكمًا قضائيًا.")

st.markdown("""
<span class="chip">سريع</span>
<span class="chip">واضح</span>
<span class="chip">قابل للتطبيق</span>
""", unsafe_allow_html=True)

st.divider()

# ---------- For Arabic UX: put questions on the RIGHT and results on the LEFT ----------
right_col, left_col = st.columns([0.55, 0.45], vertical_alignment="top")

# ---------- Questions (RIGHT) ----------
with right_col:
    st.subheader("ابدء التشخيص")
    st.write("أجيب على الأسئلة التالية، وسيظهر لك المسار المقترح في الجهة الأخرى.")

    q1 = st.selectbox("1) هل صدر ضدك قرار من جهة حكومية؟", ["اختر...", "نعم", "لا", "غير متأكد"], key="q1")

    q2 = q3 = q4 = None

    if q1 == "نعم":
        q2 = st.selectbox("2) هل القرار مكتوب ورسمي؟ (خطاب/تعميم/قرار إداري)", ["اختر...", "نعم", "لا"], key="q2")

        if q2 == "نعم":
            q3 = st.selectbox("3) متى صدر القرار؟", ["اختر...", "أقل من 60 يوم", "أكثر من 60 يوم"], key="q3")

            if mode == "تفاصيل أكثر" and q3 != "اختر...":
                q4 = st.selectbox("4) هل سبق تواصلت/اعترضت لدى الجهة؟ (اختياري)", ["اختر...", "نعم", "لا"], key="q4")

    elif q1 in ["لا", "غير متأكد"] and mode == "تفاصيل أكثر":
        q2 = st.selectbox("2) هل مشكلتك تتعلق بخدمة أو إجراء حكومي؟", ["اختر...", "نعم", "لا"], key="q2_alt")

# ---------- Results (LEFT) ----------
with left_col:
    st.subheader("النتيجة والمسار المقترح")

    # Status logic (no more contradiction)
    completed = False
    if q1 == "نعم" and q2 == "نعم" and q3 in ["أقل من 60 يوم", "أكثر من 60 يوم"]:
        completed = True

    status_title = " مكتمل: جاهز لتوصية"
    status_desc = "تم اكتمال الأسئلة الأساسية."
    if not completed:
        status_title = "⏳ غير مكتمل بعد"
        status_desc = "أكمل الإجابات لعرض توصية أدق."

    st.markdown(f"""
    <div class="card">
      <div class="muted">حالة التشخيص</div>
      <div style="font-size:18px; font-weight:700; margin-top:6px;">{status_title}</div>
      <div class="muted" style="margin-top:6px;">{status_desc}</div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # Recommendation logic
    if q1 == "اختر...":
        st.info("ابدء باختيار إجابة للسؤال الأول.")
    elif q1 == "لا":
        st.warning("غالبًا لا يوجد قرار حكومي → قد لا تكون من اختصاص ديوان المظالم.")
        st.markdown("**اقتراح:** تحقق من الجهة المختصة بالخدمة/الإجراء، أو قدّم استفسارًا رسميًا.")
    elif q1 == "غير متأكد":
        st.info("تأكد أولًا: هل يوجد خطاب/قرار رسمي صادر من جهة حكومية؟")
        st.markdown("**اقتراح:** ابحث عن رقم القرار/تاريخه أو صورة من الخطاب.")
    elif q1 == "نعم":
        if q2 in [None, "اختر..."]:
            st.info("اكمل السؤال الثاني لنعطيك توصية أدق.")
        elif q2 == "لا":
            st.warning("في الغالب يلزم وجود قرار مكتوب لتحديد المسار وتوثيق الواقعة.")
            st.markdown("**اقتراح:** احصل على نسخة مكتوبة من القرار أو ما يثبت صدوره.")
        elif q2 == "نعم":
            if q3 in [None, "اختر..."]:
                st.info("اكمل السؤال الثالث لنعطيك المسار المقترح.")
            elif q3 == "أقل من 60 يوم":
                st.success(" غالبًا قضيتك ضمن اختصاص ديوان المظالم (مبدئيًا).")

                st.markdown("### خارطة الطريق المقترحة")
                st.markdown(
                    """
                    1) **تجهيز المستندات:** نسخة القرار + الهوية + أي مراسلات  
                    2) **صياغة لائحة الدعوى:** الوقائع + الطلبات + الأسباب  
                    3) **التقديم:** عبر بوابة (معين)  
                    """
                )

                if mode == "تفاصيل أكثر" and q4 in ["نعم", "لا"]:
                    st.markdown("### تخصيص سريع")
                    st.write("👍 وجود تواصل/اعتراض سابق يدعم ترتيب الملف." if q4 == "نعم"
                             else "ℹ️ يُفضّل توثيق أي تواصل مع الجهة قبل التقديم (إن أمكن).")

                st.caption("تنبيه: هذه توصية إرشادية وليست استشارة قانونية.")
            elif q3 == "أكثر من 60 يوم":
                st.warning(" قد توجد إشكالية في المدة النظامية/المواعيد.")
                st.markdown("**اقتراح:** تحقق من المواعيد النظامية والاستثناءات أو راجع مختصًا.")
                st.caption("تنبيه: هذه توصية إرشادية وليست استشارة قانونية.")

st.divider()
st.caption("© Prototype – قاضيك الذكي | هدفه تحسين تجربة المستفيد وتقليل الأخطاء قبل التقديم.")

