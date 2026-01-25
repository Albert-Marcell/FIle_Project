import tkinter as tk
from tkinter import messagebox

# ===== DATA =====
penjualan = []
idOtomatis = 1

# ===== FUNGSI =====
def tambah_data():
    global idOtomatis

    nama = namaIn.get()
    merk = merkIn.get()
    jumlah = jumlahIn.get()
    harga = hargaIn.get()

    if nama == "" or merk == "" or jumlah == "" or harga == "":
        messagebox.showwarning("Peringatan", "Data tidak boleh kosong!")
        return

    jumlah = int(jumlah)
    harga = int(harga)
    total = jumlah * harga

    data = {
        "id": idOtomatis,
        "nama": nama,
        "merk": merk,
        "jumlah": jumlah,
        "harga": harga,
        "total": total
    }

    penjualan.append(data)
    idOtomatis += 1

    tampil_data()
    bersih_input()

def tampil_data():
    listbox.delete(0, tk.END)
    for d in penjualan:
        listbox.insert(
            tk.END,
            f"ID:{d['id']} | {d['nama']} | {d['merk']} | Jml:{d['jumlah']} | Total:{d['total']}"
        )

def pilih_data(event):
    try:
        index = listbox.curselection()[0]
        data = penjualan[index]

        namaIn.delete(0, tk.END)
        merkIn.delete(0, tk.END)
        jumlahIn.delete(0, tk.END)
        hargaIn.delete(0, tk.END)

        namaIn.insert(0, data["nama"])
        merkIn.insert(0, data["merk"])
        jumlahIn.insert(0, data["jumlah"])
        hargaIn.insert(0, data["harga"])
    except:
        pass

def update_data():
    try:
        index = listbox.curselection()[0]
        data = penjualan[index]

        data["nama"] = namaIn.get()
        data["merk"] = merkIn.get()
        data["jumlah"] = int(jumlahIn.get())
        data["harga"] = int(hargaIn.get())
        data["total"] = data["jumlah"] * data["harga"]

        tampil_data()
        bersih_input()
    except:
        messagebox.showwarning("Peringatan", "Pilih data terlebih dahulu!")

def hapus_data():
    try:
        index = listbox.curselection()[0]
        del penjualan[index]
        tampil_data()
        bersih_input()
    except:
        messagebox.showwarning("Peringatan", "Pilih data terlebih dahulu!")

def bersih_input():
    namaIn.delete(0, tk.END)
    merkIn.delete(0, tk.END)
    jumlahIn.delete(0, tk.END)
    hargaIn.delete(0, tk.END)

# ===== GUI =====
root = tk.Tk()
root.title("CRUD Penjualan Minyak Goreng")
root.geometry("650x400")

# ===== INPUT =====
tk.Label(root, text="Nama Barang").grid(row=0, column=0, padx=10, pady=5)
namaIn = tk.Entry(root)
namaIn.grid(row=0, column=1)

tk.Label(root, text="Merk").grid(row=1, column=0)
merkIn= tk.Entry(root)
merkIn.grid(row=1, column=1)

tk.Label(root, text="Jumlah").grid(row=2, column=0)
jumlahIn = tk.Entry(root)
jumlahIn.grid(row=2, column=1)

tk.Label(root, text="Harga").grid(row=3, column=0)
hargaIn = tk.Entry(root)
hargaIn.grid(row=3, column=1)

# ===== BUTTON =====
tk.Button(root, text="Tambah", width=12, command=tambah_data).grid(row=4, column=0, pady=10)
tk.Button(root, text="Update", width=12, command=update_data).grid(row=4, column=1)
tk.Button(root, text="Hapus", width=12, command=hapus_data).grid(row=4, column=2)
tk.Button(root, text="Bersihkan", width=12, command=bersih_input).grid(row=4, column=3)

# ===== LISTBOX =====
listbox = tk.Listbox(root, width=90)
listbox.grid(row=5, column=0, columnspan=4, padx=10)
listbox.bind("<<ListboxSelect>>", pilih_data)

root.mainloop()
