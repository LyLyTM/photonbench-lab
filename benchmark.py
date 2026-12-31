"""In 6 bảng census cho abstract PhotonBench."""
from fractions import Fraction

import photonbench_lab as p


def pct(fr, dp=2):
    return f"{float(fr):.{dp}f}"


print("== 1. Lưới mẫu số k/46 (46 task kiểm soát thông tin) ==")
for label, printed in [("Sol ẩn danh 69,6", 696), ("Astra ẩn danh 73,9", 739),
                       ("optimizer tốt nhất 51,1", 511),
                       ("optimizer biến thể sau 55,8", 558),
                       ("Sol đề đầy đủ 94,6", 946), ("Astra đề đầy đủ 97,8", 978)]:
    hits = p.grid_hits(printed, 46)
    near = ", ".join(f"{k}/46={pct(v,1)}" for k, v in p.nearest_grid(printed, 46))
    print(f"{label}: tử số khớp lưới {hits if hits else 'KHÔNG CÓ'} (gần nhất {near})")

print("\n== 2. Lưới k/32 (held-out) và k/12 (thiết bị) ==")
for label, printed, n in [("một trả lời @100: 85,4", 854, 32),
                          ("optimizer @1.000: 62,5", 625, 32),
                          ("thiết bị trước 32", 320, 12),
                          ("thiết bị Astra 74", 740, 12),
                          ("thiết bị Sol 61", 610, 12)]:
    hits = p.grid_hits(printed, n)
    print(f"{label}: tử số khớp lưới k/{n} {hits if hits else 'KHÔNG CÓ'}")

print("\n== 3. Mẫu số nhỏ nhất của các tỉ lệ ngoài lưới ==")
for printed in (511, 558, 946, 854):
    k, n = p.smallest_denominator(printed)
    print(f"{printed/10:.1f}% -> {k}/{n} = {pct(Fraction(100*k, n),1)}%")

print("\n== 4. Ẩn danh -> đề đầy đủ ==")
for model, g in p.info_gain().items():
    b = p.most_of_gain_bounds(model)
    print(f"{model}: +{pct(g['gain_points'],1)} điểm, thất bại "
          f"{pct(g['fail_before'],1)} -> {pct(g['fail_after'],1)} "
          f"(cắt {pct(g['fail_cut_pct'])}%); 'phần lớn từ 19 task' "
          f"({pct(b['unsimulatable_share_pct'])}% số task) hàm ý gain TB "
          f"19 task > {pct(b['avg_gain_19_above'])} điểm, 27 còn lại "
          f"< {pct(b['avg_gain_27_below'])}")

print("\n== 5. Held-out: một trả lời @100 vs optimizer @1.000 ==")
f = p.heldout_frames()
print(f"85,4 vs 62,5: chênh {pct(f['gap_points'],1)} điểm, cắt "
      f"{pct(f['fail_cut_pct'])}% thất bại, ngân sách mô phỏng ít hơn "
      f"{f['budget_ratio']}x")
iv = p.program_interval()
print(f"chương trình vật lý +2,9 điểm, 95% [-0,7; 7,0] chứa 0: "
      f"{iv['contains_zero']}, rộng {pct(iv['width_points'],1)} điểm, "
      f"SE suy ra {iv['implied_se']:.2f}, z ~ {iv['implied_z']:.2f}; "
      f"phần của chênh 22,9 điểm: {pct(f['program_share_of_gap_pct'])}% "
      f"(khoảng [{pct(f['program_ci_share_pct'][0])}; "
      f"{pct(f['program_ci_share_pct'][1])}]%)")

print("\n== 6. 46/46 ở ngân sách nêu 20 + thiết bị 12 ==")
lo, hi = p.wilson(46, 46)
print(f"Astra 46/46: Wilson 95% [{lo:.2f}; {hi:.2f}]% — hoàn hảo trên "
      f"46 task vẫn tương thích tỉ lệ thật ~92,3%")
for model, d in p.device_frames().items():
    print(f"thiết bị {model}: +{pct(d['gain_points'],0)} điểm, cắt "
          f"{pct(d['fail_cut_pct'])}% thất bại (mẫu số thiết kế trả về không in)")
