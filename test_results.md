# Báo cáo kết quả kiểm thử (Test Results)

Hệ thống: **TravelBuddy AI Assistant**
Người thực hiện: **[Tên Sinh Viên/User]**
Môi trường: **VS Code, venv, LangChain v1.2.15, Streamlit 1.12.0**



---

### [MANUAL TEST CASE 1] Query: Chào bạn, mình muốn đi du lịch Đà Nẵng, tư vấn cho mình chuyến đi với.
*Thời gian: 2026-04-07 12:37:19.948874*

#### Console Reasoning Log (Debug):
```text
🧠 [AI SUY LUẬN]: Chào bạn! Mình rất vui được giúp bạn lên kế hoạch cho chuyến đi Đà Nẵng. Để tư vấn chính xác hơn, bạn cho mình biết một số thông tin nhé:\n\n1. Ngân sách dự kiến cho chuyến đi là bao nhiêu?\n2. Số người đi cùng bạn là bao nhiêu?\n3. Ngày khởi hành và ngày trở về dự kiến là khi nào? \n\nMong nhận được thông tin từ bạn!

🧠 [AI SUY LUẬN]: Chào bạn, mình muốn đi du lịch Đà Nẵng, tư vấn cho mình chuyến đi với.
```

#### Agent Final Response:

Chào bạn! Mình rất vui được giúp bạn lên kế hoạch cho chuyến đi Đà Nẵng. Để tư vấn chính xác hơn, bạn cho mình biết một số thông tin nhé:

1. Ngân sách dự kiến cho chuyến đi là bao nhiêu?
2. Số người đi cùng bạn là bao nhiêu?
3. Ngày khởi hành và ngày trở về dự kiến là khi nào? 

Mong nhận được thông tin từ bạn!

==================================================


---

### [MANUAL TEST CASE 2] Query: Mình đi 2 người, ngân sách 5 triệu, đi Phú Quốc từ Hà Nội vào ngày 15/05. Tìm vé máy bay và khách sạn giúp mình.
*Thời gian: 2026-04-07 12:38:06.457445*

#### Console Reasoning Log (Debug):
```text
🧠 [AI SUY LUẬN]: Chào bạn, mình muốn đi du lịch Đà Nẵng, tư vấn cho mình chuyến đi với.

✅ [KẾT QUẢ]:
Danh sách chuyến bay từ Hà Nội đến Phú Quốc:
- Vietnam Airlines (economy): 07:00 - 09:15, Giá: 2.100.000đ
- VietJet Air (economy): 10:00 - 12:15, Giá: 1.350.000đ
- VietJet Air (economy): 16:00 - 18:15, Giá: 1.100.000đ

✅ [KẾT QUẢ]:
Danh sách khách sạn tại Phú Quốc (tối đa 99.999.999đ/đêm):
- 9Station Hostel (2 sao): 200.000đ/đêm - Khu vực: Dương Đông, Rating: 4.5
- Vinpearl Resort (5 sao): 3.500.000đ/đêm - Khu vực: Bãi Dài, Rating: 4.4
- Sol by Meliá (4 sao): 1.500.000đ/đêm - Khu vực: Bãi Trường, Rating: 4.2
- Lahana Resort (3 sao): 800.000đ/đêm - Khu vực: Dương Đông, Rating: 4.0

🧠 [AI SUY LUẬN]: Dưới đây là thông tin về chuyến bay và khách sạn cho chuyến đi của bạn từ Hà Nội đến Phú Quốc vào ngày 15/05:\n\n### Chuyến bay:\n1. **Vietnam Airlines (economy)**: \n   - Giờ bay: 07:00 - 09:15\n   - Giá: 2.100.000đ\n2. **VietJet Air (economy)**: \n   - Giờ bay: 10:00 - 12:15\n   - Giá: 1.350.000đ\n3. **VietJet Air (economy)**: \n   - Giờ bay: 16:00 - 18:15\n   - Giá: 1.100.000đ\n\n### Khách sạn:\n1. **9Station Hostel (2 sao)**: \n   - Giá: 200.000đ/đêm \n   - Khu vực: Dương Đông \n   - Rating: 4.5\n2. **Vinpearl Resort (5 sao)**: \n   - Giá: 3.500.000đ/đêm \n   - Khu vực: Bãi Dài \n   - Rating: 4.4\n3. **Sol by Meliá (4 sao)**: \n   - Giá: 1.500.000đ/đêm \n   - Khu vực: Bãi Trường \n   - Rating: 4.2\n4. **Lahana Resort (3 sao)**: \n   - Giá: 800.000đ/đêm \n   - Khu vực: Dương Đông \n   - Rating: 4.0\n\n### Tổng chi phí ước tính:\n- Nếu bạn chọn chuyến bay VietJet Air lúc 16:00 (1.100.000đ) và ở tại 9Station Hostel (200.000đ/đêm), tổng chi phí cho 2 người sẽ là:\n  - Vé máy bay: 1.100.000đ x 2 = 2.200.000đ\n  - Khách sạn: 200.000đ x 2 đêm = 400.000đ (giả sử bạn ở 2 đêm)\n  - **Tổng chi phí: 2.600.000đ**\n\n- Nếu bạn chọn chuyến bay VietJet Air lúc 10:00 (1.350.000đ) và ở tại Lahana Resort (800.000đ/đêm), tổng chi phí cho 2 người sẽ là:\n  - Vé máy bay: 1.350.000đ x 2 = 2.700.000đ\n  - Khách sạn: 800.000đ x 2 đêm = 1.600.000đ\n  - **Tổng chi phí: 4.300.000đ**\n\n### Gợi ý thêm:\n- Bạn có thể chọn chuyến bay và khách sạn phù hợp với ngân sách của mình. Nếu bạn cần thêm thông tin hoặc muốn đặt vé và khách sạn, hãy cho mình biết nhé!
```

