import time
seconds_since_epoch = time.time()

hours=int(seconds_since_epoch/3600)
minutes=int((seconds_since_epoch%3600)//60)

print("Time since epoch:",hours,"hours and",minutes,"minutes")
      