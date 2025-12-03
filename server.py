from flask import Flask, render_template, request, jsonify
import mysql.connector

# Khởi tạo App, chỉ định rõ nơi chứa HTML (pages) và tài nguyên (assets)
app = Flask(__name__, template_folder='pages', static_folder='assets')

# --- CẤU HÌNH KẾT NỐI DATABASE ---
# Mày sửa lại 'password' cho đúng với máy mày nhé (XAMPP thường để trống, Workbench thường là 123456)
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',      # <--- QUAN TRỌNG: Nếu MySQL mày có pass thì điền vào đây
    'database': 'qldiem'
}

# Hàm dùng chung để lấy kết nối (đỡ phải viết lại nhiều lần)
def get_db_connection():
    try:
        conn = mysql.connector.connect(**db_config)
        return conn
    except mysql.connector.Error as err:
        print(f"Lỗi kết nối database: {err}")
        return None

# --- CÁC ROUTE (ĐƯỜNG DẪN) TRANG WEB ---

@app.route('/')
def index():
    # Trang chào (chọn vai trò)
    return render_template('index.html')

# Ví dụ: Trang Dashboard Sinh viên
@app.route('/sv/dashboard')
def sv_dashboard():
    # Lưu ý: file này nằm trong thư mục pages/sv/dashboard_sv.html (theo cấu trúc cũ)
    # hoặc pages/sv/dashboard.html (nếu mày đã chia folder theo lời khuyên)
    # Sửa lại đường dẫn bên dưới cho đúng tên file thực tế của mày nhé
    return render_template('dashboard_sv.html') 

# --- API TEST KẾT NỐI (Chạy thử xem data lên chưa) ---
@app.route('/api/test-ket-noi')
def test_ket_noi():
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor(dictionary=True) # dictionary=True để lấy về dạng {"ten": "An", ...} dễ dùng
        
        # Thử lấy danh sách sinh viên
        cursor.execute("SELECT * FROM sinh_vien")
        danh_sach_sv = cursor.fetchall()
        
        cursor.close()
        conn.close()
        return jsonify({"trang_thai": "Thành công! Đã kết nối ngon lành.", "du_lieu": danh_sach_sv})
    else:
        return jsonify({"trang_thai": "Thất bại", "loi": "Không kết nối được MySQL"})

# --- CHẠY SERVER ---
if __name__ == '__main__':
    # Chạy ở cổng 5000, debug=True để sửa code nó tự cập nhật
    app.run(debug=True, port=5000)