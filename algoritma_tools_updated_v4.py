import subprocess
import os


# ============================================================
# CLEAR SCREEN
# ============================================================

if os.name == "nt":
    subprocess.run(["cmd", "/c", "cls"], check=False)
else:
    subprocess.run(["clear"], check=False)


# ============================================================
# DAFTAR TOOLS
# ============================================================

tools = {
    1: "Ai Brain",
    2: "Cyborg Diplomat",
    3: "Galacticbolt",
    4: "Gigablaster",
    5: "Torpedo",
    6: "Hypershield",
    7: "Quadriscanner",
    8: "Space Meds",
    9: "Star Suplies",
    10: "Stellar Document",
    11: "Tactical Drone",
    12: "Teleporter Charge"
}


# ============================================================
# FUNGSI INPUT ANGKA
# ============================================================

def input_int(prompt, min_value=0):

    while True:

        try:
            value = int(input(prompt))

            if value < min_value:
                print(f"Input harus >= {min_value}.")
                continue

            return value

        except ValueError:
            print("Masukkan angka yang valid.")


def input_float(prompt, min_value=0):

    while True:

        try:
            value = float(input(prompt))

            if value < min_value:
                print(f"Input harus >= {min_value}.")
                continue

            return value

        except ValueError:
            print("Masukkan angka yang valid.")


# ============================================================
# FUNGSI MENAMPILKAN TOOLS
# ============================================================

def show_tools():

    print()
    print("=" * 60)
    print("DAFTAR TOOLS")
    print("=" * 60)

    for number, name in tools.items():
        print(f"{number:2}. {name}")


# ============================================================
# 1. PILIH MODE PERHITUNGAN
# ============================================================

print("=" * 60)
print("KALKULATOR KONVERSI TOOLS")
print("=" * 60)

print()
print("Pilih mode perhitungan:")
print("1. Hitung dari total tools yang ingin dihancurkan")
print("2. Hitung jumlah tools berdasarkan WL pembelian")

while True:
    mode = input_int(
        "\nPilih opsi (1/2): ",
        min_value=1
    )

    if mode in [1, 2]:
        break

    print("Pilih opsi 1 atau 2.")

if mode == 1:

    initial_ai_brain = input_int(
        "\nTotal tools yang ingin dihancurkan : ",
        min_value=1
    )

else:

    wl_pembelian = input_float(
        "\nJumlah WL yang ingin digunakan untuk membeli tools : ",
        min_value=0.0001
    )

    print()
    print("=" * 60)
    print("HARGA BELI AI BRAIN")
    print("=" * 60)

    print()
    print("Masukkan jumlah Ai Brain per 1 WL untuk harga murah.")
    print("Contoh: 7 = 7 Ai Brain / 1 WL")

    harga_beli_murah = input_float(
        "\nHarga beli murah : ",
        min_value=0.0001
    )

    print()
    print("Masukkan jumlah Ai Brain per 1 WL untuk harga mahal.")
    print("Contoh: 8 = 8 Ai Brain / 1 WL")

    harga_beli_mahal = input_float(
        "Harga beli mahal : ",
        min_value=0.0001
    )

    print()
    print("Pilih harga pembelian tools:")
    print("1. Murah")
    print("2. Mahal")

    while True:
        pilihan_harga_beli = input_int(
            "\nPilih harga beli (1/2): ",
            min_value=1
        )

        if pilihan_harga_beli in [1, 2]:
            break

        print("Pilih opsi 1 atau 2.")

    if pilihan_harga_beli == 1:
        ai_brain_per_wl = harga_beli_murah
        harga_beli_terpilih = "MURAH"
    else:
        ai_brain_per_wl = harga_beli_mahal
        harga_beli_terpilih = "MAHAL"

    initial_ai_brain = wl_pembelian * ai_brain_per_wl

    print()
    print(
        f"Harga beli terpilih       : "
        f"{harga_beli_terpilih}"
    )
    print(
        f"Ai Brain yang dapat dibeli : "
        f"{initial_ai_brain:,.2f} pcs"
    )


# ============================================================
# 2. INITIAL QUANTITY
# ============================================================

current_qty = {
    number: 0
    for number in tools
}

