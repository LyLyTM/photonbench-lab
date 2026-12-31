# photonbench-lab — Census số học abstract PhotonBench (arXiv:2612.46612)

Đọc kỹ abstract của *PhotonBench: One LLM Call Is Worth a Thousand
Simulations in Photonic Design* (Peixuan Yang và cộng sự — nộp
29/12/2026, https://arxiv.org/abs/2612.46612) và kiểm tra xem các
con số trong abstract tự nó suy ra được điều gì, và điều gì không
suy ra được. Không chạy hệ gốc; mọi tỉ lệ dùng `Fraction` chính
xác, thư viện chuẩn thuần.

## Hệ thống trong paper (theo abstract)

PhotonBench gồm 64 task thiết kế silicon-photonic, từ một ring
resonator đến chip đa kênh đã route. Agent ngôn ngữ thường đọc tên,
đơn vị và đặc tả, còn optimizer chỉ nhận số; trên 46 task tác giả
kiểm soát thông tin agent thấy. Với một số ẩn danh mỗi kiểm tra,
GPT-6.2 Sol và GPT-6.3 Astra đạt 69,6% và 73,9% sau 100 mô phỏng,
optimizer tốt nhất trong chín đạt 51,1% (55,8% ở biến thể sau). Với
đề đầy đủ hai agent đạt 94,6% và 97,8%; phần lớn mức tăng đến từ 19
task chấm ở điều kiện solver không mô phỏng được. Hỏi model một lần
trước tìm kiếm (thiết kế, khoảng tham số, reserve cho mỗi kiểm tra
số, chương trình xấp xỉ vật lý): trên 32 task nhanh không dùng khi
phát triển, Bayesian optimizer kèm một trả lời đạt 85,4% sau 100 mô
phỏng so với 62,5% của optimizer tốt nhất sau 1.000; chương trình
cộng 2,9 điểm ngoài phát triển (khoảng 95%: −0,7 đến 7,0). Astra
trong vòng lặp, đề đầy đủ, ngân sách nêu 20 mô phỏng, nộp thiết kế
đạt ở cả 46 task. Trên 12 thiết bị thụ động với solver full-wave
2D viết sau khi phương pháp đã cố định, một trả lời nâng pass rate
thiết kế trả về từ 32% lên 74% (Astra) hoặc 61% (Sol). Mọi pass
rate từ mô phỏng; không thiết kế nào được chế tạo.

Abstract không in: tử số và số lần chạy lặp đứng sau các tỉ lệ, tên
chín optimizer và cái nào tốt nhất ở từng mốc, điểm riêng trên 19
task không mô phỏng được, số mô phỏng thực dùng khi ngân sách nêu
là 20, CI cho mọi tỉ lệ trừ đóng góp 2,9 điểm.

## Phát hiện census

1. **Lưới mẫu số k/46 khớp một nửa, trượt một nửa.** Bước lưới
   100/46 ≈ 2,17 điểm. Khớp đúng: 69,6% = 32/46, 73,9% = 34/46,
   97,8% = 45/46. Không khớp: 51,1% (gần nhất 23/46 = 50,0 và
   24/46 = 52,2), 55,8% (54,3 / 56,5), 94,6% (93,5 / 95,7). Ba tỉ
   lệ ngoài lưới buộc phải là trung bình qua lần chạy/biến thể mà
   abstract không khai — và đáng chú ý là phía optimizer cùng một
   trong hai số đề đầy đủ nằm ngoài lưới, trong khi hai số ẩn danh
   của agent nằm đúng trên lưới.
2. **Cùng mẫu ở held-out và thiết bị.** Trên 32 task: 62,5% =
   20/32 khớp lưới, 85,4% không (27/32 = 84,4, 28/32 = 87,5).
   Trên 12 thiết bị bước lưới 8,33 điểm: cả 32%, 74%, 61% đều
   ngoài lưới k/12 — đúng như abstract nói mẫu số là "thiết kế
   được trả về", nhưng số thiết kế trả về không in nên không tỉ
   lệ nào trong ba tỉ lệ này neo được. Mẫu số nhỏ nhất tương
   thích: 51,1% → 23/45, 55,8% → 24/43, 94,6% → 35/37,
   85,4% → 35/41.
3. **Thông tin đề bài đáng giá hơn mô phỏng — và tập trung ở task
   không mô phỏng được.** Ẩn danh → đề đầy đủ: Sol +25,0 điểm
   (thất bại 30,4 → 5,4, cắt 82,24%), Astra +23,9 điểm (26,1 →
   2,2, cắt 91,57%). "Phần lớn mức tăng từ 19 task" — 19/46 =
   41,30% số task — hàm ý gain trung bình trên 19 task đó vượt
   30,26 điểm (Sol) / 28,93 (Astra) trong khi 27 task còn lại
   dưới 21,30 / 20,36. Tức phần headline đến từ đúng những task
   mà điều kiện chấm nằm ngoài solver: agent đọc đề đoán được
   điều optimizer không có cách biết. Điểm riêng của 19 task
   không in nên không tách thêm được.
4. **Một trả lời thắng ngân sách gấp mười, nhưng thành phần được
   quảng bá có khoảng chứa 0.** 85,4% @100 mô phỏng vs 62,5%
   @1.000: chênh 22,9 điểm, cắt 61,07% thất bại với ngân sách ít
   hơn 10x. Nhưng chương trình xấp xỉ vật lý chỉ cộng 2,9 điểm
   với khoảng 95% [−0,7; 7,0] — chứa 0, rộng 7,7 điểm, SE suy ra
   ≈ 1,96, z ≈ 1,48. So với chênh 22,9 điểm, phần của chương
   trình là 12,66% và khoảng của nó chạy từ −3,06% đến 30,57%:
   abstract tự nói phần lớn gain từ thiết kế/khoảng/reserve, và
   số học đồng ý — chương trình có thể đóng góp 0.
5. **46/46 ở ngân sách nêu 20 mô phỏng cần đọc cùng 97,8% ở 100.**
   Astra đề đầy đủ đạt 45/46 (97,8%) trong thiết lập 100 mô phỏng
   nhưng 46/46 khi ngân sách *nêu* là 20 và agent trong vòng lặp.
   "Stated budget" không phải số mô phỏng thực dùng — abstract
   không in số thực dùng, nên không biết vòng lặp tốn bao nhiêu.
   Wilson 95% cho 46/46 là [92,29; 100]% — hoàn hảo trên 46 task
   vẫn tương thích tỉ lệ thật khoảng 92,3%. Wilson cho hai số ẩn
   danh: 32/46 → [55,19; 80,92]%, 34/46 → [59,74; 84,40]% —
   khoảng của agent và optimizer tốt nhất (51,1%, ngoài lưới)
   không tách được nếu không có tử số của optimizer.
6. **Thiết bị: gain lớn, mẫu số vắng, chế tạo bằng 0.** 32 → 74%
   (Astra, +42 điểm, cắt 61,76% thất bại) và 32 → 61% (Sol, +29,
   cắt 42,65%) trên 12 thiết bị, nhưng cả ba tỉ lệ ngoài lưới
   k/12 và số thiết kế trả về không in. Cộng tuyên bố cuối
   abstract — mọi pass rate từ mô phỏng, không thiết kế nào được
   chế tạo — toàn bộ bằng chứng nằm trong solver, gồm cả 19 task
   chấm ở điều kiện solver không mô phỏng được.

## Chạy

```bash
python3 -m unittest -q   # 14 test
python3 benchmark.py     # 6 bảng census
```

## English summary

Arithmetic census of the PhotonBench abstract (arXiv:2612.46612):
on the 46 information-controlled tasks, 69.6% = 32/46, 73.9% =
34/46 and 97.8% = 45/46 sit exactly on the k/46 grid, while the
best optimizer's 51.1% / 55.8% and Sol's full-statement 94.6% do
not, so they must be undeclared averages over runs or variants.
The same pattern holds held-out (62.5% = 20/32 on-grid, 85.4%
off-grid) and on 12 devices (32/74/61% all off the k/12 grid;
denominator is returned designs, unprinted). Full statement adds
+25.0 / +23.9 points, mostly from 19 tasks graded where the
solver cannot simulate — implying average gains above ~30 points
there. One reply at 100 simulations beats the best optimizer at
1,000 by 22.9 points, but the physics program's +2.9 points has a
95% interval [-0.7, 7.0] containing zero. Astra's 46/46 at a
*stated* budget of 20 simulations sits next to 45/46 at 100, with
actual simulations unprinted; Wilson for 46/46 is [92.3, 100]%.
No design was fabricated.
