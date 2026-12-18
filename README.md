# Clap Pattern Detector

A real-time Streamlit dashboard that connects to an Arduino Uno over serial and displays detected clap pattern events live.

## Project Structure

```text
Clap_Pattern_Detector/
├── Clap_Recognition_WebApp/
│   └── app.py          # Streamlit dashboard for live Arduino serial monitoring
├── .gitignore
└── README.md
```

> **Note:** This repository currently contains the Streamlit web application. The Arduino sketch (`.ino`) that sends clap messages over serial is not yet included in this repo.

## Features

- Connects to an Arduino Uno over a serial port and caches the connection across Streamlit reruns (`@st.cache_resource`).
- Continuously refreshes the UI every 150 ms using `streamlit-autorefresh`.
- Displays a live **CLAP DETECTED** banner for 1.5 seconds when a completed clap pattern message is received.
- Shows the latest raw serial message received from the Arduino Uno (with no counters, statistics, or detection history).
- Includes connection error handling with a **Retry connection** button.

## Configuration

The serial and display settings are defined at the top of [Clap_Recognition_WebApp/app.py](Clap_Recognition_WebApp/app.py):

| Constant | Default Value | Description |
| :--- | :--- | :--- |
| `PORT` | `"COM7"` | Serial port where the Arduino Uno is connected |
| `BAUD_RATE` | `9600` | Serial baud rate (must match the Arduino sketch) |
| `DETECTION_DISPLAY_TIME` | `1.5` | Seconds to display a detected clap event banner |

## Expected Serial Messages

The app listens for newline-terminated UTF-8 messages from the Arduino Uno. A message triggers the **CLAP DETECTED** alert if (case-insensitively) it starts with any of the following prefixes:

- `ONE CLAP`
- `TWO CLAPS`
- `THREE CLAPS`
- `MORE THAN 3 CLAPS`
- `PATTERN:`

All other non-empty lines (such as intermediate debug output like `Clap detected: 1/2/3`) are still shown under **Latest Arduino Message** without triggering a completed pattern alert.

## Prerequisites

- Python 3.x
- Arduino Uno connected via USB running compatible clap-detection firmware at `9600` baud
- Python packages:
  - `streamlit`
  - `pyserial`
  - `streamlit-autorefresh`

## Getting Started

1. **Clone the repository:**
   ```bash
   git clone https://github.com/shivamauti155-star/Clap_Pattern_Detector.git
   cd Clap_Pattern_Detector
   ```

2. **Install dependencies:**
   ```bash
   pip install streamlit pyserial streamlit-autorefresh
   ```

3. **Connect the Arduino Uno:**
   - Plug in the Arduino Uno via USB.
   - Make sure the **Arduino Serial Monitor** is closed so the port is available.
   - Update `PORT` in `Clap_Recognition_WebApp/app.py` if your board is on a port other than `COM7` (e.g., another `COM` port on Windows, `/dev/ttyACM0` on Linux, or `/dev/cu.usbmodem*` on macOS).

4. **Run the Streamlit app:**
   ```bash
   streamlit run Clap_Recognition_WebApp/app.py
   ```
