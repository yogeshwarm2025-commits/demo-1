import psutil
def get_disk_space (path):
       disk_space=psutil.disk_space (path)
       return disk_usage.total,disk_usage.used,disk_usage.free
total.used.free= get_disk_space ('/')
print(f"Total:{total}bytes,Used:{used}bytes,Free:{free}bytes")

import time
start=time.time()
queue=[]
queue.append('a')
queue.append('b')
queue.append('c')
print("initial queue")
print(queue)
print("\n element deleted form queue is")
print(queue.pop(0))
print(queue.pop(0))
print("\n the queue element after removing is")
print(queue)
end=time.time()
print("the time taken to execte the program is" ,end-start)
