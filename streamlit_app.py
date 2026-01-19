import streamlit as st
import time
from datetime import datetime, timedelta
from game_config import GAME_CONFIG

# --- Page Configuration ---
st.set_page_config(
    page_title="System Recovery Protocol",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Session State Initialization ---
if 'current_stage' not in st.session_state:
    st.session_state.current_stage = 0  # 0 = Intro, 1-4 = Stages, 5 = Success
if 'start_time' not in st.session_state:
    st.session_state.start_time = None
if 'hints_revealed' not in st.session_state:
    st.session_state.hints_revealed = {1: [], 2: [], 3: [], 4: []}
if 'game_active' not in st.session_state:
    st.session_state.game_active = False

# --- Sidebar ---
with st.sidebar:
    st.header("Mission Control")
    
    if st.session_state.game_active:
        # Timer Logic
        total_hints = sum(len(hints) for hints in st.session_state.hints_revealed.values())
        penalty_time = timedelta(minutes=total_hints * 3)
        
        elapsed_time = datetime.now() - st.session_state.start_time
        remaining_time = timedelta(minutes=60) - (elapsed_time + penalty_time)
        
        if remaining_time.total_seconds() > 0:
            st.metric("Time Remaining", str(remaining_time).split('.')[0], delta=f"-{total_hints * 3} min penalty", delta_color="inverse")
        else:
            st.metric("Time Remaining", "00:00:00")
            st.error("BREACH IMMINENT! TIME EXPIRED!")
        
        # Progress
        progress = (st.session_state.current_stage - 1) / 4
        if st.session_state.current_stage > 0 and st.session_state.current_stage <= 4:
            st.progress(progress, text=f"Stage {st.session_state.current_stage}/4")
        elif st.session_state.current_stage == 5:
             st.progress(1.0, text="Mission Complete")

        # Hints Used Tracker
        total_hints = sum(len(hints) for hints in st.session_state.hints_revealed.values())
        st.write(f"**Hints Used:** {total_hints}")
        st.caption("Recall: Each hint adds +3 minutes penalty.")
        
    else:
        st.info("System Standby. Awaiting initialization.")

# --- Main Game Logic ---

def advance_stage():
    st.session_state.current_stage += 1
    st.rerun()

def start_game():
    st.session_state.game_active = True
    st.session_state.start_time = datetime.now()
    st.session_state.current_stage = 1
    st.rerun()

# Intro Screen
if st.session_state.current_stage == 0:
    st.title("🛡️ " + GAME_CONFIG['intro']['title'])
    st.markdown(GAME_CONFIG['intro']['story'])
    if st.button("Initialize Recovery Protocol (Start Game)", type="primary"):
        start_game()

# Game Stages (1-4)
elif 1 <= st.session_state.current_stage <= 4:
    stage_data = GAME_CONFIG['stages'][st.session_state.current_stage - 1]
    
    st.title(f"🔐 {stage_data['title']}")
    st.markdown(stage_data['description'])
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Input Section
        user_input = st.text_input("Enter Override Code:", key=f"input_{stage_data['id']}")
        
        if st.button("Submit Code"):
            if user_input.strip().upper() == stage_data['code'].upper():
                st.success("Access Granted! Proceeding to next layer...")
                time.sleep(1.5)
                advance_stage()
            else:
                st.error("ACCESS DENIED. Invalid code.")
    
    with col2:
        # Hint System
        st.subheader("💡 Intelligence Support")
        with st.expander("Request Hint"):
            hints = stage_data['hints']
            stage_id = stage_data['id']
            
            # Show already revealed hints
            for i, hint in enumerate(st.session_state.hints_revealed[stage_id]):
                st.info(f"**Hint {i+1}:** {hint}")
            
            # Button to reveal next hint
            next_hint_index = len(st.session_state.hints_revealed[stage_id])
            if next_hint_index < len(hints):
                if st.button(f"Reveal Hint {next_hint_index + 1}"):
                    st.session_state.hints_revealed[stage_id].append(hints[next_hint_index])
                    st.rerun()
            else:
                st.caption("No further intelligence available for this sector.")

# Success Screen
elif st.session_state.current_stage == 5:
    st.balloons()
    st.title("✅ " + GAME_CONFIG['success']['title'])
    st.markdown(GAME_CONFIG['success']['message'])
    
    elapsed_time = datetime.now() - st.session_state.start_time
    total_hints = sum(len(hints) for hints in st.session_state.hints_revealed.values())
    penalty_time = timedelta(minutes=total_hints * 3)
    final_time = elapsed_time + penalty_time
    
    st.metric("Actual Duration", str(elapsed_time).split('.')[0])
    st.metric("Total Hints Penalty", f"+{total_hints * 3} mins")
    st.success(f"**Final Response Time:** {str(final_time).split('.')[0]}")
    
    if st.button("Reset Simulation"):
        st.session_state.clear()
        st.rerun()
