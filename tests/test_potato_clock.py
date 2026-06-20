"""测试 potato_clock 模块的纯函数逻辑。"""

from src.potato_clock import compute_hand_angles, format_digital_time


class TestComputeHandAngles:
    """测试 compute_hand_angles 函数的指针角度计算。"""

    def test_midnight_all_at_zero(self) -> None:
        """00:00:00 时三根指针都指向 12 点方向（0°）。"""
        hour_deg, minute_deg, second_deg = compute_hand_angles(0, 0, 0)
        assert hour_deg == 0.0, "午夜时针应在 0°"
        assert minute_deg == 0.0, "午夜分针应在 0°"
        assert second_deg == 0.0, "午夜秒针应在 0°"

    def test_noon_hour_at_zero(self) -> None:
        """12:00:00 时（12 小时制），时针应在 0°。"""
        hour_deg, minute_deg, second_deg = compute_hand_angles(12, 0, 0)
        assert hour_deg == 0.0, "正午时针应在 0°"
        assert minute_deg == 0.0, "正午分针应在 0°"
        assert second_deg == 0.0, "正午秒针应在 0°"

    def test_quarter_past_three_thirty(self) -> None:
        """3:15:30 — 验证每根指针在非零位置的角度。"""
        hour_deg, minute_deg, second_deg = compute_hand_angles(3, 15, 30)

        # 时针：3 小时 + 15 分 + 30 秒 = (3 + 15/60 + 30/3600) * 30
        expected_hour = (3 + 0.25 + 30 / 3600) * 30  # ~97.75°
        assert (
            abs(hour_deg - expected_hour) < 0.01
        ), f"3:15:30 时针应在 {expected_hour}° 附近"

        # 分针：(15 + 30/60) * 6 = 93°
        expected_minute = (15 + 30 / 60) * 6
        assert (
            abs(minute_deg - expected_minute) < 0.01
        ), f"3:15:30 分针应在 {expected_minute}° 附近"

        # 秒针：30 * 6 = 180°
        expected_second = 180.0
        assert second_deg == expected_second, "30 秒时秒针应在 180°"

    def test_hour_hand_advances_with_minutes(self) -> None:
        """时针随分钟推进而移动，整点和半点差 15°。"""
        hour_on_hour, _, _ = compute_hand_angles(6, 0, 0)
        hour_on_half, _, _ = compute_hand_angles(6, 30, 0)
        # 6:00 时针 180°，6:30 时针 195°
        assert abs(hour_on_hour - 180.0) < 0.01, "6:00 时针应在 180°"
        assert abs(hour_on_half - 195.0) < 0.01, "6:30 时针应在 195°"

    def test_full_rotation_second_hand(self) -> None:
        """秒针每过 60 秒完成一圈（360°）。"""
        _, _, deg_at_0 = compute_hand_angles(0, 0, 0)
        _, _, deg_at_60_equiv = compute_hand_angles(0, 1, 0)
        # 60 秒后的秒针等价于整分的秒针 = 0°
        assert deg_at_60_equiv == 0.0, "整分时刻秒针应在 0°"
        assert deg_at_0 == 0.0, "整分时刻秒针应在 0°"


class TestFormatDigitalTime:
    """测试 format_digital_time 函数的数字时间格式化。"""

    def test_midnight(self) -> None:
        """00:00:00 应正确格式化。"""
        assert format_digital_time(0, 0, 0) == "00:00:00", "午夜应格式化为 00:00:00"

    def test_noon(self) -> None:
        """12:00:00 应正确格式化。"""
        assert format_digital_time(12, 0, 0) == "12:00:00", "正午应格式化为 12:00:00"

    def test_pads_single_digit_values(self) -> None:
        """个位数时分秒应零填充。"""
        assert format_digital_time(1, 2, 3) == "01:02:03", "1:02:03 应填充为 01:02:03"

    def test_late_night_boundary(self) -> None:
        """23:59:59 应正确格式化（边界值）。"""
        assert format_digital_time(23, 59, 59) == "23:59:59", "23:59:59 应正确格式化"
