#one foundational antiforensic practise is the secure deletion of files, ensuring that once removed, a file cannot be recovered
#The following python script demonstreates a method of overwritting and deleting a file, rendering it unrecoverble

import os
import random

def secure_delete(file_path,passes=3):
    if not os.path.isfile(file_path):
        print("File NOT FOund:",file_path)
        return
    
    with open(file_path,"ba+") as file:
        length = file.tell()
        for pass_num in range(passes):
            file.seek(0)
            file.write(random.randbytes(length))
        os.remove(file_path)

secure_delete("sensitive_document.txt")
