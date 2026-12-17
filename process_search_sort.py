def search_processes(processes, keyword):

    # Chuyển keyword về chữ thường
    keyword = str(keyword).lower().strip()

    # Danh sách chứa kết quả tìm kiếm
    results = []

    # Duyệt qua từng process
    for process in processes:

        # Lấy thông tin cần tìm kiếm
        pid = str(process.get("pid") or "").lower()
        name = str(process.get("name") or "").lower()
        user = str(process.get("user") or "").lower()
        command = str(process.get("command") or "").lower()

        # Kiểm tra keyword có xuất hiện không
        if (keyword in pid or
            keyword in name or
            keyword in user or
            keyword in command):

            results.append(process)

    return results

def sort_processes(processes, key, reverse=False):

    # Những thuộc tính được phép sắp xếp
    allowed_keys = ["pid", "name", "cpu", "memory", "priority"]

    # Kiểm tra key có hợp lệ không
    if key not in allowed_keys:
        return []

    # Tách process có dữ liệu và không có dữ liệu
    valid_processes = []
    none_processes = []

    for process in processes:

        if process.get(key) is None:
            none_processes.append(process)
        else:
            valid_processes.append(process)

    # Sắp xếp những process có dữ liệu
    sorted_processes = sorted(
        valid_processes,
        key=lambda p: p[key],
        reverse=reverse
    )

    # Đưa những process không có dữ liệu xuống cuối
    return sorted_processes + none_processes

def sort_processes(processes, key, reverse=False):

    # Những thuộc tính được phép sắp xếp
    allowed_keys = ["pid", "name", "cpu", "memory", "priority"]

    # Kiểm tra key có hợp lệ không
    if key not in allowed_keys:
        return []

    # Tách process có dữ liệu và không có dữ liệu
    valid_processes = []
    none_processes = []

    for process in processes:

        if process.get(key) is None:
            none_processes.append(process)
        else:
            valid_processes.append(process)

    # Sắp xếp những process có dữ liệu
    sorted_processes = sorted(
        valid_processes,
        key=lambda p: p[key],
        reverse=reverse
    )

    # Đưa những process không có dữ liệu xuống cuối
    return sorted_processes + none_processes

def filter_processes(processes, status):

    # Chuyển status về chữ thường
    status = str(status).lower().strip()

    # Danh sách kết quả
    results = []

    # Duyệt từng process
    for process in processes:

        process_status = process.get("status")

        # Kiểm tra trạng thái
        if process_status is not None:
            if str(process_status).lower() == status:
                results.append(process)

    return results