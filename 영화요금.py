# -*- coding: utf-8 -*-
"""
Created on Mon Nov  9 14:23:04 2026

@author: user
"""

import streamlit as st

st.set_page_config(page_title="영화티켓 요금 계산기", page_icon="🎬", layout="centered")

st.title("🎬 영화티켓 요금 안내 및 계산 프로그램")
st.markdown("---")

# 1. 입력 폼 생성
st.subheader("🎟️ 예매 정보 입력")

# 상영관 선택
관종류 = st.radio("상영관 종류를 선택하세요", ["2D", "특별관 (3D)"])

if 관종류 == "2D":
    시간대 = st.radio("상영 시간대를 선택하세요", ["조조 (10:00 이전)", "일반 (10:00 이후)"])
    
    if 시간대 == "일반 (10:00 이후)":
        요일 = st.radio("요일을 선택하세요", ["평일 (월~목)", "주말 (금~일)"])
    else:
        요일 = "해당없음"
        
    st.markdown("---")
    st.markdown("👥 **관람 인원을 입력하세요**")
    col1, col2 = st.columns(2)
    with col1:
        청소년수 = st.number_input("청소년 (-19세)", min_value=0, value=0, step=1)
    with col2:
        어른수 = st.number_input("어른 (20세~)", min_value=0, value=0, step=1)
else:
    # 특별관(3D)의 경우
    시간대 = "특별관"
    요일 = "해당없음"
    st.markdown("---")
    st.markdown("👥 **관람 인원을 입력하세요**")
    청소년수 = st.number_input("청소년 (-19세)", min_value=0, value=0, step=1)
    어른수 = st.number_input("어른 (20세~)", min_value=0, value=0, step=1)

총인원 = 청소년수 + 어른수

st.markdown("---")
st.markdown("💳 **할인 선택 (중복 할인 불가)**")
할인선택 = st.radio(
    "적용할 할인 혜택을 선택하세요",
    ["할인 없음", "인원수 4인 이상 할인 (15%)", "제휴카드 결제 할인 (20%)"]
)

# 2. 요금 계산 로직
if st.button("💰 요금 계산하기", type="primary"):
    if 총인원 == 0:
        st.warning("⚠️ 관람 인원을 1명 이상 입력해주세요.")
    else:
        기본단가_청소년 = 0
        기본단가_어른 = 0
        
        if 관종류 == "특별관 (3D)":
            기본단가_청소년 = 35000
            기본단가_어른 = 35000
        else:
            if 시간대 == "조조 (10:00 이전)":
                기본단가_청소년 = 8000
                기본단가_어른 = 10000
            else:  # 일반
                if 요일 == "평일 (월~목)":
                    기본단가_청소년 = 13000
                    기본단가_어른 = 15000
                else:  # 주말
                    기본단가_청소년 = 15000
                    기본단가_어른 = 17000
        
        # 순수 공급액 계산
        총금액 = (기본단가_청소년 * 청소년수) + (기본단가_어른 * 어른수)
        할인금액 = 0
        적용된할인 = "없음"
        
        # 자동 조건 확인 (4인 이상 자동 감지 시뮬레이션 가능하나 사용자가 라디오로 선택하도록 구성)
        if 할인선택 == "인원수 4인 이상 할인 (15%)":
            if 총인원 >= 4:
                할인금액 = int(총금액 * 0.15)
                적용된할인 = "인원수 4인 이상 (15% 할인)"
            else:
                st.info("ℹ️ 총 인원이 4인 미만이어서 4인 이상 할인이 적용되지 않습니다.")
        elif 할인선택 == "제휴카드 결제 할인 (20%)":
            할인금액 = int(총금액 * 0.20)
            적용된할인 = "제휴카드 결제 (20% 할인)"
            
        최종금액 = 총금액 - 할인금액
        
        # 3. 결과 출력
        st.markdown("---")
        st.subheader("🧾 요금 내역서")
        st.write(f"- **선택 상영관:** {관종류}")
        if 관종류 == "2D":
            st.write(f"- **시간대/요일:** {시간대} / {요일}")
        st.write(f"- **인원 구성:** 청소년 {청소년수}명, 어른 {어른수}명 (총 {총인원}명)")
        st.write(f"- **적용 할인:** {적용된할인}")
        st.markdown("---")
        st.markdown(f"### 💵 총 결제 금액: **{최종금액:,}원** <span style='font-size: 14px; color: gray;'>(할인전: {총금액:,}원)</span>", unsafe_allow_html=True)