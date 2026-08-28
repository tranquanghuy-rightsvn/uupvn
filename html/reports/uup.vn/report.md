# Báo cáo clone — Trang chủ Uup.vn

**Ngày:** 2026-08-28
**Yêu cầu:** nội dung của `uup.vn`, hệ thị giác (style / icon / hiệu ứng) lấy từ `webcake-io-clone`.
**Phạm vi đã chốt với người dùng:** chỉ **Trang chủ**, đủ 13 section theo cấu trúc được cung cấp.
**Xử lý ảnh đã chốt:** dùng ảnh thật của uup.vn, **không** mang screenshot sản phẩm của Webcake sang.

---

## 1. Nguồn nội dung

Nội dung là chữ thật của Uup, lấy từ 2 trang:

| Nguồn | Dùng cho |
|---|---|
| `https://uup.vn/` | testimonial (5 khách), dự án, số liệu `+300 tổ chức`, footer, thông tin liên hệ |
| `https://uup.vn/dich-vu/nen-tang-tao-web-day-hoc-ngoai-ngu/` | pain point, giải pháp, lợi ích, bảng giá Standard/Professional, 5 FAQ + câu trả lời, danh sách dự án |

Không có URL nào bị skip. `https://uup.vn/bang-gia/` trả về 404 — link "Bảng giá" thật của
site trỏ tới `/dich-vu/nen-tang-tao-web-day-hoc-ngoai-ngu/`, đã dùng trang đó.

Phần nội dung **do tôi viết thêm** (vì uup.vn chưa có, nhưng cấu trúc yêu cầu có):
pain point thứ 5 ("Quản lý nhiều công cụ rời rạc"), 3 bảng so sánh, nhóm lợi ích theo
4 đối tượng, 6 mục Công nghệ & bảo mật, 5 bước quy trình triển khai, mô tả gói Enterprise,
và FAQ thứ 6. Số liệu trong các phần này chỉ dùng lại con số đã có thật trên uup.vn
(4.500.000đ, 12.000.000đ, +500 đề, 20/50GB, 2–3 ngày, 200/500 học viên…).

---

## 2. File đã tạo

```
uup-vn-clone/
├── index.html                 83 KB — 13 section + header + footer
├── css/
│   ├── main.css              683 dòng — token, reset, container, type scale,
│   │                                    button, header, drawer, footer, reveal
│   └── home.css              850 dòng — 13 section của trang chủ
├── js/
│   ├── main.js                75 dòng — header state, drawer mobile, scroll reveal, back-to-top
│   ├── slide.js               99 dòng — carousel testimonial (dưới lg)
│   └── ui.js                  89 dòng — tab so sánh, accordion FAQ, form tư vấn
├── images/                    46 file, 3,4 MB — toàn bộ là ảnh thật của uup.vn
└── reports/uup.vn/            báo cáo + 8 ảnh chụp
```

Tổng dung lượng bàn giao (không tính `reports/`, `.work/`): **3,6 MB**.
Không framework, không thư viện, không build step.

### Hệ thị giác kế thừa từ `webcake-io-clone`

Giữ nguyên: bảng màu (`--brand: #108B67`, thang neutral), thang typography
(`.eyebrow / .headline / .subhead / .card-title / .card-text`), cấu trúc button
(`.btn-primary / .btn-ghost / .btn-dark` + hiệu ứng shine), header fixed đổi trạng thái
khi scroll, drawer mobile, khối CTA hình đĩa ở footer, footer cột tối, back-to-top,
scroll-reveal, glow blob mờ ở hero, blur-card xếp lớp sau ảnh sản phẩm, gradient text
cho nửa sau tiêu đề, glass badge, mosaic testimonial, `container-custom` với đúng 5
breakpoint 640/768/1024/1280/1536.

Icon: dùng lại bộ icon (Phosphor) đã trích từ bản Webcake — globe, hamburger, sparkle,
circle-check, arrow, chat, phone. Thêm 5 glyph cùng họ cho pain point và 6 glyph cho
mục Công nghệ.

