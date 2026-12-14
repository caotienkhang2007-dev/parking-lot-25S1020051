
PHI_MOI_GIO = 2000
SUC_CHUA = 3
GIA_CO_BAN = {"xe_may": 3000, "o_to": 20000}

bai_xe = []  # mỗi xe: {"bien_so": ..., "loai": ..., "gio_vao": ...}


def gui_xe(bien_so, loai, gio_vao):
    if type(gio_vao) != int or gio_vao < 0 or gio_vao > 23:
        return False
    if len(bai_xe) >= SUC_CHUA:
        return False

    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            return False

    if loai not in GIA_CO_BAN:
        return False

    bai_xe.append({
        "bien_so": bien_so,
        "loai": loai,
        "gio_vao": gio_vao
    })

    return True


def xem_bai_xe():
    for xe in bai_xe:
        print("Biển số:", xe["bien_so"])
        print("Loại xe:", xe["loai"])
        print("Giờ vào:", xe["gio_vao"])
    return SUC_CHUA - len(bai_xe)

def lay_xe(bien_so, gio_ra):
    pass


if __name__ == "__main__":
    print("Quản lý nhà gửi xe")
