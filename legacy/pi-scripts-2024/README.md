# 2024 Raspberry Pi scripts (legacy)

The first Raspberry Pi programs of the robot, developed in-house by the team in 2024
(working name `xeTuHanh_Stm32`, "self-driving car with STM32"), kept here for reference and history.
They talk to the old STM32 firmware with **single letters at 9600 baud**; the new firmware still
understands those letters (see [docs/protocol.md](../../docs/protocol.md#legacy-single-letter-commands)),
but new work should use the [`soccerbot`](../../host/) library.

| File | What it does |
|---|---|
| `gampad_Controller.py` | gamepad → single-letter commands over `/dev/ttyAMA0` (the script used at events) |
| `gamepad_Test.py` | prints gamepad axes and buttons |
| `robot_Stm32.py`, `Uart_stm32_pi.py`, `dieuKhien.py` | UART links and keyboard driving |
| `dieuKhienCamera.py`, `piCamera.py`, `testVideoStream.py` | Pi camera tests (Picamera2) |
| `ball_tracking_mine.py` | colour ball tracking with OpenCV |
| `nhanDIenKhuonMat.py` | face detection test (needs OpenCV's `haarcascade_frontalface_default.xml`, from `cv2.data.haarcascades`) |
| `cambienSieuAm.py` | ultrasonic sensor test |
| `manHinh.py` | OLED display |
| `arduino.py`, `testGet_Ip_from_Wifi.py` | small helpers |

Known issue fixed in the new library: in `gampad_Controller.py` the line `if x_axis or y_axis:` reacts
to tiny stick drift and the robot creeps; `soccerbot.teleop` adds a dead zone and a loop delay.

Not included: a copy of the pyimagesearch ball-tracking tutorial code and its GIF (not ours to
relicense), test photos, and OpenCV's Haar cascade file.
