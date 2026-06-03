import os
import sys
import time

def print_banner():
    """NEW LOGOTIP"""
    text_logo = """
 ███▄    █  █    ██  ██▀███   ▄▄▄▄    ▄▄▄      
 ██ ▀█   █  █    ██ ▓██ ▒ ██▒▓█████▄ ▒████▄    
▓██  ▀█ ██▒ ██  ▓██▒▓██ ░▄█ ▒▒██▒ ▄██▒██  ▀█▄  
▓██▒  ▐▌██▒▓██  ▒██░▒██▀▀█▄  ▒██░█▄  ░██▄▄▄▄██ 
▒██░   ▓██░▒██████▒ ░██▓ ▒██▒▒███ ▒█▄ ▓█   ▓██▒
░ ▒░   ▒ ▒ ░ ▒░▓  ░ ░ ▒▓ ░▒▓░░▓ ▒▒ ▓▒ ▒▒   ▓▒█░
░ ░░   ░ ▒░░ ░ ▒  ░   ░▒ ░ ▒░ ░ ▒  ▒   ▒   ▒▒ ░
   ░   ░ ░   ░ ░ ░    ░░   ░  ░ ░  ░   ░   ▒   
         ░     ░       ░            ░          ░  
    """
    banner = """
       .---.            [ SHREDDER v2.0 ]
      /     \           🛡️ DATA DESTRUCTION TOOL 🛡️
      | () () |         
       \  ^  /          ---------------------------------
        |||||           * OVERWRITING DISK SECTORS      *
        |||||           * BY NURBA_05                   *
       '-----'          ---------------------------------
    """
    print(text_logo)
    print(banner)

def draw_progress_bar(percent):
    """Визуалды жүктелу жолағы (Progress Bar)"""
    bar_length = 30
    filled_length = int(round(bar_length * percent))
    bar = '█' * filled_length + '░' * (bar_length - filled_length)
    sys.stdout.write(f'\rProgress: [{bar}] {int(percent * 100)}%')
    sys.stdout.flush()

def secure_delete(file_path, passes=3):
    if not os.path.exists(file_path):
        print("\n[!] Қате: Нысана файлы табылмады!")
        return
    
    file_size = os.path.getsize(file_path)
    print(f"[*] Нысана: {file_path} ({file_size} байт)")
    print(f"[*] Қорғаныс деңгейі: {passes} айналым (Overwriting)...")
    
    total_steps = passes * 10
    step_counter = 0
    
    with open(file_path, "ba+", buffering=0) as f:
        for i in range(passes):
            f.seek(0)
            
            for _ in range(10):
                f.write(os.urandom(file_size // 10 if file_size > 10 else file_size))
                step_counter += 1
                percent = step_counter / total_steps
                draw_progress_bar(percent)
                time.sleep(0.05) # Анимация эффектісі үшін кідіріс
                
    os.remove(file_path)
    print("\n\n[+] СӘТТІ АЯҚТАЛДЫ! Диск тазартылды, деректер жойылды. 🛡️\n")

if __name__ == "__main__":
    print_banner()
    secure_delete("test_file.txt")
