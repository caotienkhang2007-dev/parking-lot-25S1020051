
import unittest
import app


class TestGuiXe(unittest.TestCase):

    def setUp(self):
        app.bai_xe.clear()

    # Test gửi xe hợp lệ
    def test_gui_xe_hop_le(self):
        ket_qua = app.gui_xe("43A1", "xe_may", 8)
        self.assertTrue(ket_qua)

    # Test biển số bị trùng
    def test_bien_so_trung(self):
        app.gui_xe("43A1", "xe_may", 8)
        ket_qua = app.gui_xe("43A1", "o_to", 9)
        self.assertFalse(ket_qua)

    # Test loại xe không hợp lệ
    def test_loai_xe_sai(self):
        ket_qua = app.gui_xe("43A2", "xe_dap", 8)
        self.assertFalse(ket_qua)

    # Test bãi xe đã đầy
    def test_bai_xe_day(self):
        app.gui_xe("A1", "xe_may", 8)
        app.gui_xe("A2", "xe_may", 9)
        app.gui_xe("A3", "o_to", 10)

        ket_qua = app.gui_xe("A4", "xe_may", 11)
        self.assertFalse(ket_qua)

    # Test giờ vào không hợp lệ
    def test_gio_vao_sai(self):
        ket_qua = app.gui_xe("A5", "xe_may", 25)
        self.assertFalse(ket_qua)


if __name__ == "__main__":
    unittest.main()
