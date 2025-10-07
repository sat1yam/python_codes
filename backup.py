import shutil
import os
import datetime
def backup_file(source, destination):
    today = datetime.date.today()
    backup_file_name = os.path.join(destination,f"backup_{today}")
    shutil.make_archive(backup_file_name, 'gztar', source)
    print(f"Backup created at {backup_file_name}")
source="/root/python_scripts"
destination="/root/python_scripts/backup"
backup_file(source, destination)

    