import customtkinter as ctk
import requests
import socket
import threading
import queue
from urllib.parse import urlparse

# True Cyberpunk UI Configuration
ctk.set_appearance_mode("dark")

class AceScanner(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("AceMiles Labs // Production OSINT & Vulnerability Suite")
        self.geometry("950x680")
        self.configure(fg_color="#05050A") # Deep obsidian black background

        # Master 2-Color Branding Matrix (Neon Purple & White)
        self.purple_neon = "#BC13FE"   
        self.text_white = "#FFFFFF"
        self.dark_bg = "#0D0D1A"

        # Thread-safe queue for UI communication from background threads
        self.queue = queue.Queue()

        # --- HEADER ---
        self.header = ctk.CTkLabel(
            self, text="🕵️ ACEMILES HQ // LIVE OSINT & SUB-DOMAIN ENUMERATOR", 
            font=ctk.CTkFont(family="Impact", size=24),
            text_color=self.purple_neon
        )
        self.header.pack(pady=15)

        # --- TARGET INPUT CONTROL ---
        self.input_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.input_frame.pack(fill="x", padx=30, pady=5)

        self.target_entry = ctk.CTkEntry(
            self.input_frame, 
            placeholder_text="Enter target domain name (e.g., target.com)",
            font=("Courier New", 14, "bold"),
            fg_color=self.dark_bg,
            border_color=self.purple_neon,
            text_color=self.text_white,
            height=40
        )
        self.target_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        # Bind the Enter key to launch the scan directly
        self.target_entry.bind("<Return>", lambda event: self.start_scan_thread())

        self.btn_scan = ctk.CTkButton(
            self.input_frame, text="ENGAGE ENGINE", 
            font=ctk.CTkFont(family="Impact", size=18),
            fg_color="#1A0033", 
            hover_color=self.purple_neon, 
            text_color=self.text_white,
            border_color=self.purple_neon,
            border_width=1,
            height=40,
            command=self.start_scan_thread
        )
        self.btn_scan.pack(side="right", ipadx=15)

        # --- PROGRESS METRIC ---
        self.progress_bar = ctk.CTkProgressBar(self, progress_color=self.purple_neon, fg_color="#1A1A3A")
        self.progress_bar.pack(fill="x", padx=30, pady=15)
        self.progress_bar.set(0)

        # --- LIVE TERMINAL CONSOLE ---
        self.terminal_output = ctk.CTkTextbox(
            self, 
            font=("Courier New", 14, "bold"), 
            fg_color=self.dark_bg, 
            text_color=self.text_white, 
            wrap="word",
            border_color=self.purple_neon,
            border_width=2
        )
        self.terminal_output.pack(fill="both", expand=True, padx=30, pady=(0, 20))
        
        self.print_to_terminal(">> Ready. Input an operational target domain to execute a live scan cluster.\n")
        
        # Start checking the queue for updates from background threads
        self.process_queue()

    def print_to_terminal(self, text, is_important=False):
        """Thread-safe queue approach to append text to the terminal."""
        self.queue.put((text, is_important))

    def process_queue(self):
        """Consumes messages from the thread queue safely on the main GUI thread."""
        try:
            while True:
                text, is_important = self.queue.get_nowait()
                self.terminal_output.configure(text_color=self.purple_neon if is_important else self.text_white)
                self.terminal_output.insert("end", text)
                self.terminal_output.see("end")
                self.queue.task_done()
        except queue.Empty:
            pass
        # Poll the queue every 50ms
        self.after(50, self.process_queue)

    def start_scan_thread(self):
        target = self.target_entry.get().strip()
        if not target:
            self.print_to_terminal("[!] Error: Target host field required.\n", is_important=True)
            return
        
        # Strip protocols out automatically if user drops full links
        if "://" in target:
            target = urlparse(target).netloc

        self.btn_scan.configure(state="disabled")
        threading.Thread(target=self.run_scanner_core, args=(target,), daemon=True).start()

    def run_scanner_core(self, domain):
        # Clear terminal safely by queueing text reset or handling directly if preferred
        # For simplicity, we write a clear command or let it append stream updates
        self.queue.put(("\n" + "="*60 + f"\n", True))
        self.queue.put((f"🔍 ESTABLISHING CONTEXT: RUNNING RECON AGAINST -> {domain}\n", True))
        self.progress_bar.set(0.05)

        # 1. ACTUAL DNS RESOLUTION
        self.print_to_terminal("[~] Querying network sockets for IP mapping... ")
        try:
            ip_addr = socket.gethostbyname(domain)
            self.print_to_terminal(f"RESOLVED -> {ip_addr}\n", is_important=False)
        except Exception:
            self.print_to_terminal("FAILED (Target might be down or invalid)\n", is_important=True)
            self.btn_scan.configure(state="normal")
            return
        
        self.progress_bar.set(0.2)

        # 2. ACTUAL RECON PORT SCANNING (Multi-threaded worker approach)
        self.print_to_terminal(f"\n⚡ MAP SYSTEM SURFACE: SCANNING TCP PORT PROFILE...\n", is_important=True)
        ports_to_audit = [21, 22, 25, 53, 80, 443, 8080, 8443]
        
        for port in ports_to_audit:
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.3)
                result = s.connect_ex((ip_addr, port))
                if result == 0:
                    self.print_to_terminal(f"    [+] Port {port:<5} | STATE: OPEN\n")
                s.close()
            except Exception:
                pass
        
        self.progress_bar.set(0.5)

        # 3. ACTUAL LIVE HTTP SECURITY HEADER FOOTPRINTING
        self.print_to_terminal(f"\n🛡️  AUDITING LIVE HTTP SECURITY HEADER ARCHITECTURE...\n", is_important=True)
        try:
            target_url = f"https://{domain}"
            response = requests.get(target_url, timeout=4, headers={"User-Agent": "AceScanner/1.0"}, verify=True)
            headers = response.headers
            
            critical_headers = {
                "X-Frame-Options": "Clickjacking vulnerability vector present",
                "Content-Security-Policy": "XSS script mitigation layer missing",
                "Strict-Transport-Security": "MITM threat / SSL strip vector exposed",
                "X-Content-Type-Options": "MIME type sniffing override allowed"
            }
            
            for header, issue in critical_headers.items():
                if header in headers:
                    self.print_to_terminal(f"    [✓] {header:<28} -> CONFIG OPERATIONAL\n")
                else:
                    self.print_to_terminal(f"    [⚠️] {header:<28} -> MISSING ({issue})\n", is_important=True)
        except Exception:
            self.print_to_terminal(f"    [✗] Critical Error connecting via TLS/HTTP to endpoint.\n", is_important=True)

        self.progress_bar.set(0.7)

        # 4. ACTUAL ACTIVE SUB-DOMAIN ENUMERATION
        self.print_to_terminal(f"\n🧬 BRUTEFORCING HOST ENVIRONMENT SUB-DOMAINS...\n", is_important=True)
        common_subs = ["www", "api", "dev", "staging", "admin", "mail", "blog", "vpn", "shop", "test", "portal"]
        
        for sub in common_subs:
            check_domain = f"{sub}.{domain}"
            try:
                sub_ip = socket.gethostbyname(check_domain)
                self.print_to_terminal(f"    [💎] Found Alive: {check_domain:<25} -> Mapping: {sub_ip}\n", is_important=True)
            except socket.gaierror:
                pass 

        # --- SCAN COMPLETE COMPLETION SIGNAL ---
        self.progress_bar.set(1.0)
        self.print_to_terminal(f"\n──────────────────────────────────────────────────────────────\n", is_important=True)
        self.print_to_terminal(f"[SUCCESS] PRODUCTION SCAN ARRAY COMPLETED.\n", is_important=True)
        
        # Re-enable button on the main thread via queue or direct thread-safe toggle
        self.queue.put(("ENABLE_BUTTON", False))

    def process_queue(self):
        """Consumes messages from the thread queue safely on the main GUI thread."""
        try:
            while True:
                item = self.queue.get_nowait()
                if isinstance(item, tuple) and item[0] == "ENABLE_BUTTON":
                    self.btn_scan.configure(state="normal")
                else:
                    text, is_important = item
                    self.terminal_output.configure(text_color=self.purple_neon if is_important else self.text_white)
                    self.terminal_output.insert("end", text)
                    self.terminal_output.see("end")
                self.queue.task_done()
        except queue.Empty:
            pass
        self.after(50, self.process_queue)

if __name__ == "__main__":
    app = AceScanner()
    app.mainloop()