current_qty[1] = initial_ai_brain


# ============================================================
# 3. ADDITIONAL PROTECTED TOOLS
# ============================================================

# Tactical Drone dan Teleporter Charge
# otomatis protected.

protected_items = {
    11,  # Tactical Drone
    12   # Teleporter Charge
}


show_tools()

print()
print("=" * 60)
print("PROTECTED TOOLS TAMBAHAN")
print("=" * 60)

print("Pilih tools yang TIDAK ingin dihancurkan.")
print()
print("Ai Brain tidak dapat dipilih sebagai protected.")
print("Tactical Drone dan Teleporter Charge")
print("sudah otomatis protected.")
print()
print("Masukkan 0 jika tidak ada additional protected tools.")


additional_protected = []


while True:

    choice = input_int(
        "\nNomor tools tambahan (0 = selesai): ",
        min_value=0
    )

    # --------------------------------------------------------
    # SELESAI
    # --------------------------------------------------------

    if choice == 0:
        break


    # --------------------------------------------------------
    # NOMOR TIDAK VALID
    # --------------------------------------------------------

    if choice not in tools:
        print("Nomor tools tidak tersedia.")
        continue


    # --------------------------------------------------------
    # AI BRAIN
    # --------------------------------------------------------

    if choice == 1:

        print(
            "Ai Brain tidak dapat dipilih sebagai protected "
            "karena Ai Brain selalu dihancurkan pertama."
        )

        continue


    # --------------------------------------------------------
    # DRONE / TELEPORTER
    # --------------------------------------------------------

    if choice in protected_items:

        print(
            f"{tools[choice]} sudah otomatis protected."
        )

        continue


    # --------------------------------------------------------
    # DUPLIKAT
    # --------------------------------------------------------

    if choice in additional_protected:

        print(
            f"{tools[choice]} sudah dipilih."
        )

        continue


    # --------------------------------------------------------
    # TAMBAHKAN PROTECTED
    # --------------------------------------------------------

    additional_protected.append(choice)

    protected_items.add(choice)

    print(
        f"{tools[choice]} → PROTECTED"
    )


# ============================================================
# 4. KONVERSI AWAL AI BRAIN
# ============================================================

# 20 Ai Brain = 1 pcs untuk setiap tool lainnya

print()
print("=" * 60)
print("KONVERSI AI BRAIN")
print("=" * 60)


ai_batches = current_qty[1] // 20

ai_remainder = current_qty[1] % 20


# Ai Brain dihancurkan
destroyed_ai_brain = ai_batches * 20

current_qty[1] = ai_remainder


# Hasil Ai Brain diberikan ke semua tools lainnya
for number in tools:

    if number != 1:
        current_qty[number] += ai_batches


print(
    f"Ai Brain dihancurkan : "
    f"{destroyed_ai_brain:,} pcs"
)

print(
    f"Sisa Ai Brain        : "
    f"{ai_remainder:,} pcs"
)

print(
    f"Jumlah batch          : "
    f"{ai_batches:,}"
)


# ============================================================
# 5. ITERASI PENGHANCURAN
# ============================================================

destroyed_qty = {
    number: 0
    for number in tools
}

# Catat Ai Brain yang sudah dihancurkan pada konversi awal
destroyed_qty[1] = destroyed_ai_brain

iteration = 0

while True:

    iteration += 1
    destroyed_something = False

    # --------------------------------------------------------
    # CEK SEMUA TOOLS
    # --------------------------------------------------------

    for number in tools:

        # ----------------------------------------------------
        # PROTECTED TOOLS TIDAK BOLEH DIHANCURKAN
        # ----------------------------------------------------

        if number in protected_items:
            continue

        # ----------------------------------------------------
        # JIKA JUMLAH < 20, TIDAK BISA DIHANCURKAN
        # ----------------------------------------------------

        if current_qty[number] < 20:
            continue

        # ----------------------------------------------------
        # HITUNG JUMLAH BATCH
        # ----------------------------------------------------

        batches = current_qty[number] // 20
        destroyed = batches * 20

        # ----------------------------------------------------
        # CATAT JUMLAH YANG DIHANCURKAN
        # ----------------------------------------------------

        destroyed_qty[number] += destroyed

        # ----------------------------------------------------
        # SISAKAN JUMLAH DI MURAH 20
        # ----------------------------------------------------

        current_qty[number] %= 20

        destroyed_something = True

        # ----------------------------------------------------
        # SETIAP 20 TOOL MENGHASILKAN
        # 1 TOOL UNTUK SEMUA TOOL LAINNYA
        # ----------------------------------------------------

        for other_number in tools:

            if other_number != number:
                current_qty[other_number] += batches

    # --------------------------------------------------------
    # JIKA TIDAK ADA TOOL YANG BISA DIHANCURKAN
    # MAKA ITERASI SELESAI
    # --------------------------------------------------------

    if not destroyed_something:
        break
    
