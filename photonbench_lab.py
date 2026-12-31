"""Census số học abstract PhotonBench (arXiv:2612.46612).

Mọi tỉ lệ dùng Fraction chính xác. Abstract in: 64 task thiết kế
silicon-photonic, 46 task kiểm soát thông tin agent thấy; ẩn danh
một số mỗi kiểm tra, GPT-6.2 Sol / GPT-6.3 Astra đạt 69,6 / 73,9%
sau 100 mô phỏng, optimizer tốt nhất trong chín đạt 51,1% (55,8%
biến thể sau); đề đầy đủ 94,6 / 97,8%, phần lớn tăng từ 19 task
chấm ở điều kiện solver không mô phỏng được; 32 task nhanh ngoài
phát triển, Bayesian optimizer + một trả lời model đạt 85,4% sau
100 mô phỏng vs optimizer tốt nhất 62,5% sau 1.000; chương trình
xấp xỉ vật lý cộng 2,9 điểm ngoài phát triển (95%: -0,7 đến 7,0);
Astra đề đầy đủ ngân sách nêu 20 mô phỏng đạt cả 46 task; 12 thiết
bị thụ động solver full-wave 2D, một trả lời nâng pass rate thiết
kế trả về 32 -> 74% (Astra) / 61% (Sol); không thiết kế nào chế tạo.
Abstract không in: tử số/số lần chạy lặp sau các tỉ lệ, tên chín
optimizer, điểm riêng trên 19 task, số mô phỏng thực dùng ở ngân
sách 20, CI cho các tỉ lệ còn lại.
"""
from fractions import Fraction
import math

TASKS_TOTAL = 64
TASKS_CONTROLLED = 46
TASKS_UNSIMULATABLE = 19
TASKS_FAST_HELDOUT = 32
DEVICES = 12
OPTIMIZERS = 9

# Phần trăm in trong abstract, lưu dạng phần mười của phần trăm
ANON = {"sol": 696, "astra": 739, "optimizer": 511, "optimizer_later": 558}
FULL = {"sol": 946, "astra": 978}
HELDOUT = {"one_reply_100": 854, "optimizer_1000": 625}
DEVICES_PCT = {"before": 320, "astra": 740, "sol": 610}
PROGRAM_GAIN = Fraction(29, 10)          # điểm
PROGRAM_CI = (Fraction(-7, 10), Fraction(70, 10))


def rounds_to(k: int, n: int, printed_tenths: int) -> bool:
    """k/n có làm tròn 1dp (nửa lên) về đúng số đã in không."""
    v = Fraction(1000 * k, n)  # phần mười của phần trăm
    return printed_tenths - Fraction(1, 2) <= v < printed_tenths + Fraction(1, 2)


def grid_hits(printed_tenths: int, n: int) -> list[int]:
    """Mọi tử số k sao cho k/n làm tròn về số đã in."""
    return [k for k in range(n + 1) if rounds_to(k, n, printed_tenths)]


def nearest_grid(printed_tenths: int, n: int) -> list[tuple[int, Fraction]]:
    """Hai điểm lưới k/n gần số đã in nhất, kèm giá trị % chính xác."""
    ks = sorted(range(n + 1),
                key=lambda k: abs(Fraction(100 * k, n) - Fraction(printed_tenths, 10)))
    return [(k, Fraction(100 * k, n)) for k in ks[:2]]


def smallest_denominator(printed_tenths: int, max_n: int = 500) -> tuple[int, int]:
    """(k, n) mẫu số nhỏ nhất làm tròn về số đã in."""
    for n in range(1, max_n + 1):
        hits = grid_hits(printed_tenths, n)
        if hits:
            return hits[0], n
    raise ValueError(printed_tenths)


def wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h) * 100, (c + h) * 100


def info_gain() -> dict:
    """Ẩn danh -> đề đầy đủ, cho từng model (điểm và cắt thất bại)."""
    out = {}
    for model in ("sol", "astra"):
        before = Fraction(ANON[model], 10)
        after = Fraction(FULL[model], 10)
        out[model] = {
            "gain_points": after - before,
            "fail_before": 100 - before,
            "fail_after": 100 - after,
            "fail_cut_pct": (after - before) / (100 - before) * 100,
        }
    return out


def most_of_gain_bounds(model: str) -> dict:
    """"Phần lớn mức tăng từ 19 task": nếu 19 task đóng góp > nửa
    tổng gain (điểm x 46 task), gain trung bình trên 19 task phải
    vượt ngưỡng này và 27 task còn lại dưới ngưỡng kia."""
    gain = info_gain()[model]["gain_points"]
    half_total = gain * TASKS_CONTROLLED / 2
    rest = TASKS_CONTROLLED - TASKS_UNSIMULATABLE
    return {
        "unsimulatable_share_pct": Fraction(TASKS_UNSIMULATABLE, TASKS_CONTROLLED) * 100,
        "avg_gain_19_above": half_total / TASKS_UNSIMULATABLE,
        "avg_gain_27_below": half_total / rest,
    }


def heldout_frames() -> dict:
    """85,4% @100 mô phỏng + một trả lời vs 62,5% @1.000 mô phỏng."""
    a = Fraction(HELDOUT["one_reply_100"], 10)
    b = Fraction(HELDOUT["optimizer_1000"], 10)
    return {
        "gap_points": a - b,
        "fail_cut_pct": (a - b) / (100 - b) * 100,
        "budget_ratio": Fraction(1000, 100),
        "program_share_of_gap_pct": PROGRAM_GAIN / (a - b) * 100,
        "program_ci_share_pct": tuple(x / (a - b) * 100 for x in PROGRAM_CI),
    }


def program_interval() -> dict:
    """Khoảng 95% của đóng góp chương trình: chứa 0, SE suy ra."""
    lo, hi = PROGRAM_CI
    se = float(hi - lo) / (2 * 1.959964)
    return {
        "contains_zero": lo < 0 < hi,
        "width_points": hi - lo,
        "implied_se": se,
        "implied_z": float(PROGRAM_GAIN) / se,
    }


def device_frames() -> dict:
    before = Fraction(DEVICES_PCT["before"], 10)
    out = {}
    for model in ("astra", "sol"):
        after = Fraction(DEVICES_PCT[model], 10)
        out[model] = {
            "gain_points": after - before,
            "fail_cut_pct": (after - before) / (100 - before) * 100,
        }
    return out