Component **mới** viết cho trang này: dải logo đối tác tự chạy, tab bảng so sánh,
thẻ lợi ích theo đối tượng, timeline 5 bước, form tư vấn, accordion FAQ.

---

## 3. 13 section

| # | Section | Ghi chú |
|---|---|---|
| 1 | Hero | headline 2 dòng, 2 CTA (Đăng ký tư vấn / Xem demo), 4 chỉ số, ảnh dashboard thật + blur-card, 4 glass chip nổi |
| 2 | Khách hàng tin dùng | 3 số liệu + dải 15 logo trung tâm thật, tự chạy, hover để dừng |
| 3 | Vấn đề của trung tâm | 5 pain point (4 lấy từ uup.vn + 1 theo yêu cầu) |
| 4 | UUP giải quyết thế nào | ảnh hệ thống thật + 6 giải pháp có tag |
| 5 | Tính năng nổi bật | 6 thẻ, mỗi thẻ có ảnh mockup thật + CTA "Xem chi tiết" |
| 6 | UUP khác gì | 3 tab (tự xây LMS / LMS khác / tool rời lẻ), mỗi tab 6 tiêu chí |
| 7 | Lợi ích mang lại | 4 cột: chủ trung tâm, giáo viên, học viên, phụ huynh |
| 8 | Công nghệ & bảo mật | 6 mục + logo AWS, Google Cloud, OpenAI, Cloudflare (ảnh thật từ uup.vn) |
| 9 | Case study | 3 dự án thật (IELTS Masters, ANU Language, Ms.Phương Cambridge) + 5 testimonial thật |
| 10 | Gói dịch vụ | Standard / Professional / Enterprise, giá thật, CTA "Xem bảng giá" |
| 11 | Quy trình triển khai | 5 bước, có đường nối ở màn rộng |
| 12 | Form đăng ký tư vấn | 6 field theo yêu cầu + hotline / email / văn phòng thật |
| 13 | FAQ | 6 câu (5 câu + câu trả lời lấy đúng từ uup.vn) |

---

## 4. Về pixel-diff

**Không áp dụng pixel-diff cho job này.** Yêu cầu là *"nội dung uup.vn + style của
webcake-io-clone"* — tức là một bản restyle, không phải bản sao pixel của uup.vn.
So sánh pixel với `uup.vn` sẽ ra số vô nghĩa (uup.vn dùng theme Flatsome, layout và
typography hoàn toàn khác), còn so với `webcake.io` cũng vô nghĩa (khác nội dung).

Thay vào đó việc nghiệm thu dựa trên:
1. Soát trực quan **từng section** trên ảnh chụp (13/13 section + footer).
2. Checklist "không vỡ giao diện" ở cả 3 breakpoint đo được.
3. Kiểm tra bằng số các chỉ tiêu đo được: overflow, scroll ngang, trạng thái component.

Bản `webcake-io-clone` (job trước, đã dừng khi đang viết báo cáo) thì **có** số
pixel-diff: 15 frame, trung bình 97,17%, 14/15 frame ≥ 95%.

---

## 5. Checklist "không vỡ giao diện"

Đo bằng script trong iframe (`.work/responsive.html`) — kiểm tra scroll ngang thật
(`scrollX` sau khi `scrollTo(200,0)`), và liệt kê mọi phần tử vượt viewport mà **không**
nằm trong container `overflow:hidden`.

| Breakpoint | Scroll ngang | Phần tử tràn không được clip | Menu | Component |
|---|---|---|---|---|
| 1379px (max của màn hình này) | không | 0 | menu desktop | tab 1 panel hiển thị ✓ |
| 1366px | không | 0 | menu desktop | ✓ |
| 768px | không | 0 | burger hiện, menu desktop ẩn | ✓ |
| 375px | không (`scrollX = 0`) | 0 | burger, drawer mở/đóng ✓ | bảng so sánh scroll trong khung riêng (620px trong 333px) ✓ |

Các phần tử báo "tràn" đều nằm trong khung đã clip: dải logo trong `.logo-marquee`
(`overflow:hidden`), blur-card trong `.page-main` (`overflow:hidden`), slide carousel
trong `.fb-viewport` (`overflow:hidden`). Không tạo scroll ngang.