# ============================================================
# 6. HASIL AKHIR SETIAP TOOLS
# ============================================================

print()
print("=" * 60)
print("JUMLAH AKHIR SETIAP TOOL")
print("=" * 60)


for number, name in tools.items():

    status = ""

    if number in protected_items:
        status = " [PROTECTED]"

    print(
        f"{number:2}. "
        f"{name:25}: "
        f"{current_qty[number]:,} pcs"
        f"{status}"
    )


print()
print(f"Total iterasi : {iteration}")


# ============================================================
# 7. AKTIVITAS PENGHANCURAN
# ============================================================

print()
print("=" * 60)
print("AKTIVITAS PENGHANCURAN")
print("=" * 60)


total_destroyed = 0


for number, name in tools.items():

    if destroyed_qty[number] > 0:

        print(
            f"{name:25}: "
            f"{destroyed_qty[number]:,} pcs"
        )

        total_destroyed += destroyed_qty[number]


print()
print(
    f"Total tools dihancurkan : "
    f"{total_destroyed:,} pcs"
)




# ============================================================
# 9. HARGA BELI
# ============================================================

if mode == 1:

    print()
    print("=" * 60)
    print("RANGE HARGA BELI AI BRAIN")
    print("=" * 60)

    print()
    print("Masukkan jumlah Ai Brain per 1 WL.")
    print("Contoh:")
    print("7 = 7 Ai Brain / 1 WL")
    print("8 = 8 Ai Brain / 1 WL")


    harga_beli_murah = input_float(
        "\nHarga beli murah : ",
        min_value=0.0001
    )


    harga_beli_mahal = input_float(
        "Harga beli mahal   : ",
        min_value=0.0001
    )

else:

    # Pada mode WL, harga beli sudah dipilih di awal.
    # Nilai ini tetap tersedia agar perhitungan bagian akhir
    # dapat menggunakan harga yang telah dipilih.
    harga_beli_murah = harga_beli_murah
    harga_beli_mahal = harga_beli_mahal


# ============================================================
# 10. HARGA JUAL DRONE
# ============================================================

print()
print("=" * 60)
print("RANGE HARGA JUAL TACTICAL DRONE")
print("=" * 60)

print()
print("Masukkan jumlah Drone per 1 WL.")
print("Contoh:")
print("4 = 4 Drone / 1 WL")
print("5 = 5 Drone / 1 WL")


harga_jual_drone_murah = input_float(
    "\nHarga jual Drone murah : ",
    min_value=0.0001
)


harga_jual_drone_mahal = input_float(
    "Harga jual Drone mahal   : ",
    min_value=0.0001
)


# ============================================================
# 11. HARGA JUAL TELEPORTER
# ============================================================

print()
print("=" * 60)
print("RANGE HARGA JUAL TELEPORTER")
print("=" * 60)

print()
print("Masukkan WL per Teleporter.")
print("Contoh:")
print("1.5 = 1 Teleporter / 1.5 WL")


harga_jual_tele_murah = input_float(
    "\nHarga jual Teleporter murah : ",
    min_value=0
)


harga_jual_tele_mahal = input_float(
    "Harga jual Teleporter mahal   : ",
    min_value=0
)


# ============================================================
# 12. HARGA JUAL ADDITIONAL PROTECTED
# ============================================================

harga_jual_additional_murah = {}
harga_jual_additional_mahal = {}

format_harga_additional = {}

