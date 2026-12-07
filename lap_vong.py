"""Phát hiện danh sách phát bị lặp vòng: danh sách liên kết đơn, hàm chỉ nhận node đầu."""

import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values, loop_to=None):
    """Có sẵn: tạo danh sách từ một list chuỗi, trả về node đầu. Nếu có loop_to, node cuối trỏ về node ở vị trí loop_to (tính từ 0)."""
    nodes = [Node(value) for value in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if nodes and loop_to is not None:
        nodes[-1].next = nodes[loop_to]
    return nodes[0] if nodes else None


def has_loop_v1(head):
    """Giải pháp thứ nhất của bạn. Trả về True nếu danh sách bị lặp vòng, ngược lại False (xem đề, mục 2.1)."""
    """Floyd: rùa và thỏ, luôn dừng khi gặp vòng hoặc cuối danh sách."""
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def has_loop_v2(head):
    """Giải pháp thứ hai của bạn, khác cách làm với giải pháp thứ nhất. Trả về như mục 2.1."""
    """Bộ nhớ đã thăm: ghi nhận từng node bằng danh tính đối tượng."""
    visited = set()
    current = head
    while current is not None:
        if id(current) in visited:
            return True
        visited.add(id(current))
        current = current.next
    return False


def count_message(head):
    """Trả về thông báo đếm số bài, an toàn với danh sách bị lặp vòng (xem đề, mục 2.2)."""
    """Kiểm tra vòng bằng Floyd trước khi đếm để không treo vô hạn."""
    if head is None:
        return "Danh sách phát đang trống."
    if has_loop_v1(head):
        return "Danh sách phát bị lặp vòng, không thể đếm."

    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return f"Danh sách phát có {count} bài."


if __name__ == "__main__":
    codes = ["ZM001", "ZM002", "ZM003", "ZM004", "ZM005"]
    normal = build(codes)
    broken = build(codes, loop_to=2)
    circle = build(codes, loop_to=0)
    repeat = build(["ZM001", "ZM002", "ZM001", "ZM002"])
    for name, head in [("Bình thường", normal), ("Cuối trỏ về giữa", broken), ("Cuối trỏ về đầu", circle), ("Có bài lặp lại", repeat), ("Trống", None)]:
        print(name, "|", has_loop_v1(head), "|", has_loop_v2(head), "|", count_message(head))
