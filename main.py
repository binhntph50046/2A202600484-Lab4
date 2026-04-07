import os
import sys
import subprocess
import datetime
import io
import re
from contextlib import redirect_stdout

# --- STANDARDIZED VENV RELAUNCHER ---
venv_python = os.path.join(os.getcwd(), "venv", "Scripts", "python.exe")
is_streamlit = "is_streamlit" in sys.argv

if not is_streamlit:
    if os.path.exists(venv_python) and sys.executable.lower() != venv_python.lower():
        try:
            result = subprocess.run([venv_python, "-m", "streamlit", "run", __file__, "--", "is_streamlit"])
            sys.exit(result.returncode)
        except Exception as e:
            print(f"Lỗi: Không thể khởi động môi trường ảo. {e}")
            sys.exit(1)

def clean_reasoning_log(raw_log):
    """
    SMART log cleaner: Extracts AI reasoning, Tool Calls, and Tool Results.
    Deduplicates repeated log entries using unique IDs.
    """
    if not raw_log:
        return "Agent trả lời trực tiếp."
        
    ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
    text = ansi_escape.sub('', raw_log)
    
    important_logs = []
    seen_ids = set() 
    lines = text.split('\n')
    
    for line in lines:
        # Normalize quotes for regex
        line_norm = line.replace('"', "'")

        # 1. Capture AI Reasoning (if content exists in AIMessage)
        if "AIMessage(content='" in line_norm:
            c_start = line_norm.find("content='") + 9
            c_end = line_norm.find("', ", c_start)
            if c_start > 8 and c_end > c_start:
                content = line_norm[c_start:c_end].strip()
                if content and len(content) > 10 and content not in seen_ids:
                    important_logs.append(f"🧠 [AI SUY LUẬN]: {content}")
                    seen_ids.add(content)

        # 2. Capture Tool Calls (Deduplicated by ID)
        if "'name':" in line_norm and "'id': 'call_" in line_norm:
            # Pattern: 'name': 'search_flights', 'args': {'origin': 'Hà Nội', ...}, 'id': 'call_abc'
            match = re.search(r"'name': '(.*?)', 'args': (\{.*?\})', 'id': '(call_.*?)'", line_norm)
            if match:
                t_name, t_args, t_id = match.groups()
                if t_id not in seen_ids:
                    important_logs.append(f"🛠️ [GỌI CÔNG CỤ]: {t_name}({t_args})")
                    seen_ids.add(t_id)
        
        # 3. Capture Tool Results (Deduplicated by tool_call_id)
        if "ToolMessage(content='" in line_norm:
            id_match = re.search(r"tool_call_id='(.*?)'", line_norm)
            if id_match:
                t_id = id_match.group(1)
                if t_id + "_res" not in seen_ids:
                    c_start = line_norm.find("content='") + 9
                    c_end = line_norm.find("', name=", c_start)
                    content = line_norm[c_start:c_end].replace('\\n', '\n').strip()
                    if "HumanMessage" not in content and len(content) > 0:
                        important_logs.append(f"✅ [KẾT QUẢ]:\n{content}")
                        seen_ids.add(t_id + "_res")

    return "\n\n".join(important_logs) if important_logs else "Agent trả lời trực tiếp."

# --- UNIFIED UI & LOGGING CODE ---
import streamlit as st
from agent import create_travel_agent
from langchain_core.messages import HumanMessage, AIMessage

# --- PAGE CONFIG ---
st.set_page_config(page_title="TravelBuddy AI", page_icon="✈️", layout="wide")

# --- CUSTOM CSS ---
st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%); }
    .main { background-color: rgba(255, 255, 255, 0.85); border-radius: 20px; padding: 2rem; }
    h1 { color: #1e3c72; text-align: center; }
</style>
""", unsafe_allow_html=True)

# --- INITIALIZATION ---
if "travel_agent" not in st.session_state:
    st.session_state.travel_agent = create_travel_agent()
if "messages" not in st.session_state:
    st.session_state.messages = []
if "test_case_count" not in st.session_state:
    st.session_state.test_case_count = 0

# --- SIDEBAR ---
with st.sidebar:
    st.title("TravelBuddy 🌍")
    st.info("Log sẽ được tự động ghi vào file 'test_results.md'.")
    if st.button("Xóa lịch sử chat 🔄"):
        st.session_state.messages = []
        st.rerun()

# --- MAIN UI ---
st.title("✈️ TravelBuddy AI Assistant")
st.caption("Mọi lượt chat của bạn sẽ được tự động ghi log vào báo cáo.")

# Display history
for message in st.session_state.messages:
    role = "user" if isinstance(message, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(message.content)

# Chat input
if prompt := st.chat_input("Hôm nay bạn muốn đi đâu?"):
    st.session_state.test_case_count += 1
    user_msg = HumanMessage(content=prompt)
    st.session_state.messages.append(user_msg)
    with st.chat_message("user"):
        st.markdown(prompt)

    # Agent Response with AUTO-LOGGING to file
    with st.chat_message("assistant"):
        with st.spinner("TravelBuddy đang xử lý..."):
            # Capture the console output (debug=True reasoning)
            f_capture = io.StringIO()
            try:
                with redirect_stdout(f_capture):
                    response_state = st.session_state.travel_agent.invoke({
                        "messages": st.session_state.messages.copy()
                    })
                
                # Use the new cleaning function
                reasoning_log = clean_reasoning_log(f_capture.getvalue())
                full_response = response_state["messages"][-1].content
                st.markdown(full_response)
                st.session_state.messages.append(AIMessage(content=full_response))
                
                # --- WRITE TO TEST_RESULTS.MD AUTOMATICALLY ---
                with open("test_results.md", "a", encoding="utf-8") as f:
                    f.write(f"\n\n---\n\n### [MANUAL TEST CASE {st.session_state.test_case_count}] Query: {prompt}\n")
                    f.write(f"*Thời gian: {datetime.datetime.now()}*\n\n")
                    f.write("#### Console Reasoning Log (Debug):\n")
                    f.write("```text\n")
                    f.write(reasoning_log)
                    f.write("\n```\n\n")
                    f.write(f"#### Agent Final Response:\n\n{full_response}\n")
                    f.write("\n" + "="*50 + "\n")
                    
            except Exception as e:
                st.error(f"Lỗi Agent: {e}")