if len(additional_protected) > 0:

    print()
    print("=" * 60)
    print("RANGE HARGA JUAL ADDITIONAL PROTECTED")
    print("=" * 60)

    for number in additional_protected:

        print()
        print("-" * 60)
        print(tools[number])
        print("-" * 60)

        print("Pilih format harga:")
        print("1. WL per item")
        print("   Contoh: 2 = 1 item / 2 WL")
        print()
        print("2. Item per WL")
        print("   Contoh: 5 = 5 item / 1 WL")

        while True:

            format_harga = input_int(
                "\nFormat harga (1/2): ",
                min_value=1
            )

            if format_harga in [1, 2]:
                break

            print("Pilih 1 atau 2.")

        format_harga_additional[number] = format_harga

        print()

        if format_harga == 1:

            print("Format: WL per item")
            print("Contoh: 2 = 1 item bernilai 2 WL")

        else:

            print("Format: Item per WL")
            print("Contoh: 5 = 5 item bernilai 1 WL")

        harga_jual_additional_murah[number] = input_float(
            "Harga jual murah: ",
            min_value=0.0001
        )

        harga_jual_additional_mahal[number] = input_float(
            "Harga jual mahal : ",
            min_value=0.0001
        )

# ============================================================
# 13. FUNGSI HITUNG NILAI HASIL
# ============================================================

def calculate_value(
    drone_price,
    tele_price,
    additional_price
):

    # --------------------------------------------------------
    # DRONE
    # Format: item per WL
    # --------------------------------------------------------

    nilai_drone = (
        current_qty[11] / drone_price
    )

    # --------------------------------------------------------
    # TELEPORTER
    # Format: WL per item
    # --------------------------------------------------------

    nilai_teleporter = (
        current_qty[12] * tele_price
    )

    # --------------------------------------------------------
    # ADDITIONAL PROTECTED
    # --------------------------------------------------------

    nilai_additional = {}

    for number in additional_protected:

        harga = additional_price.get(number, 0)
        jumlah = current_qty[number]

        # --------------------------------------------
        # FORMAT 1: WL per item
        # --------------------------------------------

        if format_harga_additional[number] == 1:

            nilai_additional[number] = (
                jumlah * harga
            )

        # --------------------------------------------
        # FORMAT 2: item per WL
        # --------------------------------------------

        elif format_harga_additional[number] == 2:

            nilai_additional[number] = (
                jumlah / harga
            )

    # --------------------------------------------------------
    # TOTAL ADDITIONAL
    # --------------------------------------------------------

    total_additional = sum(
        nilai_additional.values()
    )

    # --------------------------------------------------------
    # TOTAL NILAI
    # --------------------------------------------------------

    total_value = (
        nilai_drone
        + nilai_teleporter
        + total_additional
    )

    return {
        "drone": nilai_drone,
        "teleporter": nilai_teleporter,
        "additional": nilai_additional,
        "total": total_value
    }


# ============================================================
# 14. HITUNG NILAI HARGA MURAH
# ============================================================

nilai_murah = calculate_value(
    harga_jual_drone_murah,
    harga_jual_tele_murah,
    harga_jual_additional_murah
)


# ============================================================
# 15. HITUNG NILAI HARGA MAHAL
# ============================================================

nilai_mahal = calculate_value(
    harga_jual_drone_mahal,
    harga_jual_tele_mahal,
    harga_jual_additional_mahal
)


# ============================================================
# 16. TAMPILKAN NILAI HASIL
# ============================================================

print()
print("=" * 60)
print("NILAI HASIL")
print("=" * 60)


# ------------------------------------------------------------
# HARGA JUAL MURAH
# ------------------------------------------------------------

print()
print("--- HARGA JUAL MURAH ---")

print(
    f"Tactical Drone       : "
    f"{current_qty[11]:,} pcs"
)

print(
    f"Nilai Drone          : "
    f"{nilai_murah['drone']:,.2f} WL"
)


print(
    f"\nTeleporter Charge    : "
    f"{current_qty[12]:,} pcs"
)

print(
    f"Nilai Teleporter     : "
    f"{nilai_murah['teleporter']:,.2f} WL"
)


for number in additional_protected:

    print(
        f"\n{tools[number]:22}: "
        f"{current_qty[number]:,} pcs"
    )

    print(
        f"Nilai                 : "
        f"{nilai_murah['additional'][number]:,.2f} WL"
    )