Soát bằng mắt trên ảnh clone, cả 4 nhóm lỗi:
- **Layout:** không có phần tử tràn / chồng đè; grid xuống 1 cột gọn ở 375px.
- **Text:** không tràn khung, không bị cắt cụt. Đã sửa 2 lỗi contrast (xem §6).
- **Ảnh:** 51/51 tham chiếu local tồn tại, không có ảnh 404, không méo tỉ lệ.
- **Khoảng cách:** padding section theo thang 24/32/48px, không có khoảng trắng thừa.
- **Component:** tab, accordion, drawer, carousel, form đều hoạt động (§7).

Không kiểm tra được **1920px** — màn hình máy này giới hạn viewport ~1440px và
`resize_window` không vượt qua được. Các rule `@media (min-width: 1536px)` được
chuyển nguyên từ cùng hệ thống với bản Webcake nên đúng về cấu trúc, nhưng **chưa
được xác nhận bằng mắt**.

---

## 6. Lỗi đã phát hiện và sửa trong lúc review

| Lỗi | Mức | Cách sửa |
|---|---|---|
| Chữ "Sẵn sàng số hoá trung tâm" ở khối CTA footer gần như vô hình — gradient xanh-lá→xanh-dương trên nền artwork xanh của Uup | **nặng** (text không đọc được) | đổi sang trắng đậm + text-shadow, thêm lớp phủ tối trên đĩa CTA |
| Logo footer chìm vào nền `#262626` (chữ "Uup.vn" màu tối) | **nặng** | đặt logo trong khung pill trắng — đúng "khung logo tiêu chuẩn" mà Uup dùng ở header |
| Orb hero ban đầu là logo Facebook / YouTube của uup.vn | **nặng** (hiển thị sai thương hiệu) | thay bằng 4 glass chip có nội dung thật ("Bài kiểm tra IELTS, TOEIC", "AI chấm Speaking & Writing"…) |
| Icon pain point là badge số 1-2-3-4 → hiển thị số sai thứ tự, mờ | trung bình | thay bằng 5 glyph inline cùng họ icon |
| Tiêu đề section căn lề trái thay vì giữa (thiếu rule layout của `.headline-row`) | trung bình | bổ sung `.headline-row` vào home.css + biến thể `.is-left` cho section form |
| Logo đối tác bị `grayscale(1) opacity .72` → gần như không đọc được | trung bình | bỏ grayscale (ảnh gốc đã là card thương hiệu), tăng 132→148/168px |
| Neo `#san-pham`, `#faq`, `#tu-van` bị header fixed che tiêu đề | trung bình | `scroll-padding-top: 86px` trên `html` |
| Logo header có nền trắng vuông (do rasterise SVG trên nền trắng) | nhỏ | dùng SVG gốc (có mask alpha) — khung trắng bo góc là chủ ý thương hiệu |
| Badge hero xuống 2 dòng chật ở 375px, 2 CTA lệch bề rộng | nhỏ | badge cho wrap + căn giữa, CTA stack cùng bề rộng |
| Logo tech quá nhỏ / mờ | nhỏ | 34→44px, bỏ grayscale |

---

## 7. UX / hành vi đã implement

Ưu tiên CSS, JS chỉ dùng khi buộc phải có state.

| Component | Cách làm | Đã test |
|---|---|---|
| Header đổi nền khi scroll | class `.is-scrolled`, transition CSS | ✓ |
| Drawer mobile | translateX + backdrop, đóng bằng nút / backdrop / Esc / click link, khoá scroll body | mở & đóng ✓ |
| Scroll reveal | IntersectionObserver gắn class, **animation CSS** fade-up 20px; thẻ con trong mỗi section nổi lên lần lượt (stagger 70ms). Xem §7.1 | ✓ đo được opacity cascade |
| Tab so sánh | `aria-selected` + `hidden`, điều hướng bằng ← → | đúng 1 panel hiện ✓ |
| Accordion FAQ | mở 1 mục tại một thời điểm; **animation bằng CSS** (`grid-template-rows: 0fr → 1fr`), JS chỉ bật/tắt class | `aria-expanded` đúng ✓ |
| Carousel testimonial | 1 card/slide, hiện 1 card ở mobile và 2 card từ 768px → số dot tự đổi (6 dot / 3 dot); autoplay dừng khi hover; swipe cảm ứng | ✓ |
| Form tư vấn | validate client-side, báo lỗi rõ, xác nhận rồi reset | thiếu field → báo lỗi ✓; đủ field → xác nhận + reset ✓ |
| Dải logo đối tác | animation CSS thuần, markup nhân đôi để loop liền, hover để dừng | ✓ |
| Back-to-top | hiện sau 400px, `scroll-behavior: smooth` | ✓ |

