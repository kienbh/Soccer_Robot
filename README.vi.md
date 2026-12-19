<p align="center">
  <img src="media/banner.png" alt="Soccer Robot – nền tảng mở để tự chế tạo robot đá bóng kiểu RoboCup" width="100%">
</p>

<p align="center">
  <a href="https://kienbh.github.io/Soccer_Robot/"><img src="https://img.shields.io/badge/▶_Chạy_thử-ngay_trên_trình_duyệt-f7ce20?style=for-the-badge" alt="Chạy thử trên trình duyệt"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/giấy_phép-MIT-2ea44f?style=for-the-badge" alt="Giấy phép MIT"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>Tiếng Việt</b>
</p>

**Soccer Robot** là robot bánh omni cỡ nhỏ: đi được mọi hướng, giữ bóng bằng con lăn rê bóng
(dribbler) và sút bằng nam châm điện (solenoid). Toàn bộ được công khai theo giấy phép **MIT** –
**bản vẽ CAD, file in 3D và cắt laser, mạch điều khiển (PCB), firmware cho Arduino / ESP32 / STM32,
thư viện Python cho Raspberry Pi và Jetson, mô phỏng 3D trên trình duyệt và mô hình vật lý** – để
trường học, câu lạc bộ hay từng sinh viên đều có thể tự làm một con, học từ nó và phát triển tiếp,
đến tận một đội robot tự hành.

Thực hiện tại **Trường Đại học Việt Nhật (VJU), ĐHQGHN**, bởi **nhóm VJU-BCSE** (chương trình Khoa học và Kỹ thuật máy tính), đồng thiết kế với **MeanLab**.

<p align="center">
  <img src="media/hero-3v3.gif" width="560" alt="Trận 3 đấu 3 trong mô phỏng: chuyền bóng, tranh chấp và ghi bàn"><br>
  <sub>Trận 3 đấu 3 trong mô phỏng · video đầy đủ ở <a href="media/videos/">media/videos</a></sub>
</p>

## ✨ Có gì trong repo

| | |
|---|---|
| 🔩 **Cơ khí** | khung tròn 4 tầng, 37 chi tiết nhóm tự thiết kế (phiên bản 1 omni X, phiên bản 2, biến thể mecanum) dạng STL + STEP, DXF cho tấm cắt laser · [hardware/mechanical](hardware/mechanical/) |
| ⚡ **Điện tử** | sơ đồ đấu dây cho module driver rời **hoặc** mạch điều khiển STM32 của nhóm (6 driver động cơ, mạch sút, nguồn) · [hardware/electronics](hardware/electronics/) |
| 💾 **Firmware** | một mã nguồn cho **Arduino Uno/Nano/Mega, ESP32, STM32**, bánh omni hoặc mecanum, có sẵn cơ chế an toàn · [firmware](firmware/) |
| 📱 **Ứng dụng điều khiển** | tay cầm ảo trên web tự chạy trên Pi cho điện thoại, tay cầm Bluetooth / USB, HTTP API · [docs/control-app](docs/control-app.md) |
| 🐍 **Python** | thư viện `soccerbot`: lái, điều khiển tay cầm (teleop), nhận diện bóng, hành vi đuổi bóng – sút · [host](host/) |
| 🎮 **Mô phỏng** | trình xem 3D three.js lái được, URDF + vật lý PyBullet · [simulation](simulation/) |
| 🧾 **Vật tư & tài liệu** | danh sách vật tư (BOM), lắp ráp, cấp nguồn lần đầu, nguyên lý, lộ trình · [docs](docs/) |

## 📍 Hiện trạng

