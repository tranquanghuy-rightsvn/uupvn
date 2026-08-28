# -*- coding: utf-8 -*-
"""Assembles index.html from the template: inlines the extracted SVGs and
expands the testimonial data into both the desktop mosaic and the carousel."""
import os, re, html

WORK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(WORK), 'index.html')

FEEDBACK = [
    ("Webcake giúp mình tạo Storefront nhanh chóng mà không cần biết lập trình. Chỉ cần kéo thả, Storefront đã hoạt động ngay mà không cần cài đặt phức tạp. Giao diện trực quan, dễ dàng tùy chỉnh theo ý muốn. Điều mình thích nhất là có cả kéo thả Landing Page siêu nhanh. Không cần đợi cập nhật hay lập trình lại, mọi thứ có thể chỉnh sửa và chạy ngay lập tức. Tất cả công cụ bạn cần để quản trị Storefront hay Landing Page đều có ở Webcake!", "Mr. Toản", "CEO Ilaby", "avatar-toan"),
    ("Kết quả thực sự ấn tượng! Sử dụng Landing Page để khách hàng đặt đơn, tỷ lệ chuyển đổi trên trình quảng cáo của tôi tăng lên rõ rệt, kết quả đo lường cũng rất chuẩn, đặc biệt là đo lường quảng cáo qua đơn hàng chốt thành công giúp tôi tối ưu quảng cáo chính xác.", "Mr. Huy", "Founder Lytrendy", "avatar-huy"),
    ("Một nền tảng đầy đủ tính năng lại còn miễn phí. Team marketing của mình chủ yếu chạy quảng cáo bằng Landing Page, Webcake cung cấp miễn phí phần thiết kế Landing Page mà không bị giới hạn tính năng. Từ thiết kế nhanh, chèn video, hình ảnh, đến quản lý dữ liệu, mọi thứ đều có sẵn và dễ sử dụng.", "Ms. Linh", "Founder SHE", "avatar-linh"),
    ("Việc chỉnh sửa nội dung hay bảo trì website cực kỳ trực quan. Trước đây, mình phải nhờ kỹ thuật hỗ trợ, nhưng giờ có thể tự làm mọi thứ trong vài phút. Nếu cần một công cụ đơn giản mà hiệu quả, Webcake chắc chắn là lựa chọn phù hợp!", "Mr. Tuấn", "Phong Cách Sài Gòn", "avatar-tuan"),
    ("Mình đang dùng Pancake để quản lý đơn hàng, và Webcake đồng bộ cực kỳ tốt với hệ thống này. Sau khi khách đặt hàng, mọi thông tin đều tự động cập nhật, giúp mình theo dõi đơn dễ dàng. Không cần nhập tay, không lo sai sót, cực kỳ tiện lợi. Mọi thay đổi trên website cũng được đồng bộ ngay, giúp quá trình bán hàng trơn tru hơn. Ai đang dùng Pancake mà cần thiết kế website, chắc chắn nên thử Webcake!", "Ms. Thu", "Manager MWC", "avatar-thu"),
    ("Webcake không chỉ giúp tạo website dễ dàng mà còn hỗ trợ Affiliate Marketing rất tốt. Mình có thể thiết lập hệ thống cộng tác viên ngay trên website, theo dõi đơn hàng và hoa hồng tự động. Không cần phải tính toán thủ công hay quản lý riêng lẻ, tất cả đều có sẵn trên hệ thống. Điều này giúp mình mở rộng kinh doanh nhanh hơn mà vẫn quản lý dễ dàng. Nếu bạn muốn triển khai tiếp thị liên kết, Webcake là một lựa chọn đáng cân nhắc!", "Mr. Mạnh", "Founder Cheap Store", "avatar-manh"),
]
# opening/closing quote glyphs as used on the original page
QUOTES = [('“', '“'), ('“', '”'), ('“', '“'),
          ('“', '”'), ('“', '”'), ('“', '“')]


def card(idx, extra_cls=''):
    quote, name, store, avatar = FEEDBACK[idx]
    op, cl = QUOTES[idx]
    cls = ('fb-card ' + extra_cls).strip()
    return (
        '<div class="%s">\n'
        '            <div class="fb-card-inner">\n'
        '              <div class="fb-quote">%s%s%s</div>\n'
        '              <div class="fb-who">\n'
        '                <img src="images/%s.webp" alt="%s" width="54" height="54" loading="lazy">\n'
        '                <div>\n'
        '                  <div class="fb-name">%s</div>\n'
        '                  <div class="fb-store">%s</div>\n'
        '                </div>\n'
        '              </div>\n'
        '            </div>\n'
        '          </div>'
    ) % (cls, op, html.escape(quote), cl, avatar, html.escape(name), html.escape(name), html.escape(store))


def build_mosaic():
    return '\n          '.join(card(i, 'fb-%d' % i) for i in range(6))


def build_slides():
    """One card per slide; the track shows one or two of them depending on the
    breakpoint, which reproduces both carousel variants on the original."""
    out = []
    for i in range(6):
        out.append(
            '<div class="fb-slide">\n'
            '              %s\n'
            '            </div>' % card(i)
        )
    return '\n            '.join(out)


tpl = open(os.path.join(WORK, 'index.tpl.html'), encoding='utf-8').read()
tpl = tpl.replace('{{FB_MOSAIC}}', build_mosaic())
tpl = tpl.replace('{{FB_SLIDES}}', build_slides())


def svg(n):
    path = os.path.join(WORK, 'svg', '%s.svg' % n)
    s = open(path, encoding='utf-8').read().strip()
    # drop the redundant xmlns spam and per-svg class hooks; sizing is CSS-driven
    s = s.replace(' xmlns="http://www.w3.org/2000/svg"', '')
    s = re.sub(r'\sclass="[^"]*"', '', s, count=1)
    s = re.sub(r'\s+', ' ', s)
    return '<svg xmlns="http://www.w3.org/2000/svg"' + s[4:]


tpl = re.sub(r'\{\{SVG:(\d\d)\}\}', lambda m: svg(m.group(1)), tpl)

left = re.findall(r'\{\{[A-Z_:0-9]+\}\}', tpl)
assert not left, 'unresolved placeholders: %s' % set(left)

open(OUT, 'w', encoding='utf-8').write(tpl)
print('wrote %s (%d bytes)' % (OUT, len(tpl.encode('utf-8'))))
