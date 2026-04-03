import socket
import threading
import tkinter as tk
from tkinter import ttk

COMMON_PORTS = {
    21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP',
    53: 'DNS', 80: 'HTTP', 110: 'POP3', 135: 'RPC',
    139: 'NetBIOS', 143: 'IMAP', 443: 'HTTPS',
    445: 'SMB', 3306: 'MySQL', 3389: 'RDP'
}

class PortScannerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🌐 Network Port Scanner")
        self.root.geometry("700x500")
        self.root.configure(bg="#1e1e2f")

        # Title
        title = tk.Label(root, text="Network Port Scanner",
                         font=("Arial", 18, "bold"),
                         bg="#1e1e2f", fg="#00ffcc")
        title.pack(pady=10)

        # Frame
        frame = tk.Frame(root, bg="#2b2b3c")
        frame.pack(pady=10, padx=10, fill="x")

        # Target
        tk.Label(frame, text="Target IP / Hostname",
                 bg="#2b2b3c", fg="white").grid(row=0, column=0, padx=10, pady=5)
        self.target_entry = tk.Entry(frame, width=30)
        self.target_entry.grid(row=0, column=1)

        # Start Port
        tk.Label(frame, text="Start Port",
                 bg="#2b2b3c", fg="white").grid(row=1, column=0, padx=10, pady=5)
        self.start_entry = tk.Entry(frame)
        self.start_entry.insert(0, "1")
        self.start_entry.grid(row=1, column=1)

        # End Port
        tk.Label(frame, text="End Port",
                 bg="#2b2b3c", fg="white").grid(row=2, column=0, padx=10, pady=5)
        self.end_entry = tk.Entry(frame)
        self.end_entry.insert(0, "1024")
        self.end_entry.grid(row=2, column=1)

        # Buttons
        btn_frame = tk.Frame(root, bg="#1e1e2f")
        btn_frame.pack(pady=10)

        self.scan_btn = tk.Button(btn_frame, text="Start Scan",
                                 bg="#00cc66", fg="white",
                                 font=("Arial", 12, "bold"),
                                 command=self.start_scan)
        self.scan_btn.grid(row=0, column=0, padx=10)

        self.clear_btn = tk.Button(btn_frame, text="Clear",
                                  bg="#ff4d4d", fg="white",
                                  font=("Arial", 12, "bold"),
                                  command=self.clear_text)
        self.clear_btn.grid(row=0, column=1, padx=10)

        # Output Box
        self.output = tk.Text(root, bg="black", fg="#00ff00",
                              font=("Consolas", 10))
        self.output.pack(fill="both", expand=True, padx=10, pady=10)

    def scan_port(self, target, port):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            result = s.connect_ex((target, port))
            if result == 0:
                service = COMMON_PORTS.get(port, "Unknown")
                self.output.insert(tk.END, f"[+] Port {port} ({service}) is OPEN\n")
            s.close()
        except:
            pass

    def start_scan(self):
        target = self.target_entry.get()
        start = int(self.start_entry.get())
        end = int(self.end_entry.get())

        self.output.insert(tk.END, f"\n🔍 Scanning {target}...\n\n")

        for port in range(start, end + 1):
            thread = threading.Thread(target=self.scan_port, args=(target, port))
            thread.start()

    def clear_text(self):
        self.output.delete("1.0", tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = PortScannerGUI(root)
    root.mainloop()