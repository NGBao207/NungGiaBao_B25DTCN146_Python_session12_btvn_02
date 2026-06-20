saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]


def find_account(account_id):
    account_id = account_id.strip().upper()

    for account in saving_accounts:
        if account["account_id"] == account_id:
            return account

    return None


def show_accounts():
    if len(saving_accounts) == 0:
        print("Danh sách sổ tiết kiệm hiện đang trống")
        return

    print("\n===== DANH SÁCH SỔ TIẾT KIỆM =====")

    count = 1

    for account in saving_accounts:
        print(
            f"{count}. Mã sổ: {account['account_id']} | "
            f"Khách hàng: {account['customer_name']} | "
            f"Số tiền gửi: {account['balance']} | "
            f"Kỳ hạn: {account['term_months']} tháng | "
            f"Lãi suất: {account['interest_rate']}%/năm | "
            f"Trạng thái: {account['status']}"
        )

        count += 1


def add_account():
    account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()

    if find_account(account_id):
        print("Mã sổ tiết kiệm đã tồn tại!")
        return

    customer_name = input("Nhập tên khách hàng: ").strip()

    if customer_name == "":
        print("Tên khách hàng không được để trống")
        return

    try:
        balance = int(input("Nhập số tiền gửi: "))
        term_months = int(input("Nhập kỳ hạn gửi theo tháng: "))
    except:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    if balance <= 0 or term_months <= 0:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    try:
        interest_rate = float(input("Nhập lãi suất năm: "))
    except:
        print("Lãi suất không hợp lệ!")
        return

    if interest_rate <= 0:
        print("Lãi suất không hợp lệ!")
        return

    saving_accounts.append({
        "account_id": account_id,
        "customer_name": customer_name,
        "balance": balance,
        "term_months": term_months,
        "interest_rate": interest_rate,
        "status": "active"
    })

    print("Mở sổ tiết kiệm thành công!")


def update_account():
    account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()

    account = find_account(account_id)

    if account is None:
        print("Không tìm thấy mã sổ tiết kiệm!")
        return

    if account["status"] == "closed":
        print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
        return

    customer_name = input("Nhập tên khách hàng mới: ").strip()

    if customer_name == "":
        print("Tên khách hàng không được để trống")
        return

    try:
        balance = int(input("Nhập số tiền gửi mới: "))

        term_months = int(input("Nhập kỳ hạn mới theo tháng: "))

    except:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    if balance <= 0 or term_months <= 0:
        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
        return

    try:
        interest_rate = float(input("Nhập lãi suất năm mới: "))
    except:
        print("Lãi suất không hợp lệ!")
        return

    if interest_rate <= 0:
        print("Lãi suất không hợp lệ!")
        return

    account["customer_name"] = customer_name
    account["balance"] = balance
    account["term_months"] = term_months
    account["interest_rate"] = interest_rate

    print("Cập nhật sổ tiết kiệm thành công!")

def close_account():
    account_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()

    account = find_account(account_id)

    if account is None:
        print("Không tìm thấy mã sổ tiết kiệm!")
        return

    account["status"] = "closed"

    print("Tất toán sổ tiết kiệm thành công!")


def calculate_interest():
    account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()

    account = find_account(account_id)

    if account is None:
        print("Không tìm thấy mã sổ tiết kiệm!")
        return

    if account["status"] == "closed":
        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        return

    interest = (account["balance"] * account["interest_rate"] / 100 * account["term_months"] / 12)

    total = account["balance"] + interest

    print("Tiền lãi dự kiến:", interest)
    print("Tổng tiền nhận:", total)


def check_early_withdraw():
    account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()

    account = find_account(account_id)

    if account is None:
        print("Không tìm thấy mã sổ tiết kiệm!")
        return

    if account["status"] == "closed":
        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        return

    try:
        actual_months = int(input("Nhập số tháng thực gửi: "))
    except:
        print("Số tháng thực gửi không hợp lệ!")
        return

    if actual_months <= 0:
        print("Số tháng thực gửi không hợp lệ!")
        return

    if actual_months < account["term_months"]:
        rate = 0.5

        print("Khách hàng rút trước hạn.")
        print("Áp dụng lãi suất 0.5%/năm.")

    else:
        rate = account["interest_rate"]

        print("Khách hàng đủ điều kiện hưởng lãi đúng hạn.")

    interest = ( account["balance"] * rate / 100 * actual_months / 12)

    total = account["balance"] + interest

    print("Tiền lãi thực nhận:", interest)
    print("Tổng tiền thực nhận:", total)


while True:

    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    try:
        choice = int(input("Mời bạn chọn chức năng (1-7): "))
    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        continue

    match choice:

        case 1:
            show_accounts()

        case 2:
            add_account()

        case 3:
            update_account()

        case 4:
            close_account()

        case 5:
            calculate_interest()

        case 6:
            check_early_withdraw()

        case 7:
            print("Cảm ơn bạn đã sử dụng chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")