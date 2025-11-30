import streamlit as st
import time 

# --- 이미지 URL 설정 (Imgur 링크로 대체) ---
IMAGE_PATHS = {
    # 🚨 Imgur 갤러리 링크를 추정하여 직접 이미지 링크로 변경 (i.imgur.com 사용)
    "대화": "https://i.imgur.com/MoVK2Ka.jpeg",   # 확장자 추정
    "개구리": "https://i.imgur.com/13mMS1C.jpeg",  # 확장자 추정
    "구글폼": "https://i.imgur.com/I2Vombq.png",   # 확장자 추정
    "말": "https://i.imgur.com/YlzlUNU.jpeg",      # 확장자 추정
    "개": "https://i.imgur.com/a6A3xfA.jpeg",    # 확장자 추정
}

# 모든 이미지에 적용할 너비 (500 유지)
IMAGE_WIDTH = 500

# --- 세션 상태 초기화 함수 ---
def init_session_state():
    if 'current_screen' not in st.session_state:
        st.session_state.current_screen = 1
    if 'jump_attempts' not in st.session_state:
        st.session_state.jump_attempts = 0
    if 'glory_count' not in st.session_state:
        st.session_state.glory_count = 0
    if 'show_jump_results' not in st.session_state: 
        st.session_state.show_jump_results = False

# --- 화면 전환 함수 ---
def set_screen(screen_number):
    st.session_state.current_screen = screen_number
    st.session_state.show_jump_results = False 

# --- 점프 시도 후 다음 화면 결정 함수 ---
def try_jump():
    st.session_state.jump_attempts += 1
    if st.session_state.jump_attempts == 1:
        set_screen(3)
    elif st.session_state.jump_attempts == 2:
        set_screen(6)
    elif st.session_state.jump_attempts == 3:
        set_screen(8)

# --- 과거의 영광 회상 함수 ---
def recall_glory():
    st.session_state.glory_count += 1
    if st.session_state.glory_count == 1:
        set_screen(4)
    elif st.session_state.glory_count == 2:
        set_screen(7)

# --- 점프 결과 시각화 함수 ---
def visualize_jump_results(attempt_number):
    st.subheader(f"점프 시도 {attempt_number}회 결과:")
    
    col_dw, col_stranger = st.columns(2)
    
    with col_dw:
        st.markdown("🐸 **대니얼 웹스터**")
        dw_progress = st.progress(0)
        
    with col_stranger:
        st.markdown("❓ **낯선 개구리**")
        stranger_progress = st.progress(0)

    for i in range(101):
        dw_val = min(i, 30) 
        stranger_val = min(i, 70) 

        dw_progress.progress(dw_val)
        stranger_progress.progress(stranger_val)
        time.sleep(0.01) 

    st.success("**낯선 개구리가 더 멀리 점프했습니다!**") 

# --- 화면 1: 시작 화면 (대화) ---
def screen_1():
    st.header("🐸 짐 스마일리의 개구리 뜀뛰기 게임")
    st.subheader("마크 트웨인, 『캘러베러스 카운티의 명물 도약하는 개구리』")

    st.image(IMAGE_PATHS["대화"], caption="쇠락한 광산촌의 선술집", width=IMAGE_WIDTH)

    st.markdown("""
    [친구가 자신의 친구인 **'리오니대스 W. 스마일리'**의 안부를 묻는 편지를 보냈다. 
    나는 그의 부탁을 들어주기 위해 쇠락한 광산촌의 선술집에서 졸고 있는 **싸이먼 휠러**를 찾아간다.]
    """)

    st.info("""
    **나:** 할아버지, '리오니대스 W. 스마일리'라는 사람을 아시나요..?
    
    **휠러 노인:** 그럼! **짐 스마일리**는 말이야...
    
    **나:** **리오니대스 W. 스마일리**요. 할아버지.
    
    **휠러 노인:** 그래그래~ **짐 스마일리**는~
    
    **나:** 아니요, 리오니...
    
    **휠러 노인:** **짐 스마일리**, 그 사람은 **내기에 미친 인간**이었어~
    
    **나:** 에휴.
    """)
    
    if st.button("▶️ 짐 스마일리의 개구리 뜀뛰기 게임 시작하기", type="primary"):
        set_screen(2)

# --- 화면 2: 개구리 선택 및 1차 점프 ---
def screen_2():
    st.header("개구리 뜀뛰기 시합")
    
    st.image(IMAGE_PATHS["개구리"], caption="대니얼 웹스터와 낯선 개구리", width=IMAGE_WIDTH)
    
    st.subheader("개구리를 선택하세요.")
    
    st.markdown("""
    <div style="text-align: center; font-size: 1.1em; padding: 10px; border: 1px solid #444; border-radius: 5px; background-color: #262730;">
        🐸 **대니얼 웹스터**
        <br>
        <span style="font-weight: bold; color: #8FBC8F;">내기광 스마일리의 백전백승 개구리</span>
        <br>
        <br>
        <span style="font-size: 1.5em; font-weight: bold; color: #E91E63;">VS</span>
        <br>
        <br>
        ❓ **낯선 개구리**
        <br>
        <span style="font-weight: bold; color: #ADD8E6;">갑자기 나타난 경쟁자</span>
    </div>
    """, unsafe_allow_html=True)
        
    st.markdown("---")
    
    st.image(IMAGE_PATHS["구글폼"], caption="경기 기록표 (구글폼 이미지 대신)", width=IMAGE_WIDTH)
    
    st.session_state.jump_attempts = 0
    
    if st.button("점프 시도 버튼 클릭", key="jump_1_btn"):
        st.session_state.show_jump_results = True
        
    if st.session_state.show_jump_results:
        visualize_jump_results(1)
        st.button("계속 진행하기", on_click=try_jump, key="continue_jump_1")