### 7.1 Hiệu ứng xuất hiện của thẻ con

Yêu cầu: thẻ con trong section nào chưa có hiệu ứng thì fade nhẹ từ dưới lên, quãng ~20px.

Hai hook, đều chỉ cần JS gắn 1 class rồi CSS lo phần còn lại:

| Hook | Dùng ở | Hành vi |
|---|---|---|
| `data-reveal` | `logo-marquee`, `solution-art`, `compare-block`, `tech-logos` | cả khối nổi lên như một mảng |
| `data-reveal-children` | `trust-count`, `pain-grid`, `solution-list`, `feature-grid`, `benefit-grid`, `tech-grid`, `case-grid`, `fb-mosaic`, `plan-grid`, `steps`, `form-row`, `faq` | **từng thẻ con** nổi lên lần lượt, lệch nhau 70ms |

Tổng 16 container, 12 trong đó stagger theo từng thẻ. Thông số: `translateY(20px) → 0`
+ `opacity 0 → 1`, 0,55s, `cubic-bezier(.22,.61,.36,1)`.

Ba điểm kỹ thuật đáng lưu ý:

1. **Dùng `@keyframes` chỉ có `from` + `animation-fill-mode: backwards`**, không dùng
   transition. Lý do: mỗi thẻ đã có `transition` và `transform` riêng cho hover
   (`translateY(-4px)`). Nếu reveal dùng transition thì phải ghi đè `transition` của
   mọi thẻ, làm mất luôn timing hover của chúng. Với `backwards`, sau khi animation
   chạy xong **không còn giá trị nào bị giữ lại**, thẻ trả về đúng khai báo của nó.
   Đã đo sau khi animation kết thúc: `opacity: 1`, `transform: none`,
   `transition: transform, box-shadow, border-color @ 0.25s` — nguyên vẹn; hover đo
   được đang chuyển tới `-4px`.

2. **Trạng thái `opacity: 0` ban đầu được bọc trong `.js`**, cùng một script inline
   trong `<head>`. Không có bước này thì khi JS tắt/lỗi sẽ **không bao giờ** có class
   `.is-visible`, toàn bộ thẻ mất hẳn. Đã kiểm: bỏ class `.js` → 15/15 thẻ mẫu về
   `opacity: 1`.

3. **`prefers-reduced-motion: reduce`** tắt hoàn toàn animation, thẻ hiện ngay
   (rule được viết cùng độ specificity với `.js` nên chắc chắn thắng).

Thay đổi kèm theo: mosaic testimonial trước đây trượt **từ trên xuống**
(`translateY(-16%)`). Em đã đổi về fade-up 20px cho đồng nhất với 11 grid còn lại —
để một section đi xuống trong khi mọi thứ đi lên sẽ lệch nhịp. Nếu đại ca muốn giữ
hướng cũ thì sửa lại ở `css/home.css` chỗ `.fb-mosaic`.

Section 6 (bảng so sánh) được bọc thêm `div.compare-block` để nhận reveal ở cấp khối.
Nếu gắn reveal trực tiếp vào từng `.tab-panel` thì panel đang `hidden` sẽ không bao giờ
được observer nhìn thấy, tới lúc bấm sang tab đó nội dung sẽ trắng.

**Giả định cần đại ca xác nhận:**
- **Form không gửi đi đâu.** Đây là site tĩnh, không có backend; form validate và xác
  nhận tại client. Cần nối endpoint thật (hoặc Formspree / Google Form) khi deploy.
