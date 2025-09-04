import os
import shutil
import time

def file_remover():
    path = "C:/Users/tariq/AppData/Local/Temp"
    current_time = time.time()
    for file in os.scandir(path):
        try:
            file_mod_time = os.path.getmtime(file.path)
            age_of_file = current_time - file_mod_time
            threshhold = (48 * 60 * 60)
            if (age_of_file > threshhold):
                if (file.is_file()):
                    if (file.path.endswith((".log", ".dat", ".xml"))):
                        # print(f"{file} is a file")
                        os.remove(file.path)
                elif (file.is_dir()):
                    shutil.rmtree(file.path)
                else:
                    pass
        except PermissionError:
            pass
file_remover()