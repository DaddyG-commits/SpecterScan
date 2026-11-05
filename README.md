# ⚡ SpectreScan // Production OSINT & Vulnerability Suite

**SpectreScan** is a high-performance, desktop-based Open Source Intelligence (OSINT) and vulnerability reconnaissance suite wrapped in a custom, immersive cyberpunk-inspired UI. Built with Python and CustomTkinter, it provides security researchers and developers with a rapid surface-mapping dashboard.

---

## 🚀 Key Features

* **DNS Resolution & Mapping**: Instantly queries network sockets to translate target domains into active IP addresses[span_0](start_span)[span_0](end_span).
* **TCP Port Profiling**: Performs multi-threaded socket audits across critical ports (21, 22, 25, 53, 80, 443, 8080, 8443) to identify exposed attack vectors[span_1](start_span)[span_1](end_span).
* **HTTP Security Header Audit**: Analyzes live TLS/HTTP connections for missing security baselines (such as `X-Frame-Options`, `Content-Security-Policy`, and `HSTS`)[span_2](start_span)[span_2](end_span).
* **Sub-Domain Enumeration**: Bruteforces common auxiliary host environments (`dev`, `api`, `admin`, `staging`, etc.) to map hidden infrastructure[span_3](start_span)[span_3](end_span).
* **Asynchronous GUI Architecture**: Utilizes thread-safe queues (`queue.Queue`) to stream real-time results into a neon-styled terminal console without freezing the interface.

---

## 🛠️ Project Structure

```text
├── acescanner.py       # Main application script & scanning core[span_4](start_span)[span_4](end_span)
└── requirements.txt    # Project dependencies and version bounds[span_5](start_span)[span_5](end_span)


📦 Installation & Setup
1. Prerequisites
Ensure you have Python 3.8+ installed on your system.
2. Install Dependencies
Navigate to your project directory and install the required packages using the requirements.txt file:
 
bash pip install -r requirements.txt

(This automatically installs ⁠customtkinter>=5.2.0⁠ and ⁠requests>=2.31.0⁠) 


💡 Usage Guide
1. Launch the application.
2. Type your target domain into the entry box (e.g., ⁠target.com⁠) or paste a full URL (protocols are stripped automatically).  
3. Click ENGAGE ENGINE (or press ⁠Enter⁠) to execute the live scan cluster.  
4. Watch the real-time operational telemetry stream directly into the terminal console.  

⚠️ Disclaimer
This tool is designed strictly for authorized security auditing, educational purposes, and defensive reconnaissance. Ensure you have explicit written permission from the target system owner before executing network or vulnerability scans.


