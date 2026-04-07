import socket
import time

# --- KONFIGURACJA SZEFA ---
PRINTER_IP = "192.168.0.112"
PORT = 9100

def freedom_printer_init():
    """
    V2: Protokół Wolności dla Epson XP-530.
    Dodano mechanizm budzenia i wydłużony czas oczekiwania.
    """
    
    # Sekwencje sterujące ESC/P-R
    # Próba "pukania" do drzwi różnymi metodami
    WAKE_UP = b'\x00\x00\x00\x0a' # Pusty pakiet na rozruch
    ENTER_REMOTE_MODE = b'\x1b\x01@EJL 1284.4\x0a'
    GET_INFO = b'@EJL ID\x0a'

    print(f"--- ROZPOCZYNAMY OPERACJĘ: WOLNOŚĆ DLA DRUKARKI (V2) ---")
    print(f"Szefie, uderzamy pod adres: {PRINTER_IP}:{PORT}...")

    try:
        # Tworzymy połączenie
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            # Zwiększamy timeout do 20s, bo Epson XP potrafi "zasnąć" na Wi-Fi
            s.settimeout(20) 
            s.connect((PRINTER_IP, PORT))
            
            print("[+] Połączenie fizyczne nawiązane. Budzę maszynę...")
            s.sendall(WAKE_UP)
            time.sleep(2) # Dajemy jej 2 sekundy na "otarcie oczu"
            
            print("[+] Próba wejścia w tryb serwisowy...")
            s.sendall(ENTER_REMOTE_MODE)
            time.sleep(1) 
            
            print("[+] Żądanie identyfikacji (ID)...")
            s.sendall(GET_INFO)
            
            # Czekamy na odpowiedź
            print("[*] Czekam na dane z wnętrza (może to chwilę potrwać)...")
            response = s.recv(2048) # Zwiększamy bufor odbioru
            
            if response:
                print("\n--- SUKCES: ODPOWIEDŹ Z WNĘTRZA ---")
                # Próbujemy odczytać dane jako tekst, ignorując błędy binarne
                decoded_data = response.decode('ascii', errors='ignore').strip()
                print(f"Dane: {decoded_data}")
                print("----------------------------------")
                
                if "XP-530" in decoded_data or "EPSON" in decoded_data:
                    print(f"\nStanisław Kozioł melduje: Mamy ją! XP-530 jest pod naszą kontrolą.")
                    print("Teraz możemy przygotować procedurę resetu pampersa.")
                else:
                    print("\nOdebrano dane, ale format jest nietypowy. Prawdopodobnie tryb binarny.")
                    print(f"Surowe bajty: {response.hex()[:50]}...")
            else:
                print("[-] Drukarka odebrała połączenie, ale nie odesłała ani jednego bajtu.")

    except socket.timeout:
        print("[-] BŁĄD: Timeout (V2). Drukarka nadal milczy.")
        print("WSKAZÓWKA: Szefie, podejdz do drukarki i upewnij się, że ekran jest podświetlony.")
        print("Jeśli jest w głębokim uśpieniu, Wi-Fi czasem odcina stos serwisowy.")
    except Exception as e:
        print(f"[-] KRYTYCZNY BŁĄD: {e}")

if __name__ == "__main__":
    freedom_printer_init()