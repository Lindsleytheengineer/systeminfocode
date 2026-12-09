import platform
import shutil

print("My IT Lab")
print("Operating system:", platform.system())
print("Computer name:", platform.node())

disk = shutil.disk_usage("c:\\")
print("Free storage:", round(disk.free / (1024**3),2), "GB")

#heee
