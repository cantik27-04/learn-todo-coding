tasks = []

def show_menu():
    print("\n=== TO DO LIST ===")
    print("1. Tambah task")
    print("2. Lihat task")
    print("3. Tandai selesai")
    print("4. Hapus task")
    print("5. Keluar")

while True:
    show_menu()
    choice = input("Pilih menu: ")

    if choice == "1":
        task = input("Masukkan task baru: ")
        tasks.append({"task": task, "done": False})

    elif choice == "2":
        if not tasks:
            print("Belum ada task.")
        else:
            for i, t in enumerate(tasks):
                status = "✔" if t["done"] else "✘"
                print(f"{i+1}. {t['task']} [{status}]")

    elif choice == "3":
        index = int(input("Nomor task yang selesai: ")) - 1
        if 0 <= index < len(tasks):
            tasks[index]["done"] = True

    elif choice == "4":
        index = int(input("Nomor task yang dihapus: ")) - 1
        if 0 <= index < len(tasks):
            tasks.pop(index)

    elif choice == "5":
        print("Keluar dari program...")
        break

    else:
        print("Pilihan tidak valid!")