print(
    f"\nTOTAL NILAI JUAL MURAH : "
    f"{nilai_murah['total']:,.2f} WL"
)


# ------------------------------------------------------------
# HARGA JUAL MAHAL
# ------------------------------------------------------------

print()
print("--- HARGA JUAL MAHAL ---")

print(
    f"Tactical Drone       : "
    f"{current_qty[11]:,} pcs"
)

print(
    f"Nilai Drone          : "
    f"{nilai_mahal['drone']:,.2f} WL"
)


print(
    f"\nTeleporter Charge    : "
    f"{current_qty[12]:,} pcs"
)

print(
    f"Nilai Teleporter     : "
    f"{nilai_mahal['teleporter']:,.2f} WL"
)


for number in additional_protected:

    print(
        f"\n{tools[number]:22}: "
        f"{current_qty[number]:,} pcs"
    )

    print(
        f"Nilai                 : "
        f"{nilai_mahal['additional'][number]:,.2f} WL"
    )


print(
    f"\nTOTAL NILAI JUAL MAHAL : "
    f"{nilai_mahal['total']:,.2f} WL"
)


# ============================================================
# 17. MODAL PEMBELIAN
# ============================================================

if mode == 1:

    modal_murah = (
        initial_ai_brain / harga_beli_murah
    )

    modal_mahal = (
        initial_ai_brain / harga_beli_mahal
    )

else:

    modal_murah = wl_pembelian
    modal_mahal = wl_pembelian


# ============================================================
# 18. PROFIT / RUGI
# ============================================================

profit_mm = (
    nilai_murah["total"]
    - modal_murah
)


profit_mh = (
    nilai_mahal["total"]
    - modal_murah
)


profit_hm = (
    nilai_murah["total"]
    - modal_mahal
)


profit_hh = (
    nilai_mahal["total"]
    - modal_mahal
)


# Persentase profit/rugi terhadap total modal
persen_mm = (profit_mm / modal_murah) * 100
persen_mh = (profit_mh / modal_murah) * 100
persen_hm = (profit_hm / modal_mahal) * 100
persen_hh = (profit_hh / modal_mahal) * 100


# ============================================================
# 19. STATUS PROFIT / RUGI
# ============================================================

def show_status(profit):

    if profit > 0:
        return "PROFIT"

    elif profit < 0:
        return "RUGI"

    else:
        return "BALANCE"


# ============================================================
# 20. ANALISIS 4 SKENARIO
# ============================================================

print()
print("=" * 60)
print("ANALISIS PROFIT / RUGI")
print("=" * 60)


# ------------------------------------------------------------
# SKENARIO 1
# ------------------------------------------------------------

print()
print("SKENARIO 1 : BELI MURAH -> JUAL MURAH")
print("-" * 60)

print(
    f"Modal       : "
    f"{modal_murah:,.2f} WL"
)

print(
    f"Nilai jual  : "
    f"{nilai_murah['total']:,.2f} WL"
)

print(
    f"Profit/Rugi : "
    f"{profit_mm:,.2f} WL"
)

print(
    f"Persentase   : "
    f"{persen_mm:,.2f}%"
)

print(
    f"Status      : "
    f"{show_status(profit_mm)}"
)


# ------------------------------------------------------------
# SKENARIO 2
# ------------------------------------------------------------

print()
print("SKENARIO 2 : BELI MURAH -> JUAL MAHAL")
print("-" * 60)

print(
    f"Modal       : "
    f"{modal_murah:,.2f} WL"
)

print(
    f"Nilai jual  : "
    f"{nilai_mahal['total']:,.2f} WL"
)

print(
    f"Profit/Rugi : "
    f"{profit_mh:,.2f} WL"
)

print(
    f"Persentase   : "
    f"{persen_mh:,.2f}%"
)

print(
    f"Status      : "
    f"{show_status(profit_mh)}"
)


# ------------------------------------------------------------
# SKENARIO 3
# ------------------------------------------------------------

print()
print("SKENARIO 3 : BELI MAHAL -> JUAL MURAH")
print("-" * 60)