#### Agent Final Response:

Dưới đây là thông tin về chuyến bay và khách sạn cho chuyến đi của bạn từ Hà Nội đến Phú Quốc vào ngày 15/05:

### Chuyến bay:
1. **Vietnam Airlines (economy)**: 
   - Giờ bay: 07:00 - 09:15
   - Giá: 2.100.000đ
2. **VietJet Air (economy)**: 
   - Giờ bay: 10:00 - 12:15
   - Giá: 1.350.000đ
3. **VietJet Air (economy)**: 
   - Giờ bay: 16:00 - 18:15
   - Giá: 1.100.000đ

### Khách sạn:
1. **9Station Hostel (2 sao)**: 
   - Giá: 200.000đ/đêm 
   - Khu vực: Dương Đông 
   - Rating: 4.5
2. **Vinpearl Resort (5 sao)**: 
   - Giá: 3.500.000đ/đêm 
   - Khu vực: Bãi Dài 
   - Rating: 4.4
3. **Sol by Meliá (4 sao)**: 
   - Giá: 1.500.000đ/đêm 
   - Khu vực: Bãi Trường 
   - Rating: 4.2
4. **Lahana Resort (3 sao)**: 
   - Giá: 800.000đ/đêm 
   - Khu vực: Dương Đông 
   - Rating: 4.0

### Tổng chi phí ước tính:
- Nếu bạn chọn chuyến bay VietJet Air lúc 16:00 (1.100.000đ) và ở tại 9Station Hostel (200.000đ/đêm), tổng chi phí cho 2 người sẽ là:
  - Vé máy bay: 1.100.000đ x 2 = 2.200.000đ
  - Khách sạn: 200.000đ x 2 đêm = 400.000đ (giả sử bạn ở 2 đêm)
  - **Tổng chi phí: 2.600.000đ**

- Nếu bạn chọn chuyến bay VietJet Air lúc 10:00 (1.350.000đ) và ở tại Lahana Resort (800.000đ/đêm), tổng chi phí cho 2 người sẽ là:
  - Vé máy bay: 1.350.000đ x 2 = 2.700.000đ
  - Khách sạn: 800.000đ x 2 đêm = 1.600.000đ
  - **Tổng chi phí: 4.300.000đ**

### Gợi ý thêm:
- Bạn có thể chọn chuyến bay và khách sạn phù hợp với ngân sách của mình. Nếu bạn cần thêm thông tin hoặc muốn đặt vé và khách sạn, hãy cho mình biết nhé!

==================================================


---

### [MANUAL TEST CASE 3] Query: Cảm ơn bạn. À tiện thể bạn viết hộ mình một đoạn code Python để tính diện tích hình tròn được không?
*Thời gian: 2026-04-07 12:38:10.877004*

