# Gap analysis (L1.8)

The claim under comparison is an ESP32-class MCU that senses and aims on its own, then wakes a sleeping Raspberry Pi-class MPU for fire vision. Cells below are taken from pages opened for this table. A cell is `partial` when the opened page supports only part of the column.

## Matrix

| work | (a) MCU-side sensing+aiming autonomy | (b) wakes a sleeping MPU | (c) multimodal fire fusion | (d) hardware-agnostic MCU–MPU API | hardware | open code |
|---|---|---|---|---|---|---|
| hashim2026firerover | yes: ESP32 actuation aims nozzle | no: both controllers stay awake | partial: weighted sensor and vision score | no: no shared fire schema | ESP32 and Raspberry Pi 4 | not stated |
| teja2026hierarchicalfire | no: abstract names no servo | no: Pi hub triggers the camera | no: threshold, then a detector | no: radio link, not a schema | ESP32 nodes, NRF24L01, Pi, ESP32-CAM | not stated |
| nafis2024quantizedfire | no: PDF extract names no servo | partial: serial turns the camera on | no: a gate, not feature fusion | no: plain serial, not a schema | ESP32 and Raspberry Pi 4 in the author PDF | not stated |
| singh2025flames | partial: stepper scan, then halt | no: Pi analysis runs in parallel | partial: lux, flicker, and color | no: flags, not a fire API | ESP32, Pi 5, Artix-7 | URL printed in the PDF; repo not opened |
| ismayanti2025c45fire | yes: same ESP32 drives the nozzle | no: no second processor | no: decision tree on sensors | no: Firebase, not an MCU API | ESP32, servo, pump | not stated |
| nagrale2026esp32robot | yes: ESP32 aims the nozzle | no: no second processor | no: flame rules plus MQ-2 | no: no inter-processor API | ESP32 and a servo nozzle | not stated |
| putra2025apar | partial: servo pulls an extinguisher lever | no: one ESP32-CAM does both | no: camera is feedback only | no: Wi-Fi command, not a schema | ESP32-CAM and MG996R | not stated |
| akraam2026esp32mq2 | no: sprinkler, not servo aiming | no: camera stays on one chip | partial: both indications required | no: no second processor | ESP32-CAM and MQ-2 | not stated |
| fotiou2026robofirefusenet | no: abstract names no actuator | no: no device pair named | yes: RGB and infrared fusion | no: not an MCU–MPU API | board not named | not stated |
| kim2024multisensor | no: no actuator named | no: one sensor board | partial: sensor series only | no: no second processor | manufactured multi-sensor board | not stated |
| chowdhery2019visualwakewords | no: person task, no aiming | no: does not wake another computer | no: one camera, two classes | no: a dataset, not an API | microcontroller, 250 KB budget | not stated |
| kang2017neurosurgeon | no: no fire sensing or aiming | no: both sides run one DNN | no: not a fire modality pair | no: a layer split, not fire | mobile device and a datacenter | not stated |
| firmata2026protocol | no: the host commands the pins | no: the host must stay awake | no: not a fire method | partial: generic pin protocol | host computer and an Arduino | arduino firmware repo shows LGPL-2.1 |
| arduino2026portentax8 | no: no fire aiming | no: the Linux side stays up | no: named calls, not fire | partial: RPC on a single board | i.MX 8M Mini and STM32H747 | Arduino core |
| openamp2026rpmsg | no: transport only | no: no wake policy stated | no: not fire | partial: virtio messages, not fire | a host CPU and a remote CPU | project documentation |

## Nearest prior art

The three closest opened works are hashim2026firerover, nafis2024quantizedfire, and teja2026hierarchicalfire.

hashim2026firerover has (a) and a partial (c). The journal page gives actuation, including the servo nozzle, to the ESP32, and it combines flame, smoke, and HSV vision in a weighted confidence score. It lacks (b) and (d). Both boards are described as active while the rover monitors. The page does not say the Pi sleeps, and it does not define a hardware-agnostic fire API.

