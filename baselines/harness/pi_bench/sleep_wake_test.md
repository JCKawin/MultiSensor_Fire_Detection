# Pi 5 sleep / wake measurement

Do this on the Raspberry Pi 5, not on the laptop. Verify that wake-from-halt
works on the installed Raspberry Pi OS version before relying on state S2.
Some images ignore the power-button overlay or need a config.txt line that
differs by release. If halt does not wake from the button, record that and
do not publish an S2 number.

## States

- S1: booted, camera closed, no model loaded. Desktop or console is up, idle.
- S2: halted (`sudo halt`). Wake with the onboard power button, or with a
  momentary switch on GPIO 3 (physical pin 5) to ground, which the firmware
  accepts as a wake source on current Pi OS. Confirm which one you used.

## What to measure, 10 repetitions each

1. Idle power (W) from the INA219/INA226 log or the USB meter, over 30 s,
   after 60 s of settling. Report mean and standard deviation.
2. For S2 only: wake-to-first-inference latency. Start the clock at the
   button press (a second person, or a GPIO tap logged against the power
   meter's time base). Stop at the first completed inference printed by
   `bench_models.py`. The model file must already be on disk. Report mean
   and standard deviation over 10 wakes.
3. Note the OS (`cat /etc/os-release`), the boot config lines you changed,
   and whether the camera ribbon was attached.

## How to reduce the 10 repetitions

Mean = sum / 10. Sample standard deviation uses divisor 9 (n - 1).
Write both next to the raw 10 numbers in the lab notebook. Copy the means
into `results/` only after the laptop-side table is joined, and label the
column `raspberry-pi-5`.

## Warning

If `sudo halt` does not return when the button is pressed, the board is not
in a state this protocol can measure. Power-cycle, record the OS version,
and leave S2 blank rather than substituting a reboot time.
