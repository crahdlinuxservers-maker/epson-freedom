# 🖨️ PROJECT: EPSON LIBERATION (XP-530)
### "Hardware is not a subscription. We bought it, we own it."

## 🚩 MANIFEST
Kupujesz drukarkę. Płacisz za nią ciężko zarobionymi pieniędzmi. Przynosisz ją do domu, a ona... twierdzi, że nie jest Twoja. 

Korporacyjne łańcuchy pod postacią **chipów DRM** oraz zaprogramowanego **postarzania sprzętu** (tzw. "pampersy" / Waste Ink Pads) to cyfrowe kajdany. Ten projekt powstał, aby je zerwać. Nie będziemy płacić haraczu za prawo do używania własnego sprzętu.

**Wolność dla drukarek. Wolność dla użytkowników.**

---

## 🛠️ O PROJEKCIE
`Epson Liberation Tool` to niskopoziomowe narzędzie napisane w Pythonie, które komunikuje się bezpośrednio z procesorem drukarki **Epson XP-530** przez protokół TCP/IP (Wi-Fi).

### Cele projektu:
* **Independence:** Ominięcie blokad regionalnych i sprzętowych.
* **Audit:** Odczyt surowych danych z pamięci EEPROM urządzenia.
* **Zero Waste:** Resetowanie programowych liczników zużycia (pampersa), które blokują sprawny sprzęt.

---

## 🚀 JAK TO DZIAŁA?
Narzędzie wykorzystuje protokół **ESC/P-R** oraz tryb **IEEE 1284.4** do nawiązania dwukierunkowej komunikacji serwisowej na porcie `9100`.

### Wymagania:
- Python 3.x
- Stabilne połączenie sieciowe z drukarką

### Uruchomienie:
1. Skonfiguruj IP drukarki w pliku `freedom.py`.
2. Odpal skrypt:
   ```bash
   python freedom.py


   ⚖️ DISCLAIMER (OSTRZEŻENIE)
Ten projekt ma charakter czysto edukacyjny i badawczy (Reverse Engineering).

Robisz to na własną odpowiedzialność.

Gwarancja producenta? Zapomnij o niej – właśnie ją niszczymy, odzyskując wolność.

Autor nie odpowiada za to, jeśli Twoja drukarka zacznie parzyć kawę lub odleci w kosmos.

👤 AUTOR
Projekt prowadzony i rozwijany przez:
Stanisław Kozioł (crahdlinuxservers-maker)

"Jeśli nie możesz czegoś naprawić, to znaczy, że tego nie posiadasz."

© 2026 Hacktivism for Hardware Freedom.