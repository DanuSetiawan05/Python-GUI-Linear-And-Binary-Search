import tkinter as tk

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def search():
    target = int(entry.get())
    if search_type.get() == "Linear Search":
        result = linear_search(data, target)
    else:
        result = binary_search(data, target)
    
    if result != -1:
        result_label.config(text=f"Angka {target} ditemukan di indeks {result}")
    else:
        result_label.config(text=f"Angka {target} tidak ditemukan dalam data.")

data = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]

window = tk.Tk()
window.title("Pencarian Data")

frame = tk.Frame(window)
frame.pack(padx=100, pady=100)

label = tk.Label(frame, text="Masukkan angka yang ingin dicari:")
label.pack()

entry = tk.Entry(frame)
entry.pack()

search_type = tk.StringVar()
search_type.set("Linear Search")
linear_radio = tk.Radiobutton(frame, text="Linear Search", variable=search_type, value="Linear Search")
binary_radio = tk.Radiobutton(frame, text="Binary Search", variable=search_type, value="Binary Search")
linear_radio.pack()
binary_radio.pack()

search_button = tk.Button(frame, text="Cari", command=search)
search_button.pack()

result_label = tk.Label(frame, text="")
result_label.pack()

window.mainloop()





