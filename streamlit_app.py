import streamlit as st

# 1. 데이터 설정
drink_names = ["콜라", "사이다", "오렌지주스", "에너지드링크"]
sugar_amount = [10.4, 9.8, 8.5, 11.0]

# 2. 앱 타이틀 및 상단 가이드
st.title("🥤 음료 총 당류 계산기")
st.markdown("내가 마신 음료의 양을 입력하고 총 당류 섭취량을 확인해보세요!")
st.divider()

# 3. 100ml당 당류 함량 정보 표로 보여주기
st.subheader("📊 음료별 100ml당 당류 함량")
# 데이터를 딕셔너리 형태로 묶어 깔끔한 데이터프레임으로 출력
info_data = {"음료 이름": drink_names, "당류 함량 (g)": sugar_amount}
st.dataframe(info_data, use_container_width=True)
st.divider()

# 4. 사용자 입력 위젯 (Input)
st.subheader("✍️ 입력창")
col1, col2 = st.columns(2)

with col1:
    # 오타 방지를 위해 selectbox 사용
    drink = st.selectbox("음료를 선택하세요", drink_names)

with col2:
    # 음료 양 입력 (기본값 250ml, 최소 0ml, 50ml 단위로 조절 가능)
    amount = st.number_input("음료 양(ml)을 입력하세요", min_value=0.0, value=250.0, step=50.0)

# 5. 핵심 로직 처리 및 결과 출력 (Output)
if st.button("계산하기", type="primary"):
    # 인덱스 찾기 및 당류 계산
    a = drink_names.index(drink)
    sugar = (amount / 100) * sugar_amount[a]
    
    st.divider()
    st.subheader("🎯 계산 결과")
    st.write(f"**{drink} {amount}ml**를 마셨을 때 총 당류 섭취량은 **{sugar:.2f}g**입니다.")
    
    # 당류 섭취량에 따른 경고 메시지 (st.success, st.warning, st.error 활용)
    if sugar <= 20:
        st.success("🍏 **안전해요!** 적절한 양의 당류를 섭취중이에요!")
    elif sugar <= 40:
        st.warning("⚠️ **주의하세요!** 조금 많은 양의 당류를 섭취하고 있어요!")
    else:
        st.error("🚨 **위험해요!** 당류의 양이 너무 많아요! 당류 섭취를 조금 자제해주세요.")