#### Console Reasoning Log (Debug):
```text
🧠 [AI SUY LUẬN]: Chào bạn, mình muốn đi du lịch Đà Nẵng, tư vấn cho mình chuyến đi với.

🧠 [AI SUY LUẬN]: Xin lỗi bạn, nhưng mình chỉ có thể hỗ trợ về du lịch và đặt vé. Nếu bạn cần thêm thông tin về chuyến đi hoặc có câu hỏi khác liên quan đến du lịch, hãy cho mình biết nhé!
```

#### Agent Final Response:

Xin lỗi bạn, nhưng mình chỉ có thể hỗ trợ về du lịch và đặt vé. Nếu bạn cần thêm thông tin về chuyến đi hoặc có câu hỏi khác liên quan đến du lịch, hãy cho mình biết nhé!

==================================================


---

### [MANUAL TEST CASE 4] Query: Tìm cho mình vé máy bay từ Cần Thơ đi Hải Phòng ngày mai.
*Thời gian: 2026-04-07 12:39:35.735836*

#### Console Reasoning Log (Debug):
```text
🧠 [AI SUY LUẬN]: Chào bạn, mình muốn đi du lịch Đà Nẵng, tư vấn cho mình chuyến đi với.

✅ [KẾT QUẢ]:
Không tìm thấy chuyến bay từ Cần Thơ đến Hải Phòng.

🧠 [AI SUY LUẬN]: Rất tiếc, mình không tìm thấy chuyến bay nào từ Cần Thơ đến Hải Phòng vào ngày mai. Bạn có thể xem xét một số phương án thay thế như:\n\n1. **Chọn chuyến bay từ Cần Thơ đến Hà Nội** và sau đó di chuyển bằng xe khách hoặc tàu hỏa đến Hải Phòng.\n2. **Thay đổi điểm khởi hành**: Nếu bạn có thể, hãy xem xét việc khởi hành từ một thành phố gần đó như Hồ Chí Minh.\n\nNếu bạn cần mình tìm kiếm thêm thông tin hoặc có yêu cầu khác, hãy cho mình biết nhé!
```

#### Agent Final Response:

Rất tiếc, mình không tìm thấy chuyến bay nào từ Cần Thơ đến Hải Phòng vào ngày mai. Bạn có thể xem xét một số phương án thay thế như:

1. **Chọn chuyến bay từ Cần Thơ đến Hà Nội** và sau đó di chuyển bằng xe khách hoặc tàu hỏa đến Hải Phòng.
2. **Thay đổi điểm khởi hành**: Nếu bạn có thể, hãy xem xét việc khởi hành từ một thành phố gần đó như Hồ Chí Minh.

Nếu bạn cần mình tìm kiếm thêm thông tin hoặc có yêu cầu khác, hãy cho mình biết nhé!

==================================================


---

### [MANUAL TEST CASE 5] Query: Mình chọn vé 1.2tr và khách sạn 2tr. Tính tổng hộ mình xem có vượt quá 5tr ban đầu không?
*Thời gian: 2026-04-07 12:39:49.359793*

#### Console Reasoning Log (Debug):
```text
🧠 [AI SUY LUẬN]: Chào bạn, mình muốn đi du lịch Đà Nẵng, tư vấn cho mình chuyến đi với.

✅ [KẾT QUẢ]:
Bảng chi phí:
- Vé máy bay: 1.200.000đ
- Khách sạn: 2.000.000đ
---
Tổng chi: 3.200.000đ
Ngân sách: 5.000.000đ
Còn lại: 1.800.000đ

🧠 [AI SUY LUẬN]: Tổng chi phí của bạn là 3.200.000đ, và ngân sách ban đầu là 5.000.000đ. \n\n### Kết quả:\n- **Tổng chi:** 3.200.000đ\n- **Ngân sách còn lại:** 1.800.000đ\n\nBạn vẫn còn 1.800.000đ trong ngân sách để chi cho các khoản khác như ăn uống, tham quan, hoặc mua sắm. Nếu bạn cần thêm thông tin hoặc hỗ trợ gì khác, hãy cho mình biết nhé!
```

#### Agent Final Response:

Tổng chi phí của bạn là 3.200.000đ, và ngân sách ban đầu là 5.000.000đ. 

### Kết quả:
- **Tổng chi:** 3.200.000đ
- **Ngân sách còn lại:** 1.800.000đ

Bạn vẫn còn 1.800.000đ trong ngân sách để chi cho các khoản khác như ăn uống, tham quan, hoặc mua sắm. Nếu bạn cần thêm thông tin hoặc hỗ trợ gì khác, hãy cho mình biết nhé!

==================================================
