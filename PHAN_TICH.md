# Phân tích và thiết kế: Zalo Draft Undo CLI

## 1. Input / Output của các chức năng

| Chức năng | Input | Trường hợp hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Xem tin nhắn | Lựa chọn `1` | In `Tin nhắn: ` kèm nội dung; nếu chưa có từ thì là `(trống)`. Không thay đổi hai ngăn xếp. | Không có lỗi nghiệp vụ. |
| 2. Gõ một từ | Lựa chọn `2`, sau đó nhập chuỗi từ | Bỏ khoảng trắng ở hai đầu, thêm từ vào cuối tin nhắn, đẩy `("gõ", từ)` vào ngăn xếp hoàn tác và xóa ngăn xếp làm lại. In nội dung mới. | Chuỗi rỗng, chỉ có khoảng trắng, chứa khoảng trắng ở giữa hoặc dài hơn 20 ký tự: `Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự`. Tin nhắn và lịch sử không đổi. |
| 3. Xóa từ cuối | Lựa chọn `3` | Lấy từ cuối khỏi tin nhắn, đẩy `("xóa", từ)` vào ngăn xếp hoàn tác, xóa ngăn xếp làm lại. In từ đã xóa và nội dung mới. | Tin nhắn rỗng: `Lỗi: Tin nhắn đang trống`; không thay đổi lịch sử. |
| 4. Hoàn tác | Lựa chọn `4` | Lấy thao tác gần nhất khỏi ngăn xếp hoàn tác. Nếu là `gõ`, bỏ từ cuối; nếu là `xóa`, thêm từ trở lại. Đẩy thao tác sang ngăn xếp làm lại. | Ngăn xếp hoàn tác rỗng: `Lỗi: Không có thao tác để hoàn tác`. Nội dung không đổi. |
| 5. Làm lại | Lựa chọn `5` | Lấy thao tác gần nhất khỏi ngăn xếp làm lại. Nếu là `gõ`, thêm từ; nếu là `xóa`, bỏ từ cuối. Đẩy thao tác trở lại ngăn xếp hoàn tác. | Ngăn xếp làm lại rỗng: `Lỗi: Không có thao tác để làm lại`. Nội dung không đổi. Đặc biệt, gõ hoặc xóa mới sẽ xóa lịch sử làm lại. |
| 6. Thoát | Lựa chọn `6` | In `Đã lưu bản nháp. Tạm biệt!` và kết thúc chương trình. | — |
| Menu không hợp lệ | Chuỗi không phải `1` đến `6` | — | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` rồi hiện lại menu, không dừng chương trình. |

### ArrayStack

- `push(value)`: thêm phần tử vào cuối list `_items`.
- `pop()`: lấy và xóa phần tử cuối; nếu rỗng, báo `IndexError("ngăn xếp rỗng")`.
- `peek()`: đọc phần tử cuối nhưng không xóa; nếu rỗng, báo `IndexError("ngăn xếp rỗng")`.
- `is_empty()`: kiểm tra ngăn xếp có rỗng không.
- `size()`: trả về số phần tử.

## 2. Luồng chương trình

1. Tạo `Draft`, sau đó đưa lần lượt ba từ `Chào`, `anh`, `Hùng` vào tin nhắn. Các thao tác khởi tạo được lưu trong ngăn xếp hoàn tác để người dùng có thể hoàn tác đến tin nhắn trống.
2. In menu và nhận lựa chọn.
3. Với lựa chọn 1, hiển thị tin nhắn.
4. Với lựa chọn 2 hoặc 3, kiểm tra dữ liệu rồi thay đổi tin nhắn; lưu thao tác vào ngăn xếp hoàn tác và xóa toàn bộ ngăn xếp làm lại.
5. Với lựa chọn 4, lấy thao tác ở đỉnh ngăn xếp hoàn tác và đảo ngược tác động của nó; chuyển thao tác sang ngăn xếp làm lại.
6. Với lựa chọn 5, thực hiện lại thao tác ở đỉnh ngăn xếp làm lại; chuyển thao tác về ngăn xếp hoàn tác.
7. Nếu ngăn xếp tương ứng rỗng hoặc dữ liệu không hợp lệ, in thông báo lỗi và tiếp tục vòng lặp.
8. Với lựa chọn 6, in lời chào tạm biệt và kết thúc.

**Mã giả hoàn tác:**

```text
nếu undo_stack rỗng: báo lỗi
ngược lại:
    thao_tác = undo_stack.pop()
    nếu thao_tác là gõ: bỏ từ cuối tin nhắn
    nếu thao_tác là xóa: thêm từ trở lại cuối tin nhắn
    redo_stack.push(thao_tác)
```

**Mã giả làm lại:**

```text
nếu redo_stack rỗng: báo lỗi
ngược lại:
    thao_tác = redo_stack.pop()
    nếu thao_tác là gõ: thêm từ vào cuối tin nhắn
    nếu thao_tác là xóa: bỏ từ cuối tin nhắn
    undo_stack.push(thao_tác)
```

## 3. Hai ngăn xếp sau từng thao tác của màn hình mẫu

Quy ước: mỗi thao tác được ghi dưới dạng `(loại, từ)`; phần tử bên phải là đỉnh ngăn xếp. Ban đầu, ba từ trong tin nhắn mẫu được xem là ba thao tác gõ để có thể hoàn tác chúng.

| Bước | Thao tác | Tin nhắn | Ngăn xếp hoàn tác (đáy → đỉnh) | Ngăn xếp làm lại (đáy → đỉnh) |
|---|---|---|---|---|
| 0 | Khởi tạo | `Chào anh Hùng` | `(gõ, Chào), (gõ, anh), (gõ, Hùng)` | `[]` |
| 1 | Xem tin nhắn | `Chào anh Hùng` | `(gõ, Chào), (gõ, anh), (gõ, Hùng)` | `[]` |
| 2 | Xóa `Hùng` | `Chào anh` | `(gõ, Chào), (gõ, anh), (gõ, Hùng), (xóa, Hùng)` | `[]` |
| 3 | Gõ `Lan` | `Chào anh Lan` | `(gõ, Chào), (gõ, anh), (gõ, Hùng), (xóa, Hùng), (gõ, Lan)` | `[]` |
| 4 | Hoàn tác gõ `Lan` | `Chào anh` | `(gõ, Chào), (gõ, anh), (gõ, Hùng), (xóa, Hùng)` | `(gõ, Lan)` |

Nếu tiếp tục hoàn tác ở bước 4, thao tác `(xóa, Hùng)` sẽ được chuyển sang ngăn xếp làm lại và từ `Hùng` được thêm lại vào tin nhắn. Làm lại thao tác đó sẽ xóa `Hùng` lần nữa.

## 4. Vì sao đỉnh ngăn xếp ở cuối list?

| Cách cài đặt | `push` | `pop` | Lý do |
|---|---:|---:|---|
| Đỉnh ở cuối list (`append`, `pop`) | O(1) trung bình (amortized) | O(1) | Thêm hoặc xóa phần tử cuối không phải dịch chuyển các phần tử khác. |
| Đỉnh ở đầu list (`insert(0, ...)`, `pop(0)`) | O(n) | O(n) | Khi thêm hoặc xóa đầu list, các phần tử còn lại phải dịch chuyển vị trí. |

Vì vậy, đặt đỉnh ở cuối list giúp hai thao tác chính của ngăn xếp hiệu quả hơn. `peek`, `is_empty` và `size` đều có thời gian O(1) trong cách cài đặt này.
