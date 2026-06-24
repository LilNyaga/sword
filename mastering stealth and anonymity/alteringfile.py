#beyond deletion, technoque designed to mask or alter digital traces that could be used to infer user actions.
#Includes modifyingfile metadata, disguising network traffic, and even creating digital decoys that mislead forensic analysis

#File metadata can often reveal infor about the file's origin and history.python can be used to modify this metadata, adding a layer of obfustication

from datetime import datetime
import os

def modify_file_metadata(file_path, access_time, modification_time):
    timestamp = datetime.strptime(access_time, "%Y-%m-%d%H:%M:%S").timestamp()
    os.utime(file_path,(timestamp,timestamp))

modify_file_metadata("example_file.txt","2021-01-01 00:00:00","2021-01-01 00:00:00")

#this script adjusts the access and modification time of a file to specified values, making it harder to determine when the file was lat interacted with.
