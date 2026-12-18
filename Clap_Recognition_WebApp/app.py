import streamlit as st
import serial
import time
from streamlit_autorefresh import st_autorefresh

# ---------------- SETTINGS ----------------
PORT = "COM7"
BAUD_RATE = 9600
DETECTION_DISPLAY_TIME = 1.5

st.set_page_config(
    page_title="Live Clap Detector",
    page_icon="👏",
    layout="wide"
)

st.title("👏 Live Clap Detection System")
st.caption("Real-time clap event display from Arduino Uno")
st.divider()

# Refresh the dashboard continuously.
st_autorefresh(interval=150, key="live_refresh")

# Keep one serial connection across Streamlit reruns.
@st.cache_resource
def connect_arduino():
    board = serial.Serial(PORT, BAUD_RATE, timeout=0.1)
    time.sleep(2)  # Uno may reset when the serial port opens.
    board.reset_input_buffer()
    return board

# Session state: latest event only. No counters or detection history.
if "last_event_time" not in st.session_state:
    st.session_state.last_event_time = 0.0

if "last_event" not in st.session_state:
    st.session_state.last_event = ""

if "last_message" not in st.session_state:
    st.session_state.last_message = "Waiting for Arduino serial data..."

try:
    arduino = connect_arduino()

    # Read every complete line currently waiting on COM7.
    while arduino.in_waiting:
        raw_line = arduino.readline()
        message = raw_line.decode("utf-8", errors="ignore").strip()

        if not message:
            continue

        st.session_state.last_message = message
        upper = message.upper()

        # Only treat completed pattern/event messages as detections.
        # Ignore intermediate "Clap detected: 1/2/3" debug messages.
        is_pattern_event = (
            upper.startswith("ONE CLAP")
            or upper.startswith("TWO CLAPS")
            or upper.startswith("THREE CLAPS")
            or upper.startswith("MORE THAN 3 CLAPS")
            or upper.startswith("PATTERN:")
        )

        if is_pattern_event:
            st.session_state.last_event = message
            st.session_state.last_event_time = time.time()

    st.success(f"Arduino Uno connected on {PORT}")

except (serial.SerialException, OSError) as error:
    st.error(f"Arduino not connected or {PORT} is unavailable.")
    st.caption("Connect the Uno and make sure Arduino Serial Monitor is closed.")
    st.code(str(error))

    if st.button("Retry connection"):
        connect_arduino.clear()
        st.rerun()

    st.stop()

st.divider()
st.subheader("Live Detection")

if (
    st.session_state.last_event
    and time.time() - st.session_state.last_event_time < DETECTION_DISPLAY_TIME
):
    st.success("👏 CLAP DETECTED")
    st.write(st.session_state.last_event)
else:
    st.info("🎤 LISTENING — NO CLAP EVENT RECEIVED")

st.divider()
st.subheader("Latest Arduino Message")
st.code(st.session_state.last_message)

st.caption(
    "Live detector display only. No clap totals, statistics, or detection history."
)
