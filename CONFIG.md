Với module radar RD-03 (của AI-Thinker), nó sử dụng sóng FMCW 24GHz và cung cấp một tập lệnh qua giao tiếp UART để bạn có thể tinh chỉnh hành vi của cảm biến. 

Để đưa lên giao diện (UI) của cái PC App mà bạn sắp làm, đây là những thông số cốt lõi nhất bạn có thể (và nên) cấu hình:

### 1. Khoảng cách phát hiện (Detection Range / Gates)
Thay vì chỉ nhận biết "có/không" mù quáng, RD-03 chia không gian thành các "cổng khoảng cách" (distance gates) để bạn giới hạn vùng hoạt động.
* **Khoảng cách tối đa (Max Range):** Giới hạn tầm nhìn của radar (tối đa thường từ 5m đến 6.5m tùy điều kiện). Nếu có người đi lại ngoài khoảng này, nó sẽ bỏ qua. Rất hữu ích để tránh bắt nhầm người đi ngang qua hành lang phía sau khu vực trưng bày LED của bạn.
* **Khoảng cách tối thiểu (Min Range):** Bỏ qua các vật thể quá gần radar.

### 2. Độ nhạy (Sensitivity)
RD-03 phân biệt được hai loại chuyển động: Chuyển động lớn (Motion - ví dụ: bước đi) và Vi chuyển động (Micro-motion - ví dụ: nhịp thở, gật đầu, cử động tay nhỏ khi đang đứng yên xem LED).
* **Độ nhạy chung / Độ nhạy từng cổng:** Bạn có thể config mức độ nhạy cảm của radar (thường từ mức 1 đến mức 100, hoặc theo các mốc 1-5 tùy thư viện bạn parse).
* **Lưu ý cho App:** Bạn nên làm slider (thanh trượt) cho thông số này. Nếu không gian xung quanh có nhiều nhiễu như rèm cửa bay, quạt máy, bạn sẽ cần hạ độ nhạy xuống từ PC App để tránh báo sai (false positive).

### 3. Thời gian trễ / Thời gian duy trì (Hold Time / Delay Time)
* **Là gì:** Đây là khoảng thời gian radar tiếp tục giữ trạng thái `1` (Có người) kể từ giây phút cuối cùng nó phát hiện ra vi chuyển động, trước khi rớt xuống `0` (Không có người).
* **Phạm vi:** Thường set bằng giây (ví dụ: từ vài giây lên tới hàng ngàn giây).
* **Ứng dụng:** Cực kỳ quan trọng cho các interactive art. Nếu người xem đứng yên lại một chút, radar có thể mất dấu trong tích tắc. Nếu không set Hold Time, tín hiệu `0/1` gửi vào TouchDesigner sẽ bị chớp tắt liên tục (flickering). Set Hold Time tầm 5-15 giây sẽ làm tín hiệu mượt mà hơn.

### 4. Lệnh "Học môi trường" (Generate Threshold / Noise Calibration)
* **Là gì:** Bản thân RD-03 có một tính năng tự động sinh ngưỡng phát hiện. Đây không hẳn là một thông số để điền số, mà là một lệnh (command) bạn gửi từ PC xuống. Khi kích hoạt, radar sẽ quét không gian tĩnh hiện tại để đo mức độ nhiễu nền, từ đó tự động vạch ra các thông số chuẩn nhất.
* **Trên PC App:** Bạn nên làm một nút bấm dạng "Auto Calibrate". Khi setup tại hiện trường, đuổi hết người ra khỏi khung hình, bấm nút này để radar tự động trừ hao đi các vật thể rung động tĩnh trong môi trường.

### 5. Dữ liệu khoảng cách thực (Real-time Distance - Tính năng ẩn)
* Dù yêu cầu hiện tại của bạn là gửi tín hiệu `0 / 1`, nhưng thực tế gói tin UART của RD-03 liên tục nhổ ra dữ liệu về **khoảng cách chính xác** (theo cm) của mục tiêu gần nhất.
* Nếu trên PC App bạn bóc tách được thêm số này từ ESP32 gửi lên, bạn hoàn toàn có thể đóng gói nó thành một biến OSC thứ hai gửi vào TouchDesigner. Lúc này, TouchDesigner không chỉ biết "có người", mà còn biết "người đang đứng cách bao xa" để làm các hiệu ứng LED tương tác sâu hơn (ví dụ: lại gần thì đèn sáng rực lên, lùi ra xa thì đèn mờ đi).

**Tóm tắt UI Layout cho PC App**
Dựa trên các thông số trên, giao diện cấu hình RD-03 trên máy tính của bạn chỉ cần các thành phần sau là đủ để bao sân:
* Slider `Min Distance` (0.0m - 1.0m)
* Slider `Max Distance` (1.0m - 6.0m)
* Slider `Sensitivity` (Mức 0 - 100)
* Slider `Hold Time Delay` (0s - 60s)
* Button `Calibrate Environment`