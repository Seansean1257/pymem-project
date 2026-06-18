# steam的pvzmenu
#阳光基址为popcapgame1.exe+ 0x331C50 +0x868 + 0x5578

#第一个格子的cd为popcapgame1.exe+ 0x331C50 + 0x868 + 0x 15c + 0x70

#第一个格子的cd为popcapgame1.exe+ 0x331C50 + 0x868 + 0x 15c + 0x70 + + 0x50

#如果找到的是这种基地址 exe + xx的一般形式读取

import pymem

pm = pymem.Pymem("xxx.exe")  # xxx换成对应的程序

module_base = pymem.process.module_from_name(pm.process_handle,'xxx.exe').lpBaseOfDll  #xxx换成对应的程序

ptr1 = pm.read_int( module_base  + 0x331C50  )

ptr2 = pm.read_int( ptr1 + 0x868 )

ptr3 = pm.read_int( ptr2 + 0x5578 )

print(ptr3)   #就是读取xxx的0x331C50  一级偏移为0x5578  二级偏移为0x868 的值
