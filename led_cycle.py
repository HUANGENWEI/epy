"""
led_cycle.py

說明：在 ePy 板上每 3 秒做一個循環，每個循環中依序亮紅、黃、綠燈各 1 秒。
符合專案慣例：
- 使用 function（不使用 class）
- 使用 utime.ticks_ms() 做非阻塞時間判斷
- 使用 machine.LED 的 'ledr', 'ledy', 'ledg' 名稱
"""

import utime
from machine import LED


# 建立 LED 物件（依照本專案約定的名稱）
led_r = LED('ledr')
led_y = LED('ledy')
led_g = LED('ledg')


def _set_only(led_to_on):
    """只打開一個 LED，其他關閉（簡單封裝）。

    led_to_on: 可以是 led_r / led_y / led_g 或 None（代表全部關燈）。
    """
    # 先全部關
    led_r.off()
    led_y.off()
    led_g.off()

    # 再打開指定的（若有）
    if led_to_on is not None:
        led_to_on.on()


def main():
    """主程式：每 3 秒為一個週期，0-1s 紅燈、1-2s 黃燈、2-3s 綠燈。"""
    PERIOD_MS = 3000
    SEG_MS = 1000  # 每個顏色持續時間

    start = utime.ticks_ms()

    while True:
        now = utime.ticks_ms()
        elapsed = now - start
        # 對 3 秒週期取模
        pos = elapsed % PERIOD_MS

        if pos < SEG_MS:
            # 0..999 ms -> 紅燈
            _set_only(led_r)
        elif pos < SEG_MS * 2:
            # 1000..1999 ms -> 黃燈
            _set_only(led_y)
        else:
            # 2000..2999 ms -> 綠燈
            _set_only(led_g)

        # 短暫暫停降低 CPU 使用率（50ms 精度足夠）
        utime.sleep_ms(50)


if __name__ == '__main__':
    main()