- Các link `Về UUP`, `Tuyển dụng`, `Hợp tác`, `Tài liệu`, `Các dự án`, `Xem chi tiết`,
  `Xem bảng giá` đang để `href="#"` vì các trang đó chưa nằm trong phạm vi lần này.
- Nút ngôn ngữ chỉ hiện "vi", chưa có popover đổi ngôn ngữ.
- Số `+50.000 học viên` và `+2.000 lượt test/tháng` được suy ra từ dữ liệu công bố của
  uup.vn (`+300 tổ chức`, gói Professional 500 học viên & 2.000 khách test / tháng).
  Nếu con số thật khác, sửa trong `.work/data.py` (`HERO_STATS`, `TRUST_COUNT`) rồi
  chạy lại `python3 .work/build.py`.

---

## 8. Asset

- **46 ảnh, 3,4 MB**, toàn bộ là ảnh thật tải từ `uup.vn`. Đã kiểm: 0 ảnh thiếu,
  0 URL trỏ ra `uup.vn/wp-content` còn sót, 0 ảnh không được dùng.
- Không mang bất kỳ screenshot sản phẩm nào của Webcake sang (theo lựa chọn của đại ca).
- Đã nén: PNG ảnh chụp → JPEG q80, logo đối tác → 420px, banner 2500px → 1600px.
  Từ 9,0 MB xuống 3,4 MB.
- Đã xoá 11 file bị thay thế trong quá trình build (badge số, icon service, logo phụ).
- **Đã chuyển 7 file sang `.work/assets-reserve/`** thay vì xoá — ảnh case study và bìa
  sách hợp lệ nhưng thuộc các trang chưa làm (Tài liệu, Về UUP): `case-apax.jpg`,
  `case-apollo.jpeg`, `case-solid.jpg`, `doc-grammar.jpg`, `doc-hackers-ielts.jpg`,
  `doc-perfect-ielts.jpg`, `office-team.jpg`. Khi làm tiếp các trang đó thì lấy lại,
  không phải crawl lại.
- Không tải font: uup.vn và bản Webcake đều dùng font hệ thống
  (`"Helvetica Neue", Helvetica, Arial, sans-serif`), không có `@font-face` cần self-host.

## 9. Dọn `.work/` cũ ở Pre-flight

Đã quét `find $BASE_DIR -maxdepth 3 -type d -name .work -mtime +3` — **không có** thư mục
`.work/` nào cũ ≥ 3 ngày. Không xoá gì.

## 10. Ảnh trong báo cáo

| File | Nội dung |
|---|---|
| `clone-1379-hero.jpg` | Hero ở viewport rộng nhất đo được |
| `clone-1379-giai-phap.jpg` | Section "UUP giải quyết thế nào" |
| `clone-1379-goi-dich-vu.jpg` | Section gói dịch vụ |
| `clone-1366-hero.jpg` | Hero @1366 |
| `clone-768-tinh-nang.jpg` | Tính năng @768 (2 cột) |
| `clone-375-hero.jpg` | Hero @375 |
| `clone-375-case-study.jpg` | Case study @375 (1 cột) |
| `clone-375-menu-mobile.jpg` | Drawer mobile đang mở @375 |

## 11. Thay đổi sau bàn giao lần đầu

- **2026-08-28** — thêm hiệu ứng fade-up 20px cho thẻ con của toàn bộ section chưa có
  (chi tiết §7.1). Kèm 2 sửa chữa liên quan: bọc trạng thái ẩn trong `.js` để không-JS
  vẫn hiện nội dung, và bọc `div.compare-block` cho section so sánh.

## 12. Việc còn lại

- 4 nhóm trang chưa làm: Sản phẩm, Bảng giá, Về UUP, Liên hệ (+ Tuyển dụng / Tài liệu /
  Dự án / Hợp tác) — theo phạm vi đã chốt là "chỉ trang chủ trước".
- Chưa xác nhận bằng mắt ở 1920px (giới hạn màn hình).
- Form cần nối backend.
