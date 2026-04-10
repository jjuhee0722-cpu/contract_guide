import streamlit as st

# 페이지 설정
st.set_page_config(page_title="2026 공공계약 가이드", layout="wide")

st.title("🏛️ 2026 공공기관 계약 실무 매뉴얼")
st.info("국가계약법 및 최신 계약예규(2026.01.02 시행) 반영")

# 메인 메뉴
menu = st.sidebar.selectbox("메뉴 선택", ["계약 워크플로우", "협상에 의한 계약", "체크리스트"])

if menu == "계약 워크플로우":
    st.subheader("📍 조건별 계약 절차 안내")
    ptype = st.selectbox("유형 선택", ["물품", "용역", "공사"])
    amt = st.number_input("추정가격(원)", value=20000000)
    
    if amt <= 20000000:
        st.success("✅ **1인 수의계약 가능**")
        st.write("- 절차: 과업지시서 작성 → 견적수령 → 계약체결")
    else:
        st.warning("⚠️ **입찰 공고 필요 (나라장터)**")
        st.write("- 공고 기간: 일반 7일 (협상 시 40일, 긴급 10일)")

elif menu == "협상에 의한 계약":
    st.subheader("🤝 제안서 평가 및 협상 절차")
    st.markdown("""
    1. **평가위원 구성:** 외부위원 50% 이상 (최신 예규)
    2. **점수 산정:** 최고/최저점 제외 산술평균
    3. **협상 적격:** 기술점수 배점의 85% 이상 득점자
    """)

elif menu == "체크리스트":
    st.subheader("📂 필수 구비 서류")
    st.checkbox("사업자등록증 / 법인등기부")
    st.checkbox("국세/지방세 완납증명서")
    st.checkbox("청렴계약 이행 서약서")