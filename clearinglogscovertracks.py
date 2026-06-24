import os

def clear_log (file_path,backup=False):
    if backup:
        os.system(f"cp{file_path}{file_path}.bak")
    open(file_path,'W').close()

clear_log('/var/log/auth.log',backup = True)
