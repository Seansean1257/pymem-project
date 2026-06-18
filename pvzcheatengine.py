#design by cjs
#阳光基址为
#popcapgame1.exe+0x331C50 +0x868 + 0x5578
#第一个格子的cd为popcapgame1.exe+331C50 + 0x868 + 0x 15c + 0x70
import pymem
import tkinter as tk
pm = pymem.Pymem("popcapgame1.exe")
module_base = pymem.process.module_from_name(pm.process_handle,'popcapgame1.exe').lpBaseOfDll

def Read_memory():
    ptr1 = pm.read_int(module_base + 0x331C50  )
    ptr2 = pm.read_int( ptr1+ 0x868 )
    Readmemory2 = pm.read_int(ptr2 + 0x5578  )
    label1.config(text=f"Sunshine：{Readmemory2}")
    #print(Readmemory2)
    wind.after(500, Read_memory)

# 这是读取阳光值的
def Write_memory(Change_value):
    ptr1 = pm.read_int(module_base + 0x331C50 )
    ptr2 = pm.read_int( ptr1 + 0x868 )
    pm.write_int(ptr2 + 0x5578,int(Change_value))

#读取与修改 0cd的
def Write_CDmemory1():
    ptr1 = pm.read_int(module_base + 0x331C50 )
    ptr2 = pm.read_int(ptr1+ 0x868  )
    ptr3 = pm.read_int(ptr2 + 0x15C)
    pm.write_int(ptr3 + 0x70,1)
    wind.after(500, Write_CDmemory1)


def Write_CDmemory2():
    ptr1 = pm.read_int(module_base + 0x331C50 )
    ptr2 = pm.read_int(ptr1+ 0x868  )
    ptr3 = pm.read_int(ptr2 + 0x15C)
    pm.write_int(ptr3 + 0x70 + 0x50, 1)
    wind.after(500, Write_CDmemory2)

def update_label():
    input_value = entry1.get()
    Write_memory(input_value)

def update_wirteMemory10000():
    Write_memory(10000)




if __name__ == "__main__":
    wind = tk.Tk()
    wind.geometry("300x150")
    wind.resizable(False, False)
    wind.title("PVZ Menu")

    top_frame = tk.Frame(wind)
    top_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

    label1 = tk.Label(top_frame, text="Sunshine：None")
    label1.pack(side=tk.LEFT, padx=5)

    button1 = tk.Button(top_frame,text = "+10000 Sunshine",command = update_wirteMemory10000)
    button1.pack(side=tk.RIGHT, padx=5)


    Second_frame = tk.Frame(wind)
    Second_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

    entry1 = tk.Entry(Second_frame, width=10,font=("Arial", 14))
    entry1.pack(side=tk.LEFT, padx=5)

    button2 = tk.Button(Second_frame,text = "Change Sunshine",command = update_label)
    button2.pack(side=tk.RIGHT, padx=5)

    THird_frame = tk.Frame(wind)
    THird_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

    button3 = tk.Button(THird_frame,text = "Firstplant 0CD",command = Write_CDmemory1)
    button3.pack(side=tk.LEFT, padx=5)

    button3 = tk.Button(THird_frame,text = "Secondplant 0 CD",command = Write_CDmemory2)
    button3.pack(side=tk.RIGHT, padx=5)

    Read_memory()
    wind.mainloop()