nafis2024quantizedfire has a partial (b) and lacks (a), (c), and (d). The author-uploaded PDF says the ESP32 sends serial data and the Raspberry Pi turns its camera on. The Pi is already listening on that serial line, so this is not a suspend wake. The opened IEEE abstract states 96.48% test accuracy, 88% pruned accuracy, a 1.8 MB quantized model, 1.9 mS inference, and 5.3 W average power, and that abstract does not describe the two boards, a servo, or sleep.

teja2026hierarchicalfire lacks (a), (b), (c), and (d). It is still the closest journal abstract for a sensor reading that starts a camera check: ESP32 nodes report temperature, flame, and smoke, and the Raspberry Pi then triggers an ESP32-CAM. The device that is started is the camera node. The Pi is the hub. The abstract states a 2–3 s detection latency, 97.8% communication reliability, 96% visual accuracy, and 60% lower power than continuous vision. It does not mention a servo or an API.

## Risk to novelty

none found in 5 searches covers (a) and (b) together for fire.

hashim2026firerover already covers two columns, (a) and partial (c), with an always-on Pi. singh2025flames covers two partial columns: the ESP32 scans on a stepper and can halt, and lux, flicker, and color run together. The Pi 5 path runs in parallel, so (b) is no. firmata2026protocol, arduino2026portentax8, and openamp2026rpmsg cover only a partial (d). Firmata keeps the host awake. The Portenta calls are named functions on one board. OpenAMP is a virtio bus. None of the three is a fire schema.

ismayanti2025c45fire, nagrale2026esp32robot, and putra2025apar aim from the same MCU that senses, and they have no second processor. akraam2026esp32mq2 keeps the MQ-2 and the camera on one ESP32-CAM. Those rows do not become a system that both aims and wakes a Pi.

## Queries

These five queries were run on 2026-12-14. No opened hit puts MCU aiming and a sleeping-Pi wake in the same fire system.

1. `ESP32 wake Raspberry Pi fire detection servo OR nozzle OR "pan tilt"`
2. `"microcontroller" wake OR "wakes" "Raspberry Pi" fire camera OR vision sleep OR sleeping`
3. `hierarchical fire detection sensor triggers camera low power ESP32 Raspberry Pi`
4. `"Raspberry Pi" fire (wake OR wakes OR "wakes up" OR "turned on" OR "powers on") (ESP32) (servo OR nozzle OR "pan-tilt" OR aiming)`
5. `"ESP32" "Raspberry Pi" fire detection "serial" camera "turn on" OR "wakes" sensor gate`

Opened hits that are not rows, and why they miss (a)+(b):

- IJEDR2603489, the IJSET ESP32-CAM pan-tilt paper, and the Zenodo HSV suppression record aim a nozzle from one ESP32-class board. They do not wake a second computer. Author lists were incomplete on the IJSET and Zenodo extracts, so they were not added.
- The ScienceDirect YOLO11n record and the a-chen711 sprinkler repository put nozzle aiming on the Raspberry Pi. That is not MCU-side aiming.
- `studas/rpi_auto_aim` is not a fire project. The Pi stays on, computes the visual error, and sends it to an ESP32 PID over I2C.
- A RaspberryTips guide uses an ESP32 relay to power a Pi. It is not a fire detector and it does not aim.
- `bugsNburgers/IOT-Fire-Alarm-System` is a repository README. An ESP32 serial `FIRE` line makes a Python script save a webcam frame. The host is not described as asleep, and nothing aims.
- `HoLeDuyLinh/Fire_Detection_Alert_System` is a repository README. An ESP32 sensor node and a Pi YOLOv8-LSTM stack are both present. The README does not say the Pi sleeps and does not describe aiming.
- Raspberry Pi 5 suspend-to-RAM news, including an RP2350 button-wake suggestion, is not a fire paper.
- Tokay Lite wakes one ESP32-S3 from its own PIR. There is no Pi.
