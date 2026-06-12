# ==========================================
# PYTHON - Skalowanie, Płótno i Powrót do 0
# ==========================================
import serial
import time
from PIL import Image
import os

# --- KONFIGURACJA ---
PORT = 'COM6'  
BAUD = 115200
THRESHOLD = 128 

# Twarde wymiary przestrzeni roboczej w pikselach
MAX_W = 210
MAX_H = 105

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(SCRIPT_DIR, 'obrazek1.png')

try:
    arduino = serial.Serial(PORT, BAUD, timeout=1)
    time.sleep(2)  
    print("Połączono z grawerką pomyślnie!")

    # 1. Wczytanie oryginału
    img_original = Image.open(IMAGE_PATH).convert('L')
    orig_w, orig_h = img_original.size

    # 2. Obliczenie współczynnika skalowania (aby nic nie uciąć i zachować proporcje)
    ratio = min(MAX_W / orig_w, MAX_H / orig_h)
    new_w = int(orig_w * ratio)
    new_h = int(orig_h * ratio)

    # 3. Zmiana rozmiaru oryginalnego obrazka
    img_resized = img_original.resize((new_w, new_h), Image.Resampling.LANCZOS)

    # 4. Utworzenie idealnie białego płótna 210x105 pikseli (255 = biały)
    canvas = Image.new('L', (MAX_W, MAX_H), 255)
    
    # 5. Wyliczenie marginesów, żeby wyśrodkować obrazek na płótnie
    offset_x = (MAX_W - new_w) // 2
    offset_y = (MAX_H - new_h) // 2
    
    # 6. Wklejenie obrazka na środek płótna
    canvas.paste(img_resized, (offset_x, offset_y))
    img = canvas # Od teraz pracujemy na naszym płótnie 210x105

    width, height = img.size     
    print(f"Obraz wyśrodkowany i przygotowany. Rozmiar ostateczny: {width}x{height} px")

    # Skanowanie rastrowe
    for y in range(height):
        for x in range(width):
            pixel = img.getpixel((x, y))
            
            laser_val = '1' if pixel < THRESHOLD else '0'
            machine_y = (height - 1) - y
            
            command = f"X{x}Y{machine_y}L{laser_val}\n"
            arduino.write(command.encode())
            
            while True:
                if arduino.in_waiting > 0:
                    response = arduino.readline().decode().strip()
                    if "OK" in response:
                        break
        
        print(f"Postęp: {int(((y + 1) / height) * 100)}%")

    # --- NOWA FUNKCJA: POWRÓT DO ZERA ---
    print("Zakończono grawerowanie. Powrót na pozycję startową (0,0)...")
    arduino.write("X0Y0L0\n".encode())
    
    while True:
        if arduino.in_waiting > 0:
            response = arduino.readline().decode().strip()
            if "OK" in response:
                break

    print("Maszyna zaparkowana i gotowa do kolejnego zadania!")
    arduino.close()

except Exception as e:
    print(f"Wystąpił błąd podczas pracy programu: {e}")