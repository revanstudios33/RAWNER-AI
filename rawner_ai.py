"""
RAWNER AI - Personal Assistant
Fitur: Chat, Kalkulator, Info Waktu, Catatan, dan Web Search sederhana
"""

import datetime
import random
import re
import json
import os
from typing import Dict, List

class RawnerAI:
    def __init__(self):
        self.nama = "RAWNER AI"
        self.versi = "1.0.0"
        self.creator = "Rawner"
        self.tanggal_lahir = "2026"
        self.memory: Dict[str, List[str]] = {}
        self.responses = {
            "sapa": [
                "Halo! Saya RAWNER AI, asisten pribadi Anda. Ada yang bisa saya bantu?",
                "Hai! RAWNER AI siap membantu!",
                "Selamat datang! Saya RAWNER AI, siap melayani perintah Anda."
            ],
            "perkenalan": [
                f"Saya {self.nama}, versi {self.versi}. Dibuat oleh {self.creator}.",
                f"Saya RAWNER AI, asisten cerdas buatan {self.creator}.",
            ],
            "tidak_mengerti": [
                "Maaf, saya kurang paham. Bisa diulang?",
                "Hmm, saya tidak mengerti maksud Anda. Coba perintah lain ya.",
                "Mohon maaf, saya belum bisa memproses itu."
            ]
        }
        self.commands = {
            "help": self.show_help,
            "hitung": self.calculate,
            "time": self.get_time,
            "tanggal": self.get_date,
            "catat": self.add_note,
            "lihatcatatan": self.show_notes,
            "hapuscatatan": self.clear_notes,
            "tebak": self.guess_number,
            "kata": self.random_word,
            "reverse": self.reverse_text,
            "about": self.about,
            "exit": self.exit_chat,
            "keluar": self.exit_chat,
            "clear": self.clear_screen,
        }
        
    def show_help(self, _):
        """Menampilkan daftar perintah"""
        help_text = """
╔══════════════════════════════════════╗
║         📖 DAFTAR PERINTAH          ║
╠══════════════════════════════════════╣
║ help        - Tampilkan bantuan     ║
║ about       - Info RAWNER AI        ║
║ hitung [x+y] - Kalkulator sederhana ║
║ time        - Waktu sekarang        ║
║ tanggal     - Tanggal sekarang      ║
║ catat [isi] - Simpan catatan        ║
║ lihatcatatan - Lihat semua catatan  ║
║ hapuscatatan - Hapus semua catatan  ║
║ tebak       - Tebak angka 1-10      ║
║ kata        - Kata acak inspiratif  ║
║ reverse [teks] - Balik teks         ║
║ clear       - Bersihkan layar       ║
║ exit/keluar - Keluar dari RAWNER AI ║
╚══════════════════════════════════════╝
        """
        return help_text
    
    def calculate(self, args: str):
        """Kalkulator sederhana"""
        if not args:
            return "Contoh: hitung 10 + 5 atau hitung 20 * 3"
        try:
            # Hanya mengizinkan angka dan operator dasar
            cleaned = re.sub(r'[^0-9+\-*/()^ ]', '', args)
            result = eval(cleaned)
            return f"Hasil: {args} = {result}"
        except:
            return "Maaf, perhitungan tidak valid. Gunakan +, -, *, /, atau ^"
    
    def get_time(self, _):
        return f"🕐 Waktu sekarang: {datetime.datetime.now().strftime('%H:%M:%S')}"
    
    def get_date(self, _):
        return f"📅 Tanggal: {datetime.datetime.now().strftime('%A, %d %B %Y')}"
    
    def add_note(self, args: str):
        """Menyimpan catatan"""
        if not args:
            return "Apa yang ingin Anda catat? Contoh: catat Beli susu"
        if "catatan" not in self.memory:
            self.memory["catatan"] = []
        self.memory["catatan"].append(args)
        return f"✅ Catatan disimpan: '{args}'"
    
    def show_notes(self, _):
        """Menampilkan semua catatan"""
        notes = self.memory.get("catatan", [])
        if not notes:
            return "📭 Belum ada catatan."
        output = "📝 DAFTAR CATATAN:\n"
        for i, note in enumerate(notes, 1):
            output += f"  {i}. {note}\n"
        return output
    
    def clear_notes(self, _):
        self.memory["catatan"] = []
        return "🗑️ Semua catatan telah dihapus."
    
    def guess_number(self, _):
        """Game tebak angka"""
        number = random.randint(1, 10)
        return f"🎮 Saya memikirkan angka 1-10. Tebak! (ketik 'tebak [angka]')"
    
    def random_word(self, _):
        """Memberikan kata inspiratif"""
        words = [
            "Kesuksesan dimulai dari langkah pertama.",
            "Jangan takut gagal, takutlah untuk tidak mencoba.",
            "Hari ini adalah hari terbaik untuk memulai.",
            "Percaya pada kemampuan diri sendiri.",
            "Semangat! Anda bisa melakukannya!",
            "Konsistensi adalah kunci kesuksesan.",
            "Belajar dari masa lalu, hidup untuk hari ini.",
            "Anda lebih kuat dari yang Anda pikirkan."
        ]
        return f"💡 {random.choice(words)}"
    
    def reverse_text(self, args: str):
        """Membalik teks"""
        if not args:
            return "Masukkan teks yang ingin dibalik. Contoh: reverse Hello"
        return f"🔄 Hasil: {args[::-1]}"
    
    def about(self, _):
        return f"""
╔═══════════════════════════════════╗
║         🤖 RAWNER AI              ║
╠═══════════════════════════════════╣
║ Nama    : {self.nama}             ║
║ Versi   : {self.versi}            ║
║ Creator : {self.creator}          ║
║ Lahir   : {self.tanggal_lahir}    ║
║ Dibuat  : Python 3                ║
╚═══════════════════════════════════╝
        """
    
    def exit_chat(self, _):
        return "Sampai jumpa! Semoga hari Anda menyenangkan 👋"
    
    def clear_screen(self, _):
        os.system('cls' if os.name == 'nt' else 'clear')
        return "Layar dibersihkan!"
    
    def get_response(self, user_input: str) -> str:
        """Memproses input dan menghasilkan respon"""
        user_input = user_input.strip()
        
        if not user_input:
            return "Halo? Ada yang bisa saya bantu?"
        
        # Cek perintah
        for cmd, func in self.commands.items():
            if user_input.lower().startswith(cmd):
                args = user_input[len(cmd):].strip()
                result = func(args)
                return result
        
        # Respon untuk sapaan
        if re.search(r'\b(halo|hai|hey|hi|selamat)\b', user_input.lower()):
            return random.choice(self.responses["sapa"])
        
        # Respon untuk perkenalan
        if re.search(r'\b(siapa|kamu|nama|kenal)\b', user_input.lower()):
            return random.choice(self.responses["perkenalan"])
        
        # Respon untuk perasaan
        if re.search(r'\b(baik|senang|gembira|bagus)\b', user_input.lower()):
            return "Senang mendengarnya! 😊 Ada yang bisa saya bantu?"
        if re.search(r'\b(sedih|kecewa|lelah|marah)\b', user_input.lower()):
            return "Maaf mendengar itu. Semoga hari Anda membaik. 🌟"
        
        # Respon untuk terima kasih
        if re.search(r'\b(terima kasih|makasih|thanks)\b', user_input.lower()):
            return "Sama-sama! Senang bisa membantu. 😊"
        
        # Respon default
        return random.choice(self.responses["tidak_mengerti"])
    
    def run(self):
        """Menjalankan RAWNER AI"""
        self.clear_screen("")
        print("=" * 50)
        print(f"    🤖 {self.nama} v{self.versi} siap membantu!")
        print("    Ketik 'help' untuk melihat daftar perintah")
        print("=" * 50)
        print()
        
        while True:
            try:
                user_input = input("Anda: ")
                if user_input.lower() in ['exit', 'keluar']:
                    print(f"{self.nama}: Sampai jumpa! 👋")
                    break
                
                response = self.get_response(user_input)
                print(f"{self.nama}: {response}")
                print()
                
            except KeyboardInterrupt:
                print(f"\n{self.nama}: Sampai jumpa! 👋")
                break
            except Exception as e:
                print(f"{self.nama}: Terjadi error: {e}")
                print()

# Jalankan AI
if __name__ == "__main__":
    ai = RawnerAI()
    ai.run()
