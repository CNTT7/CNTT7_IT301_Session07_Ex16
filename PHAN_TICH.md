# Phân tích và thiết kế: phát hiện danh sách phát bị lặp vòng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `has_loop_v1(head)` | `Node \| None`, node đầu của danh sách liên kết đơn | `False` nếu đi tới `None`; `True` nếu gặp lại node | `None`/danh sách một bài không vòng: `False`; vòng kín, tự trỏ hoặc trỏ về node cũ: `True` |
| `has_loop_v2(head)` | `Node \| None`, node đầu | Cùng kết quả với `v1`; dựa trên danh tính node | Cùng năm bẫy; hai node có cùng `value` nhưng khác đối tượng không tạo vòng |
| `count_message(head)` | `Node \| None` | Chuỗi `Danh sách phát có N bài.` | `None`: chuỗi danh sách trống; có vòng: chuỗi không thể đếm |

## 2. Giải pháp 1

Ý tưởng: dùng giải thuật Floyd (rùa và thỏ). Hai con trỏ xuất phát cùng đầu; rùa đi một bước, thỏ đi hai bước. Nếu thỏ hoặc thỏ kế tiếp là `None` thì không có vòng. Nếu hai con trỏ gặp nhau thì có vòng.

Hình minh họa, ví dụ `ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005 -> ZM003`:

```text
     slow=1 bước/1 lần, fast=2 bước/1 lần
     ZM003 <--------------------------------+
       |                                  |
 ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005
```

Mã giả:

```text
slow <- head
fast <- head
while fast != NULL và fast.next != NULL:
    slow <- slow.next
    fast <- fast.next.next
    nếu slow == fast: trả True
trả False
```

Vì sao giải pháp này luôn dừng: danh sách hữu hạn; fast tiến nhanh và sẽ chạm `None` trên danh sách không vòng, còn danh sách vòng chắc chắn đưa hai con trỏ vào chu kỳ và chúng gặp nhau.

## 3. Giải pháp 2

Ý tưởng: duyệt từng node và ghi lại danh tính (không ghi `value`) vào tập các node đã thăm. Nếu gặp lại cùng đối tượng node thì có vòng; nếu tới `None` thì không có vòng.

Hình minh họa:

```text
ZM001 -> ZM002 -> ZM001 -> ZM002 -> None
  node A   node B     node C     node D
visited = {A, B, C, D}; đến NULL, không lặp

ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005
                 ^                    |
                 +--------------------+
gặp lại node ZM003: True
```

Mã giả:

```text
visited <- tập rỗng
current <- head
while current != NULL:
    nếu current đã có trong visited: trả True
    thêm current vào visited
    current <- current.next
trả False
```

Vì sao giải pháp này luôn dừng: hoặc duyệt tới `None`, hoặc gặp lại node trong tập đã thăm; không phụ thuộc vào số bước cố định.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n) | O(n) |
| Bộ nhớ dùng thêm (Big-O) | O(1) | O(n) |
| Luôn dừng? | Có; tính chất Floyd, không dùng ngưỡng bước | Có; `visited` giới hạn lại các node xuất hiện |
| Dễ đọc, dễ bảo trì | Rất dễ hiểu/triển khai nhưng cần nắm Floyd | Trực quan, dễ kiểm chứng danh tính node |
| Phù hợp với bối cảnh | Rất phù hợp điện thoại, 10.000 node | Chính xác nhưng dùng bộ nhớ tuyến tính trên thiết bị |

Với 10.000 bài, số phần tử phải ghi nhớ của từng giải pháp:

Giải pháp Floyd ghi thêm hai con trỏ và không ghi từng node: khoảng 2 phần tử tham chiếu. Giải pháp tập đã thăm ghi tối đa 10.000 danh tính node.

Giải pháp được chọn cho `count_message`: **Giải pháp 1 (Floyd)** vì cần O(1) bộ nhớ trên điện thoại, vẫn O(n) thời gian và luôn dừng trên cả danh sách bình thường lẫn vòng.

## 5. Chạy tay

### Giải pháp 1, danh sách bình thường

| Bước | Giá trị các biến |
|---|---|
| 0 | `slow=head(ZM001)`, `fast=head(ZM001)` |
| 1 | `slow=ZM002`, `fast=ZM003` |
| 2 | `slow=ZM003`, `fast=ZM005` |
| 3 | `slow=ZM004`, `fast=None` |
| Trả về | `False` |

### Giải pháp 1, danh sách bị lặp vòng về ZM003

| Bước | Giá trị các biến |
|---|---|
| 0 | `slow=ZM001`, `fast=ZM001` |
| 1 | `slow=ZM002`, `fast=ZM003` |
| 2 | `slow=ZM003`, `fast=ZM005.next=ZM003` |
| 3 | `slow=ZM004`, `fast=ZM004` |
| Trả về | `True` |

### Giải pháp 2, danh sách bình thường

| Bước | Giá trị các biến |
|---|---|
| 1 | `current=ZM001`, `visited={node ZM001}` |
| 2 | `current=ZM002`, `visited={ZM001, ZM002}` |
| 3 | `current=ZM003`, `visited={ZM001, ZM002, ZM003}` |
| 4 | `current=ZM004`, `visited={ZM001, ZM002, ZM003, ZM004}` |
| 5 | `current=ZM005`, `visited={ZM001, ZM002, ZM003, ZM004, ZM005}` |
| Trả về | `current=None`, `False` |

### Giải pháp 2, danh sách bị lặp vòng về ZM003

| Bước | Giá trị các biến |
|---|---|
| 1-3 | Lần lượt thăm ZM001, ZM002, ZM003; thêm ba node vào `visited` |
| 4 | Thăm ZM004, thêm node ZM004 |
| 5 | Thăm ZM005, thêm node ZM005 |
| 6 | `next=current` là ZM003 đã có trong `visited` |
| Trả về | `True` |
