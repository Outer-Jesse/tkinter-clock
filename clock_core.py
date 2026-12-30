# Console time printer

import datetime

now = datetime.datetime.now()

current_time = now.strftime("%H:%M")
print(current_time)