# --- 화면 3: 과거의 영광 회상 (1차) ---
def screen_3():
    st.header("🤔 개구리의 부진, 스마일리의 옛 이야기")
    st.error("대니얼 웹스터가 시합에서 졌습니다! 뭔가 이상합니다...")
    st.markdown("""
    [과거의 영광을 회상하겠습니까? **대니얼 웹스터에게 힘을 줄 수 있습니다.**]
    """)
    
    if st.button("📜 과거의 영광 회상하기 (1/2)", type="primary"):
        recall_glory()
    
    if st.button("점프 시도 버튼 클릭 (2차 시도)", key="skip_glory_1"):
        set_screen(5)

# --- 화면 4: 스마일리의 암말 이야기 ---
def screen_4():
    st.header("🐎 스마일리의 암말 이야기")
    
    st.image(IMAGE_PATHS["말"], caption="경주마 '미스 폴커'", width=IMAGE_WIDTH)
    
    st.markdown(f"""
    **휠러 노인:** 짐 스마일리는 말이야... 
    그의 암말은 병이 있거나 아픈 것 같이 늘 굼뜨고 느려터져 보였어.
    하지만 내기를 할 때, 경주 막판에 이르기만 하면 말이야...
    """)
    
    st.warning("말의 이야기는 잠시 잊고, 다시 개구리 시합으로 돌아갑니다.")
    
    if st.button("점프 시합으로 돌아가기"):
        set_screen(5)

# --- 화면 5: 2차 점프 시도 ---
def screen_5():
    st.header("개구리 뜀뛰기 시합 (2차 시도)")
    
    st.image(IMAGE_PATHS["개구리"], caption="대니얼 웹스터와 낯선 개구리", width=IMAGE_WIDTH)
    
    if st.button("점프 시도 버튼 클릭", key="jump_2_btn"):
        st.session_state.show_jump_results = True
        
    if st.session_state.show_jump_results:
        visualize_jump_results(2)
        st.button("계속 진행하기", on_click=try_jump, key="continue_jump_2")
        
# --- 화면 6: 과거의 영광 회상 (2차) ---
def screen_6():
    st.header("🤔 개구리의 계속되는 부진, 스마일리의 두 번째 옛 이야기")
    st.error("두 번 연속 대니얼 웹스터가 졌습니다! 내기꾼 스마일리의 명성에 금이 가겠어요.")
    st.markdown("""
    [과거의 영광을 회상하겠습니까? **대니얼 웹스터에게 힘을 줄 수 있습니다.**]
    """)
    
    if st.button("📜 과거의 영광 회상하기 (2/2)", type="primary"):
        recall_glory()
    
    if st.button("점프 시도 버튼 클릭 (3차 시도)", key="skip_glory_2"):
        set_screen(8)

# --- 화면 7: 스마일리의 불독 이야기 ---
def screen_7():
    st.header("🐕 스마일리의 불독 이야기")
    
    st.image(IMAGE_PATHS["개"], caption="불독 '앤드루 잭슨'", width=IMAGE_WIDTH)
    
    st.markdown(f"""
    **휠러 노인:** 짐 스마일리는 말이야... 
    그의 불독 **'앤드루 잭슨'**은 아무짝에 소용없고 별 볼 일 없어 보였지.
    하지만 싸움만 붙이면 말이야...
    """)
    
    st.warning("개의 이야기는 잠시 잊고, 다시 개구리 시합으로 돌아갑니다.")
    
    if st.button("점프 시합으로 돌아가기"):
        set_screen(8)

# --- 화면 8: 3차 점프 및 최종 결과 ---
def screen_8():
    st.header("개구리 뜀뛰기 시합 (최종 결과)")
    
    st.image(IMAGE_PATHS["개구리"], caption="최종 결전의 장", width=IMAGE_WIDTH)
    
    st.subheader("마지막 점프 시도!")
    
    if st.button("점프 시도 버튼 클릭", key="jump_3_final_btn"):
        st.session_state.show_jump_results = True
        
    if st.session_state.show_jump_results:
        visualize_jump_results(3)
        st.markdown("---")
        st.markdown(
            f"""
            <p style='text-align: center; font-size: 28px; font-weight: bold; color: #E91E63; border: 3px solid #E91E63; padding: 15px; border-radius: 10px;'>
            🤯 결과는 어떻게 될까요?<br>
            2부에서 밝혀집니다.
            </p>
            """, 
            unsafe_allow_html=True
        )
        st.markdown("---")

# --- 메인 앱 로직 ---
def main():
    st.set_page_config(page_title="마크 트웨인: 뜀뛰는 개구리", layout="centered")
    init_session_state()

    if st.session_state.current_screen == 1:
        screen_1()
    elif st.session_state.current_screen == 2:
        screen_2()
    elif st.session_state.current_screen == 3:
        screen_3()
    elif st.session_state.current_screen == 4:
        screen_4()
    elif st.session_state.current_screen == 5:
        screen_5()
    elif st.session_state.current_screen == 6:
        screen_6()
    elif st.session_state.current_screen == 7:
        screen_7()
    elif st.session_state.current_screen == 8:
        screen_8()

if __name__ == "__main__":
    main()