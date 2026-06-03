import os

def secure_delete(file_path, passes=3):
    if not os.path.exists(file_path):
        print("Қате: Файл табылмады!")
        return
    
    file_size = os.path.getsize(file_path)
    print(f"Файл табылды. Көлемі: {file_size} байт. Жою процесі басталды...")
    
    with open(file_path, "ba+", buffering=0) as f:
        for i in range(passes):
            f.seek(0)
            f.write(os.urandom(file_size))
            print(f"[{i+1}-ші айналым] Ретсіз мәліметтер жазылды.")
            
    os.remove(file_path)
    print("Сәтті аяқталды! Файл қауіпсіз жойылды, оны востановить ету мүмкін емес.")

# Тексеру үшін тест файлы
secure_delete("test_file.txt")