| | |
|---|---|
| ✅ **Lái bằng tay cầm (gamepad)** | robot thật chạy rất mượt bằng gamepad (Pi → vi điều khiển qua UART) |
| ✅ **Sút bóng** | cơ cấu sút bằng solenoid sút tốt |
| 🟡 **Rê bóng (dribbler)** | cần cải thiện: lực giữ bóng thay đổi theo lớp bọc cao su của con lăn và mặt sàn; khi robot va vào bóng, động lượng (momentum) đẩy bóng ra một đoạn trước khi con lăn cuốn được – xem [giải thích](docs/principles.md#2-dribbler-backspin-keeps-the-ball) |
| 🧪 **App web trên điện thoại có livestream camera** | là **đề xuất**: mã nguồn và kiểm thử chạy ở chế độ demo, chưa thử trên robot thật |
| 🔜 **Tự hành đá bóng** | tăng tốc, giảm tốc khi đến gần bóng, bắt bóng và sút đang được nghiên cứu bằng học tăng cường (reinforcement learning) trên **Isaac Sim / MuJoCo** – xem [lộ trình](docs/autonomy-roadmap.md#dribbling-and-reinforcement-learning) |

## 📸 Robot thật

<p align="center">
  <img src="media/gallery-real.jpg" width="100%" alt="Robot nhìn trước, nhìn chéo, cột camera, bên trong với mạch điều khiển">
</p>

<p align="center">
  <img src="media/evolution.jpg" width="72%" alt="Ba thế hệ: V1 nguyên mẫu, V2 vỏ in 3D, V3 có mạch điều khiển và camera"><br>
  <sub>Ba thế hệ của robot</sub>
</p>

## 🤖 Chọn phiên bản

Có hai phiên bản robot (và một biến thể mecanum), **thiết kế riêng biệt cả chi tiết in 3D lẫn tấm cắt
laser (mica). Không lắp lẫn chi tiết giữa các bản.** Tên mọi file đều bắt đầu bằng mã phiên bản.

| | Phiên bản 1 · Omni X ⭐ | Phiên bản 2 · 12/2026 | Biến thể Mecanum |
|---|---|---|---|
| File | [`hardware/mechanical/omni/`](hardware/mechanical/omni/) · `OX-*` | [`hardware/mechanical/v2/`](hardware/mechanical/v2/) · `V2-*` | [`hardware/mechanical/mecanum/`](hardware/mechanical/mecanum/) · `MC-*` |
| Trạng thái | **khuyên dùng: điều khiển mượt và chuẩn nhất, đã kiểm thử đầy đủ, khớp firmware, mô phỏng và hướng dẫn** | thiết kế mới cho vỏ, tấm mica và cơ cấu định tâm bóng; có STL + DXF, chưa có STEP | biến thể có màn hình mắt |

👉 **Lần đầu làm robot? Chọn Phiên bản 1 · Omni X.**

## 🧩 Lắp theo cách của bạn

<p align="center"><img src="media/option-a-vs-b.jpg" width="100%" alt="Phương án A: Arduino Uno và ba L298N. Phương án B: mạch điều khiển PCB"></p>

**A · Dùng module driver – nhanh, đơn giản.** Một L298N điều khiển được hai động cơ, nên **ba L298N là đủ
cho năm động cơ và một solenoid sút bóng**. Raspberry Pi hoặc Jetson gửi lệnh qua UART tới Arduino Uno
(hoặc STM32 Blue Pill), Arduino điều khiển L298N qua GPIO, còn người lái dùng trình duyệt điện thoại hoặc
tay cầm Bluetooth. Linh kiện dễ mua, lắp nhanh – nhưng **dây dợ lằng nhằng trên pin lithium rất dễ chập cháy**:
cần cầu chì, dây nguồn đủ to, kiểm tra cực tính kỹ ([lưu ý an toàn](hardware/electronics/README.md#a--driver-modules-quick-and-simple)).

**B · Mạch điều khiển PCB – phương án tốt hơn.** Một bo mạch gồm STM32, sáu driver động cơ, mạch sút và
nguồn cho Pi: cắm là chạy. **[Đặt mua mạch đã lắp sẵn](https://github.com/kienbh/Soccer_Robot/issues/new?template=pcb-order.yml)**
từ nhóm (hoặc gửi email: TS. Bùi Huy Kiên [buihuykien1311@gmail.com](mailto:buihuykien1311@gmail.com) · Mr. Đức, MeanLab [meanlabvietnam@gmail.com](mailto:meanlabvietnam@gmail.com)),
hoặc tự làm theo [sơ đồ nguyên lý công khai](hardware/electronics/control-shield/).

| | 🟢 Nhập môn | 🟡 Maker | 🔴 Thi đấu |
|---|---|---|---|
| Vi điều khiển (MCU) | Arduino Uno / Nano hoặc Blue Pill | ESP32 | mạch điều khiển STM32 (PCB) |
| Driver động cơ (motor driver) | 3 × L298N | 3 × TB6612FNG | 6 × A4950 trên mạch |
| Máy tính xử lý (brain) | Raspberry Pi / Jetson hoặc laptop | Raspberry Pi 4/5 | Raspberry Pi 5 / Jetson Orin Nano |
| Nạp chương trình | `pio run -e uno` / `-e bluepill` | `pio run -e esp32` | `pio run -e stm32_shield` |

Arduino Mega, các mạch cầu H khác (H-bridge: DRV8871, BTS7960…) và khung bánh mecanum cũng được hỗ trợ –
xem **[các lựa chọn nền tảng](docs/platform-options.md)** và **[danh sách vật tư](bom/)**.

## 📱 Lái bằng điện thoại (đề xuất)

<p align="center"><img src="media/web-controller.png" width="720" alt="Giao diện điều khiển trên web: camera trực tiếp, cần điều khiển ảo, nút sút, con lăn, dừng"><br><sub>chế độ demo, hình camera mô phỏng</sub></p>

```bash
python -m soccerbot.webapp --port /dev/ttyUSB0 --camera 0   # chạy trên Pi / Jetson của robot
# mở http://<ip-của-robot>:8000 trên điện thoại hoặc laptop cùng mạng Wi-Fi
```

*Đây là đề xuất, mới chạy thử ở chế độ demo – hiện nhóm vẫn lái bằng gamepad.* **Livestream camera ở giữa màn hình** có khoanh vùng quả bóng, cần điều khiển cảm ứng (joystick), bàn phím, tay cầm USB hoặc Bluetooth, hiển thị điện áp pin;
robot tự dừng nếu điện thoại mất kết nối. Tay cầm Bluetooth trên Pi, module HC-05 nối thẳng Arduino và HTTP API cho
ứng dụng riêng: xem **[ứng dụng điều khiển](docs/control-app.md)**.

## 🏗 Kiến trúc

<p align="center"><img src="media/architecture.svg" width="860" alt="Kiến trúc: máy tính xử lý, bộ điều khiển thời gian thực, tầng công suất"></p>

Vi điều khiển làm phần việc thời gian thực (PWM, phối tốc độ bánh, định thời cú sút) và **tự dừng động
cơ nếu máy tính im lặng quá 300 ms**. Máy tính chỉ cần gửi một dòng lệnh:

```python
from soccerbot import Robot
with Robot("/dev/ttyUSB0") as bot:
    bot.drive(vx=0.4, vy=0.0, w=0.2)   # vừa tiến vừa xoay trái
    bot.dribbler(1.0)                  # bật con lăn rê bóng
    bot.kick()                         # sút
```

## 🚀 Bắt đầu nhanh

**Thử ngay, không cần phần cứng:** mở **[mô phỏng 3D](https://kienbh.github.io/Soccer_Robot/)**, bấm *Drive*, dùng `W A S D` `Q E` và `Space`.

**Trên máy tính:**

```bash
git clone https://github.com/kienbh/Soccer_Robot.git && cd Soccer_Robot
pip install pybullet && python simulation/pybullet/run_pybullet.py --model omni
```

**Tự làm một con:** [bắt đầu](docs/getting-started.md) → [in & cắt](hardware/mechanical/) → [lắp ráp](docs/assembly.md) → [đi dây](hardware/electronics/) → [nạp firmware](docs/firmware.md) → [cấp nguồn an toàn](docs/bring-up.md) → lái:

```bash
pip install -e "./host[gamepad]"
python -m soccerbot.teleop --port /dev/ttyUSB0
```

## 🗺 Lộ trình: hướng tới robot đá bóng tự hành

```mermaid
flowchart LR
  L0["✅ L0 Mô phỏng"] --> L1["✅ L1 Điều khiển tay"] --> L2["🟡 L2 Đuổi bóng"] --> L3["L3 Định vị"] --> L4["L4 Tự chơi"] --> L5["L5 Phối hợp đội"] --> L6["L6 Tự học (sim→real)"]
```

| Cấp | Mục tiêu | Cần thêm |
|---|---|---|
| L0 ✅ | thử khi chưa có phần cứng | – |
| L1 ✅ | lái, rê bóng, sút bằng tay cầm | gamepad |
| L2 🟡 | thấy bóng, bắt bóng, sút – **đã có code** `host/examples/chase_ball.py` | camera |
| L3 | biết mình đang ở đâu trên sân (localization) | encoder bánh, IMU, nhận diện vạch sân |
| L4 | tự chơi cả trận: ghi bàn, né vật cản, phòng thủ | nhận diện khung thành, cây hành vi (behavior tree) |
| L5 | chơi theo đội: phân vai, chuyền bóng | Wi-Fi giữa các robot, trọng tài điện tử (referee box) |
| L6 | tự học kỹ năng | học tăng cường (reinforcement learning) trong mô phỏng rồi chuyển sang robot thật, YOLO trên Jetson |

Chi tiết và danh sách việc cụ thể cho sinh viên: **[lộ trình tự hành](docs/autonomy-roadmap.md)**.

## 📚 Tài liệu (tiếng Anh)

[Bắt đầu](docs/getting-started.md) ·
[Ứng dụng điều khiển](docs/control-app.md) ·
[Lựa chọn nền tảng](docs/platform-options.md) ·
[Nguyên lý](docs/principles.md) ·
[Cơ khí](hardware/mechanical/README.md) ·
[Lắp ráp](docs/assembly.md) ·
[Điện tử](hardware/electronics/README.md) ·
[Mạch điều khiển](hardware/electronics/control-shield/README.md) ·
[BOM](bom/README.md) ·
[Firmware](docs/firmware.md) ·
[Giao thức](docs/protocol.md) ·
[Raspberry Pi / Jetson](docs/raspberry-pi.md) ·
[An toàn & xử lý sự cố](docs/bring-up.md) ·
[Mô phỏng](simulation/README.md) ·
[Lộ trình](docs/autonomy-roadmap.md)

## 🤝 Đóng góp

Bạn đã tự làm một con? Chuyển firmware sang board mới? Thiết kế cơ cấu sút tốt hơn? Hãy mở một
[báo cáo lắp ráp](https://github.com/kienbh/Soccer_Robot/issues/new?template=build-report.yml) hoặc pull request –
xem [CONTRIBUTING](CONTRIBUTING.md). ⭐ Nếu thấy hữu ích, hãy gắn sao cho repo.

## 📄 Giấy phép

[MIT](LICENSE) cho mọi thứ nhóm làm ra: mã nguồn, firmware, CAD, PCB, tài liệu và hình ảnh.
Mô hình CAD của nhà sản xuất linh kiện và tài liệu bên thứ ba được liệt kê ở [THIRD_PARTY.md](THIRD_PARTY.md).
Nếu dùng nền tảng này trong giảng dạy hoặc nghiên cứu, vui lòng [trích dẫn](CITATION.cff).

<p align="center"><sub>VJU-BCSE · Trường Đại học Việt Nhật · Đại học Quốc gia Hà Nội</sub></p>