print(
    f"Modal       : "
    f"{modal_mahal:,.2f} WL"
)

print(
    f"Nilai jual  : "
    f"{nilai_murah['total']:,.2f} WL"
)

print(
    f"Profit/Rugi : "
    f"{profit_hm:,.2f} WL"
)

print(
    f"Persentase   : "
    f"{persen_hm:,.2f}%"
)

print(
    f"Status      : "
    f"{show_status(profit_hm)}"
)


# ------------------------------------------------------------
# SKENARIO 4
# ------------------------------------------------------------

print()
print("SKENARIO 4 : BELI MAHAL -> JUAL MAHAL")
print("-" * 60)

print(
    f"Modal       : "
    f"{modal_mahal:,.2f} WL"
)

print(
    f"Nilai jual  : "
    f"{nilai_mahal['total']:,.2f} WL"
)

print(
    f"Profit/Rugi : "
    f"{profit_hh:,.2f} WL"
)

print(
    f"Persentase   : "
    f"{persen_hh:,.2f}%"
)

print(
    f"Status      : "
    f"{show_status(profit_hh)}"
)


# ============================================================
# 21. RINGKASAN
# ============================================================

print()
print("=" * 60)
print("RINGKASAN 4 SKENARIO")
print("=" * 60)


print(
    f"\nJumlah Ai Brain : "
    f"{initial_ai_brain:,} pcs"
)

print(
    f"Total iterasi   : "
    f"{iteration}"
)

print(
    f"Total dihancurkan : "
    f"{total_destroyed:,} pcs"
)


print()
if mode == 1:
    label_beli_1 = f"Beli {harga_beli_murah:g}/1"
else:
    label_beli_1 = f"Beli {harga_beli_terpilih}"

print(
    f"1. {label_beli_1} "
    f"-> Jual murah"
)

print(
    f"   Modal       : "
    f"{modal_murah:,.2f} WL"
)

print(
    f"   Hasil       : "
    f"{nilai_murah['total']:,.2f} WL"
)

print(
    f"   Profit/Rugi : "
    f"{profit_mm:,.2f} WL"
)

print(
    f"   Persentase   : "
    f"{persen_mm:,.2f}%"
)

print(
    f"   Status      : "
    f"{show_status(profit_mm)}"
)


print()
print(
    f"2. {label_beli_1} "
    f"-> Jual mahal"
)

print(
    f"   Modal       : "
    f"{modal_murah:,.2f} WL"
)

print(
    f"   Hasil       : "
    f"{nilai_mahal['total']:,.2f} WL"
)

print(
    f"   Profit/Rugi : "
    f"{profit_mh:,.2f} WL"
)

print(
    f"   Persentase   : "
    f"{persen_mh:,.2f}%"
)

print(
    f"   Status      : "
    f"{show_status(profit_mh)}"
)


print()
print(
    f"3. {("Beli " + harga_beli_mahal.__str__() + "/1") if mode == 1 else ("Beli " + harga_beli_terpilih)} "
    f"-> Jual murah"
)

print(
    f"   Modal       : "
    f"{modal_mahal:,.2f} WL"
)

print(
    f"   Hasil       : "
    f"{nilai_murah['total']:,.2f} WL"
)

print(
    f"   Profit/Rugi : "
    f"{profit_hm:,.2f} WL"
)

print(
    f"   Persentase   : "
    f"{persen_hm:,.2f}%"
)

print(
    f"   Status      : "
    f"{show_status(profit_hm)}"
)


print()
print(
    f"4. {("Beli " + harga_beli_mahal.__str__() + "/1") if mode == 1 else ("Beli " + harga_beli_terpilih)} "
    f"-> Jual mahal"
)

print(
    f"   Modal       : "
    f"{modal_mahal:,.2f} WL"
)

print(
    f"   Hasil       : "
    f"{nilai_mahal['total']:,.2f} WL"
)

print(
    f"   Profit/Rugi : "
    f"{profit_hh:,.2f} WL"
)

print(
    f"   Persentase   : "
    f"{persen_hh:,.2f}%"
)

print(
    f"   Status      : "
    f"{show_status(profit_hh)}"
)


print()
print("=" * 60)
print("SELESAI")
print("=" * 60)