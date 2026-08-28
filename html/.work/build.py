# -*- coding: utf-8 -*-
"""Assembles index.html for the Uup.vn homepage."""
import os, re, sys, html

WORK = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(WORK)
sys.path.insert(0, WORK)
import data as D

def svg(n, cls=''):
    s = open(os.path.join(WORK, 'svg', '%s.svg' % n), encoding='utf-8').read().strip()
    s = re.sub(r'\s+', ' ', s)
    s = re.sub(r'\sclass="[^"]*"', '', s, count=1)
    if cls:
        s = s.replace('<svg', '<svg class="%s"' % cls, 1)
    return s

E = html.escape
ARROW = svg('31')
CHECK_IMG = '<img src="images/icon-check.png" alt="" width="17" height="17">'

# ---------------------------------------------------------------- header/footer
def header():
    items = '\n        '.join(
        '<a href="%s"><span>%s</span></a>' % (h, E(t)) for t, h in D.NAV)
    return f'''<header class="site-header" id="site-header">
  <div class="container-custom">
    <div class="header-inner">
      <a href="index.html" class="header-logo" aria-label="Uup.vn - trang chủ">
        <img src="images/logo-uup.svg" alt="Uup.vn" width="141" height="55">
      </a>

      <nav class="header-menu">
        {items}
      </nav>

      <div class="header-action">
        <button class="lang-btn" type="button">
          {svg('02')}
          <span>vi</span>
        </button>
        <div class="header-cta">
          <a class="btn btn-primary" href="#tu-van">Đăng ký tư vấn</a>
        </div>
      </div>

      <button class="header-burger" id="burger" type="button" aria-label="Mở menu" aria-expanded="false">{svg('03')}</button>
    </div>
  </div>
</header>

<div class="drawer-backdrop" id="drawer-backdrop" hidden></div>
<aside class="drawer" id="drawer" aria-label="Menu">
  <div class="drawer-head">
    <a href="index.html" class="header-logo" aria-label="Uup.vn">
      <img src="images/logo-uup.svg" alt="Uup.vn" width="141" height="55">
    </a>
    <button class="drawer-close" id="drawer-close" type="button" aria-label="Đóng menu">
      <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor"><path d="M205.66,194.34a8,8,0,0,1-11.32,11.32L128,139.31,61.66,205.66a8,8,0,0,1-11.32-11.32L116.69,128,50.34,61.66A8,8,0,0,1,61.66,50.34L128,116.69l66.34-66.35a8,8,0,0,1,11.32,11.32L139.31,128Z"></path></svg>
    </button>
  </div>
  <nav class="drawer-nav">
    {chr(10).join('    <a href="%s">%s</a>' % (h, E(t)) for t, h in D.NAV)}
  </nav>
  <div class="drawer-cta">
    <a class="btn btn-primary" href="#tu-van">Đăng ký tư vấn</a>
  </div>
</aside>'''

def footer():
    cols = []
    for title, links in D.FOOTER_LINKS:
        li = '\n'.join('                <li><a href="%s">%s</a></li>' % (h, E(t)) for t, h in links)
        cols.append(f'''            <div>
              <h3>{E(title)}</h3>
              <ul>
{li}
              </ul>
            </div>''')
    cols = '\n'.join(cols)
    c = D.CONTACT
    return f'''<footer>
  <section>
    <div class="footer-cta">
      <div class="container-dashboard">
        <div class="footer-cta-inner">
          <div class="footer-disc">
            <div class="footer-title">Sẵn sàng số hoá trung tâm</div>
            <div class="footer-desc">Để lại thông tin, Uup dựng web demo theo thương hiệu của bạn trong 2 – 3 ngày.</div>
            <div class="footer-actions">
              <a class="contact-btn" href="tel:{c['phone'].replace(' ', '')}">
                {svg('33')}
                <span>{E(c['phone'])}</span>
              </a>
              <a class="trial-btn" href="#tu-van">
                <div>
                  <span>Đăng ký tư vấn</span>
                  {svg('34')}
                </div>
              </a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section>
    <div class="footer-main">
      <div class="container-dashboard">
        <div class="footer-cols">
          <div>
            <a href="index.html" class="footer-brand" aria-label="Uup.vn">
              <img src="images/logo-uup-light.svg" alt="Uup.vn" width="141" height="55">
            </a>
            <p class="footer-tagline">Uup cung cấp giải pháp chuyển đổi số cho các trung tâm tiếng Anh và tổ chức
              giáo dục, giúp gia tăng chất lượng đào tạo và giảm thời gian, chi phí dạy học, quản lý đào tạo.</p>
            <div class="footer-contacts">
              <div class="footer-contact">
                <img src="images/icon-location.svg" alt="" width="24" height="24">
                <div>
                  <div class="footer-contact-label">Địa chỉ</div>
                  <div class="footer-contact-value">{E(c['address'])}</div>
                </div>
              </div>
              <div class="footer-contact">
                <img src="images/icon-mail.svg" alt="" width="24" height="24">
                <div>
                  <div class="footer-contact-label">Email</div>
                  <div class="footer-contact-value"><a href="mailto:{c['email']}">{E(c['email'])}</a></div>
                </div>
              </div>
              <div class="footer-contact">
                <img src="images/icon-phone.svg" alt="" width="24" height="24">
                <div>
                  <div class="footer-contact-label">Hotline</div>
                  <div class="footer-contact-value"><a href="tel:{c['phone'].replace(' ', '')}">{E(c['phone'])}</a></div>
                </div>
              </div>
            </div>
          </div>

          <div class="footer-links">
{cols}
          </div>
        </div>

        <div class="footer-rule"></div>

        <div class="footer-bottom">
          <div class="footer-copy">© 2026 Uup.vn. All Rights Reserved.</div>
          <div class="footer-social">
            <a href="#" aria-label="Facebook"><img src="images/icon-facebook.svg" alt="" width="24" height="24"></a>
            <a href="#" aria-label="YouTube"><img src="images/icon-youtube.svg" alt="" width="24" height="24"></a>
            <a href="#" aria-label="TikTok"><img src="images/icon-tiktok.svg" alt="" width="24" height="24"></a>
          </div>
        </div>
      </div>
    </div>
  </section>
</footer>'''

# ---------------------------------------------------------------- sections
def sec_hero():
    stats = '\n'.join(
        '          <div class="hero-stat"><b>%s</b><span>%s</span></div>' % (E(a), E(b))
        for a, b in D.HERO_STATS)
    CHIPS = [
        ('images/icon-pain-1.png', 'Web riêng của trung tâm'),
        ('svg:10', 'Bài kiểm tra IELTS, TOEIC'),
        ('svg:04', 'AI chấm Speaking &amp; Writing'),
        ('svg:33', 'Support từ A đến Z'),
    ]
    chips = []
    for i, (icon, label) in enumerate(CHIPS, 1):
        glyph = (svg(icon[4:]) if icon.startswith('svg:')
                 else '<img src="%s" alt="" width="22" height="22">' % icon)
        chips.append('    <div class="hero-chip hero-chip-%d" aria-hidden="true">%s<span>%s</span></div>'
                     % (i, glyph, label))
    orbs = '\n'.join(chips)
    return f'''  <section class="hero" id="hero">
    <div class="hero-wash"></div>
{orbs}
    <div class="hero-glow" aria-hidden="true">
      <span class="glow-a"></span>
      <span class="glow-b"></span>
    </div>

    <div class="container-custom">
      <div class="hero-inner">
        <div class="hero-badge">
          <span>Nền tảng AI LMS cho trung tâm ngoại ngữ</span>
          <strong>+300 trung tâm</strong>
        </div>

        <div class="hero-heading">
          <h1>Web dạy &amp; kiểm tra tiếng Anh</h1>
          <h1 class="wipe">của riêng trung tâm bạn</h1>
          <div class="hero-sub">
            Tạo web kiểm tra, giao bài tập và chấm bài tự động chỉ trong 24h. Trung tâm sở hữu website riêng theo
            tên miền và thương hiệu của mình, AI chấm Speaking – Writing thay giáo viên, báo cáo học tập cập nhật
            theo thời gian thực.
          </div>
        </div>

        <div class="hero-cta">
          <a class="btn-dark btn-shine" href="#tu-van"><div>Đăng ký tư vấn</div></a>
          <a class="btn btn-ghost btn-lg" href="#san-pham">Xem demo sản phẩm</a>
        </div>

        <div class="hero-stats">
{stats}
        </div>
      </div>

      <div class="hero-shot-wrap">
        <div class="hero-shot">
          <img src="images/hero-dashboard.png" alt="Website học tập trực tuyến do Uup triển khai" width="1080" height="905">

          <div class="blur-stack left" aria-hidden="true">
            <div class="blur-card tier-1" style="--time:.2s;--delay:.6s;--ty:-50%"></div>
            <div class="blur-card tier-2" style="--time:.3s;--delay:.3s;--ty:-50%"></div>
            <div class="blur-card" style="--time:.3s"></div>
          </div>
          <div class="blur-stack right" aria-hidden="true">
            <div class="blur-card tier-1" style="--time:.2s;--delay:.6s;--ty:-50%"></div>
            <div class="blur-card tier-2" style="--time:.3s;--delay:.3s;--ty:-50%"></div>
            <div class="blur-card" style="--time:.3s"></div>
          </div>
        </div>
      </div>
    </div>
  </section>'''

def sec_trust():
    counts = '\n'.join('          <div><b>%s</b><span>%s</span></div>' % (E(a), E(b)) for a, b in D.TRUST_COUNT)
    logos = [f for f in sorted(os.listdir(os.path.join(ROOT, 'images'))) if f.startswith('partner-')]
    strip = '\n'.join(
        '            <img src="images/%s" alt="Trung tâm sử dụng Uup" width="132" height="160" loading="lazy">' % f
        for f in logos)
    return f'''  <section>
    <div class="bg-white section-pad">
      <div class="container-custom">
        <p class="eyebrow" style="text-align:center">Khách hàng tin dùng</p>
        <h2 class="headline-row" style="--hl-mb:20px">
          <span class="headline">+300 tổ chức giáo dục&nbsp;</span>
          <span class="headline grad-text" style="--g-from:-150%;--g-to:200%">đang dùng Uup</span>
        </h2>

        <div class="trust-count" data-reveal-children>
{counts}
        </div>

        <div class="logo-marquee" data-reveal aria-label="Các trung tâm đang sử dụng Uup">
          <div class="logo-track">
{strip}
{strip}
          </div>
        </div>
      </div>
    </div>
  </section>'''

def sec_pain():
    cards = '\n'.join(f'''          <article class="pain-card">
            <div class="pain-icon">{D.PAIN_ICONS[i]}</div>
            <h3>{E(t)}</h3>
            <p>{E(d)}</p>
          </article>''' for i, t, d in D.PAINS)
    return f'''  <section>
    <div class="bg-soft section-pad">
      <div class="container-custom">
        <p class="eyebrow" style="text-align:center">Vấn đề thường gặp</p>
        <h2 class="headline-row" style="--hl-mb:10.5px">
          <span class="headline">Trung tâm Anh ngữ đang&nbsp;</span>
          <span class="headline grad-text" style="--g-from:-150%;--g-to:260%">mắc ở đâu?</span>
        </h2>
        <div class="subhead" style="text-align:center">Năm điểm nghẽn khiến trung tâm mất thời gian và khó mở rộng</div>

        <div class="pain-grid" data-reveal-children>
{cards}
        </div>
      </div>
    </div>
  </section>'''

def sec_solution():
    items = '\n'.join(f'''            <article class="solution-item">
              <span class="tag">{E(tag)}</span>
              <h3>{E(t)}</h3>
              <p>{E(d)}</p>
            </article>''' for tag, t, d in D.SOLUTIONS)
    return f'''  <section id="san-pham">
    <div class="bg-mint section-pad">
      <div class="container-custom">
        <div class="eyebrow-row">
          {svg('04', 'spark-icon')}
          <p class="eyebrow">Giải pháp của Uup</p>
        </div>
        <h2 class="headline-row" style="--hl-mb:20px">
          <span class="headline">Một hệ thống&nbsp;</span>
          <span class="headline grad-text" style="--g-angle:91deg;--g-from:-45.66%;--g-to-color:var(--grad-teal);--g-to:78.15%">thay cho sáu công cụ</span>
        </h2>

        <div class="solution-row">
          <div class="solution-art" data-reveal>
            <img src="images/solution-diagram.png" alt="Hệ thống LMS của Uup trên máy tính" width="940" height="646" loading="lazy">
          </div>
          <div class="solution-list" data-reveal-children>
{items}
          </div>
        </div>
      </div>
    </div>
  </section>'''

def sec_features():
    cards = '\n'.join(f'''          <article class="feature-card">
            <div class="feature-media">
              <img src="images/{img}" alt="{E(t)}" width="940" height="788" loading="lazy">
            </div>
            <h3>{E(t)}</h3>
            <p>{E(d)}</p>
            <a class="feature-link" href="#tu-van">Xem chi tiết {ARROW}</a>
          </article>''' for img, t, d in D.FEATURES)
    return f'''  <section>
    <div class="bg-white section-pad">
      <div class="container-custom">
        <p class="eyebrow" style="text-align:center">Tính năng nổi bật</p>
        <h2 class="headline-row" style="--hl-mb:10.5px">
          <span class="headline">Đủ cho cả&nbsp;</span>
          <span class="headline grad-text" style="--g-from:-200%;--g-to:200%">dạy, học và quản lý</span>
        </h2>
        <div class="subhead" style="text-align:center">Sáu tính năng được các trung tâm dùng nhiều nhất</div>

        <div class="feature-grid" data-reveal-children>
{cards}
        </div>
      </div>
    </div>
  </section>'''

def sec_compare():
    def mark(kind, text):
        icon = ('<svg viewBox="0 0 256 256" fill="currentColor"><path d="M173.66,98.34a8,8,0,0,1,0,11.32l-56,56a8,8,0,0,1-11.32,0l-24-24a8,8,0,0,1,11.32-11.32L112,148.69l50.34-50.35A8,8,0,0,1,173.66,98.34ZM232,128A104,104,0,1,1,128,24,104.11,104.11,0,0,1,232,128Zm-16,0a88,88,0,1,0-88,88A88.1,88.1,0,0,0,216,128Z"/></svg>'
                if kind == 'yes' else
                '<svg viewBox="0 0 256 256" fill="currentColor"><path d="M165.66,101.66,139.31,128l26.35,26.34a8,8,0,0,1-11.32,11.32L128,139.31l-26.34,26.35a8,8,0,0,1-11.32-11.32L116.69,128,90.34,101.66a8,8,0,0,1,11.32-11.32L128,116.69l26.34-26.35a8,8,0,0,1,11.32,11.32ZM232,128A104,104,0,1,1,128,24,104.11,104.11,0,0,1,232,128Zm-16,0a88,88,0,1,0-88,88A88.1,88.1,0,0,0,216,128Z"/></svg>')
        return f'<span class="mark {kind}">{icon}<span>{E(text)}</span></span>'

    btns, panels = [], []
    for i, tab in enumerate(D.COMPARE):
        sel = 'true' if i == 0 else 'false'
        btns.append(f'          <button class="tab-btn" type="button" role="tab" aria-selected="{sel}" '
                    f'aria-controls="panel-{tab["id"]}" id="tab-{tab["id"]}">{E(tab["label"])}</button>')
        head = ''.join('<th>%s</th>' % E(c) for c in tab['cols'])
        rows = '\n'.join(
            f'                <tr><th scope="row">{E(crit)}</th>'
            f'<td>{mark(*other)}</td>'
            f'<td class="win">{mark(*uup)}</td></tr>'
            for crit, other, uup in tab['rows'])
        hidden = '' if i == 0 else ' hidden'
        panels.append(f'''        <div class="tab-panel" id="panel-{tab["id"]}" role="tabpanel" aria-labelledby="tab-{tab["id"]}"{hidden}>
          <div class="compare-wrap">
            <table class="compare">
              <thead><tr>{head}</tr></thead>
              <tbody>
{rows}
              </tbody>
            </table>
          </div>
        </div>''')
    return f'''  <section>
    <div class="bg-soft section-pad">
      <div class="container-custom">
        <p class="eyebrow" style="text-align:center">So sánh</p>
        <h2 class="headline-row" style="--hl-mb:10.5px">
          <span class="headline">Uup khác gì&nbsp;</span>
          <span class="headline grad-text" style="--g-from:-200%;--g-to:200%">các cách làm khác?</span>
        </h2>
        <div class="subhead" style="text-align:center">Chọn cách làm bạn đang cân nhắc để xem so sánh trực tiếp</div>

        <div class="compare-block" data-reveal>
          <div class="tabs" role="tablist" aria-label="Nhóm so sánh" id="compare-tabs">
{chr(10).join(btns)}
          </div>
{chr(10).join(panels)}
        </div>
      </div>
    </div>
  </section>'''

def sec_benefits():
    cards = []
    for i, (name, items) in enumerate(D.BENEFITS, 1):
        li = '\n'.join('              <li>%s<span>%s</span></li>' % (CHECK_IMG, E(x)) for x in items)
        cards.append(f'''          <article class="benefit-card">
            <div class="benefit-num">{i}</div>
            <h3>{E(name)}</h3>
            <ul>
{li}
            </ul>
          </article>''')
    return f'''  <section>
    <div class="bg-white section-pad">
      <div class="container-custom">
        <p class="eyebrow" style="text-align:center">Lợi ích mang lại</p>
        <h2 class="headline-row" style="--hl-mb:10.5px">
          <span class="headline">Giá trị cho&nbsp;</span>
          <span class="headline grad-text" style="--g-from:-150%;--g-to:200%">từng người dùng</span>
        </h2>
        <div class="subhead" style="text-align:center">Từ chủ trung tâm, giáo viên đến học viên và phụ huynh</div>

        <div class="benefit-grid" data-reveal-children>
{chr(10).join(cards)}
        </div>
      </div>
    </div>
  </section>'''

TECH_ICONS = {
 'ai': '<svg viewBox="0 0 256 256" fill="currentColor"><path d="M200,48H136V16a8,8,0,0,0-16,0V48H56A32,32,0,0,0,24,80V192a32,32,0,0,0,32,32H200a32,32,0,0,0,32-32V80A32,32,0,0,0,200,48Zm16,144a16,16,0,0,1-16,16H56a16,16,0,0,1-16-16V80A16,16,0,0,1,56,64H200a16,16,0,0,1,16,16Zm-52-56H92a28,28,0,0,0,0,56h72a28,28,0,0,0,0-56Zm-24,16v24H116V152ZM80,164a12,12,0,0,1,12-12h8v24H92A12,12,0,0,1,80,164Zm84,12h-8V152h8a12,12,0,0,1,0,24ZM72,108a12,12,0,1,1,12,12A12,12,0,0,1,72,108Zm88,0a12,12,0,1,1,12,12A12,12,0,0,1,160,108Z"/></svg>',
 'cloud': '<svg viewBox="0 0 256 256" fill="currentColor"><path d="M160,40A88.09,88.09,0,0,0,81.29,88.68,64,64,0,1,0,72,216h88a88,88,0,0,0,0-176Zm0,160H72a48,48,0,0,1,0-96c1.1,0,2.2,0,3.29.11A88,88,0,0,0,72,128a8,8,0,0,0,16,0,72,72,0,1,1,72,72Z"/></svg>',
 'backup': '<svg viewBox="0 0 256 256" fill="currentColor"><path d="M224,128a96,96,0,0,1-96,96,95.83,95.83,0,0,1-64.34-24.71,8,8,0,1,1,10.68-11.9A80,80,0,1,0,72.24,72.24a83.4,83.4,0,0,0-6.62,7.6L79.9,88.29A8,8,0,0,1,76,103.4L37.53,110A8,8,0,0,1,28.2,102L32,63.2a8,8,0,0,1,14.87-3.31l5.4,9.35A96,96,0,0,1,224,128Zm-96-40a8,8,0,0,0-8,8v32a8,8,0,0,0,3.51,6.62l24,16a8,8,0,0,0,8.88-13.24L136,123.72V96A8,8,0,0,0,128,88Z"/></svg>',
 'role': '<svg viewBox="0 0 256 256" fill="currentColor"><path d="M117.25,157.92a60,60,0,1,0-66.5,0A95.83,95.83,0,0,0,3.53,195.63a8,8,0,1,0,13.4,8.74,80,80,0,0,1,134.14,0,8,8,0,0,0,13.4-8.74A95.83,95.83,0,0,0,117.25,157.92ZM40,108a44,44,0,1,1,44,44A44.05,44.05,0,0,1,40,108Zm210.14,98.7a8,8,0,0,1-11.07-2.33A79.83,79.83,0,0,0,172,168a8,8,0,0,1,0-16,44,44,0,1,0-16.34-84.87,8,8,0,1,1-5.94-14.85,60,60,0,0,1,55.53,105.64,95.83,95.83,0,0,1,47.22,37.71A8,8,0,0,1,250.14,206.7Z"/></svg>',
 'lock': '<svg viewBox="0 0 256 256" fill="currentColor"><path d="M208,80H176V56a48,48,0,0,0-96,0V80H48A16,16,0,0,0,32,96V208a16,16,0,0,0,16,16H208a16,16,0,0,0,16-16V96A16,16,0,0,0,208,80ZM96,56a32,32,0,0,1,64,0V80H96ZM208,208H48V96H208V208Zm-68-56a12,12,0,1,1-12-12A12,12,0,0,1,140,152Z"/></svg>',
 'scale': '<svg viewBox="0 0 256 256" fill="currentColor"><path d="M232,208a8,8,0,0,1-8,8H32a8,8,0,0,1-8-8V48a8,8,0,0,1,16,0V147.4l50.35-50.34a8,8,0,0,1,11.31,0L128,124.69,180.69,72H160a8,8,0,0,1,0-16h40a8,8,0,0,1,8,8V104a8,8,0,0,1-16,0V83.31l-58.34,58.35a8,8,0,0,1-11.31,0L96,114.63l-56,56V200H224A8,8,0,0,1,232,208Z"/></svg>',
}

def sec_tech():
    cards = '\n'.join(f'''          <article class="tech-card">
            <div class="tech-icon">{TECH_ICONS[k]}</div>
            <div>
              <h3>{E(t)}</h3>
              <p>{E(d)}</p>
            </div>
          </article>''' for k, t, d in D.TECH)
    logos = '\n'.join('          <img src="images/%s" alt="%s" loading="lazy">' % (f, E(a)) for f, a in D.TECH_LOGOS)
    return f'''  <section>
    <div class="bg-ice section-pad tech-section">
      <div class="container-custom">
        <p class="eyebrow" style="text-align:center">Công nghệ &amp; bảo mật</p>
        <h2 class="headline-row" style="--hl-mb:10.5px">
          <span class="headline">Dữ liệu trung tâm&nbsp;</span>
          <span class="headline grad-text" style="--g-from:-150%;--g-to:260%">an toàn và độc lập</span>
        </h2>
        <div class="subhead" style="text-align:center">Hạ tầng cloud, phân quyền rõ ràng, sao lưu định kỳ</div>

        <div class="tech-grid" data-reveal-children>
{cards}
        </div>

        <div class="tech-logos" data-reveal>
          <div class="tech-logos-label">Xây dựng trên hạ tầng và công nghệ của</div>
{logos}
        </div>
      </div>
    </div>
  </section>'''

def fb_card(idx, extra=''):
    q, name, org, av = D.TESTIMONIALS[idx]
    cls = ('fb-card ' + extra).strip()
    return f'''<div class="{cls}">
            <div class="fb-card-inner">
              <div class="fb-quote">“{E(q)}”</div>
              <div class="fb-who">
                <img src="images/{av}" alt="{E(name)}" width="48" height="48" loading="lazy">
                <div>
                  <div class="fb-name">{E(name)}</div>
                  <div class="fb-store">{E(org)}</div>
                </div>
              </div>
            </div>
          </div>'''

def sec_cases():
    cards = []
    for img, t, d, metrics in D.CASES:
        m = '\n'.join('                <div><b>%s</b><span>%s</span></div>' % (E(a), E(b)) for a, b in metrics)
        cards.append(f'''          <article class="case-card">
            <img src="images/{img}" alt="{E(t)}" width="940" height="600" loading="lazy">
            <div class="case-body">
              <h3>{E(t)}</h3>
              <p>{E(d)}</p>
              <div class="case-metrics">
{m}
              </div>
            </div>
          </article>''')
    mosaic = '\n          '.join(fb_card(i, 'fb-%d' % i) for i in range(5))
    slides = '\n            '.join('<div class="fb-slide">\n              %s\n            </div>' % fb_card(i)
                                   for i in range(5))
    return f'''  <section>
    <div class="bg-white section-pad">
      <div class="container-custom">
        <p class="eyebrow" style="text-align:center">Khách hàng thành công</p>
        <h2 class="headline-row" style="--hl-mb:20px">
          <span class="headline">Các trung tâm&nbsp;</span>
          <span class="headline grad-text" style="--g-from:-100%;--g-to:250%">đã đi cùng Uup</span>
        </h2>

        <div class="case-grid" data-reveal-children>
{chr(10).join(cards)}
        </div>

        <div class="fb-mosaic" data-reveal-children>
          {mosaic}
        </div>

        <div class="fb-carousel" id="fb-carousel">
          <div class="fb-viewport">
            <div class="fb-track" id="fb-track">
            {slides}
            </div>
          </div>
          <div class="fb-dots" id="fb-dots"></div>
        </div>
      </div>
    </div>
  </section>'''

def sec_plans():
    cards = []
    for p in D.PLANS:
        li = '\n'.join('              <li>%s<span>%s</span></li>' % (CHECK_IMG, E(x)) for x in p['items'])
        flag = '            <span class="plan-flag">Phổ biến nhất</span>\n' if p['featured'] else ''
        cls = 'plan-card is-featured' if p['featured'] else 'plan-card'
        btn = 'btn btn-primary' if p['featured'] else 'btn btn-ghost'
        cards.append(f'''          <article class="{cls}">
{flag}            <h3>{E(p['name'])}</h3>
            <div class="plan-for">{E(p['for'])}</div>
            <div class="plan-price">{E(p['price'])}<small>{E(p['unit'])}</small></div>
            <ul>
{li}
            </ul>
            <a class="{btn}" href="#tu-van">Xem bảng giá</a>
          </article>''')
    return f'''  <section id="goi-dich-vu">
    <div class="bg-soft section-pad">
      <div class="container-custom">
        <p class="eyebrow" style="text-align:center">Gói dịch vụ</p>
        <h2 class="headline-row" style="--hl-mb:10.5px">
          <span class="headline">Ba gói cho&nbsp;</span>
          <span class="headline grad-text" style="--g-from:-200%;--g-to:200%">ba giai đoạn phát triển</span>
        </h2>
        <div class="subhead" style="text-align:center">Xem chi tiết từng tính năng ở trang Bảng giá</div>

        <div class="plan-grid" data-reveal-children>
{chr(10).join(cards)}
        </div>
      </div>
    </div>
  </section>'''

def sec_steps():
    items = '\n'.join(f'''          <article class="step">
            <b>{i}</b>
            <h3>{E(t)}</h3>
            <p>{E(d)}</p>
          </article>''' for i, (t, d) in enumerate(D.STEPS, 1))
    return f'''  <section>
    <div class="bg-sky section-pad">
      <div class="container-custom">
        <p class="eyebrow" style="text-align:center">Quy trình triển khai</p>
        <h2 class="headline-row" style="--hl-mb:10.5px">
          <span class="headline">Từ đăng ký đến&nbsp;</span>
          <span class="headline grad-text" style="--g-from:-150%;--g-to:200%">web chạy thật</span>
        </h2>
        <div class="subhead" style="text-align:center">Năm bước, trung tâm không cần đội kỹ thuật</div>

        <div class="steps" data-reveal-children>
{items}
        </div>
      </div>
    </div>
  </section>'''

def sec_form():
    scale = '\n'.join('              <option>%s</option>' % E(o) for o in D.SCALE_OPTIONS)
    prog = '\n'.join('              <option>%s</option>' % E(o) for o in D.PROGRAM_OPTIONS)
    c = D.CONTACT
    return f'''  <section id="tu-van">
    <div class="bg-white section-pad">
      <div class="container-custom">
        <div class="form-row" data-reveal-children>
          <div class="form-aside">
            <p class="eyebrow">Đăng ký tư vấn</p>
            <h2 class="headline-row is-left" style="--hl-mb:10.5px">
              <span class="headline">Nhận demo&nbsp;</span>
              <span class="headline grad-text" style="--g-from:-150%;--g-to:200%">miễn phí</span>
            </h2>
            <p>Để lại thông tin, Uup liên hệ trong vòng 24 giờ, dựng web demo theo thương hiệu của trung tâm bạn
              trong 2 – 3 ngày. Không mất phí, không ràng buộc.</p>

            <div class="contact-list">
              <div class="contact-item">
                <img src="images/icon-phone.svg" alt="" width="22" height="22">
                <div>
                  <div class="contact-label">Hotline</div>
                  <a class="contact-value" href="tel:{c['phone'].replace(' ', '')}">{E(c['phone'])}</a>
                </div>
              </div>
              <div class="contact-item">
                <img src="images/icon-mail.svg" alt="" width="22" height="22">
                <div>
                  <div class="contact-label">Email</div>
                  <a class="contact-value" href="mailto:{c['email']}">{E(c['email'])}</a>
                </div>
              </div>
              <div class="contact-item">
                <img src="images/icon-location.svg" alt="" width="22" height="22">
                <div>
                  <div class="contact-label">Văn phòng</div>
                  <div class="contact-value">{E(c['address'])}</div>
                </div>
              </div>
            </div>
          </div>

          <form class="consult-form" id="consult-form" novalidate>
            <div class="field-grid">
              <div class="field">
                <label for="f-name">Họ tên <span class="req">*</span></label>
                <input id="f-name" name="name" type="text" placeholder="Nguyễn Văn A" required>
              </div>
              <div class="field">
                <label for="f-center">Trung tâm <span class="req">*</span></label>
                <input id="f-center" name="center" type="text" placeholder="Trung tâm Anh ngữ ABC" required>
              </div>
              <div class="field">
                <label for="f-phone">Số điện thoại <span class="req">*</span></label>
                <input id="f-phone" name="phone" type="tel" inputmode="tel" pattern="[0-9+\\s.()-]{{9,}}" placeholder="0986 212 354" required>
              </div>
              <div class="field">
                <label for="f-email">Email</label>
                <input id="f-email" name="email" type="email" placeholder="ten@trungtam.vn">
              </div>
              <div class="field">
                <label for="f-scale">Quy mô học viên</label>
                <select id="f-scale" name="scale">
{scale}
                </select>
              </div>
              <div class="field">
                <label for="f-program">Chương trình dạy</label>
                <select id="f-program" name="program">
{prog}
                </select>
              </div>
              <div class="field is-wide">
                <button class="btn btn-primary btn-lg" type="submit" style="width:100%">Đăng ký nhận demo miễn phí</button>
              </div>
            </div>
            <p class="form-note">Bằng việc gửi thông tin, bạn đồng ý để Uup liên hệ tư vấn. Uup không chia sẻ
              thông tin của bạn cho bên thứ ba.</p>
            <p class="form-status" id="form-status" role="status" hidden></p>
          </form>
        </div>
      </div>
    </div>
  </section>'''

def sec_faq():
    items = []
    for i, (q, a) in enumerate(D.FAQ):
        items.append(f'''          <div class="faq-item">
            <button class="faq-q" type="button" aria-expanded="false" aria-controls="faq-a-{i}" id="faq-q-{i}">
              <span>{E(q)}</span>
              <span class="faq-sign" aria-hidden="true"></span>
            </button>
            <div class="faq-a" id="faq-a-{i}" role="region" aria-labelledby="faq-q-{i}">
              <div><p>{E(a)}</p></div>
            </div>
          </div>''')
    return f'''  <section id="faq">
    <div class="bg-soft section-pad">
      <div class="container-custom">
        <p class="eyebrow" style="text-align:center">Câu hỏi thường gặp</p>
        <h2 class="headline-row" style="--hl-mb:10.5px">
          <span class="headline">Giải đáp&nbsp;</span>
          <span class="headline grad-text" style="--g-from:-150%;--g-to:200%">trước khi bắt đầu</span>
        </h2>
        <div class="subhead" style="text-align:center">Cần cụ thể hơn, hãy để lại thông tin để nhận tư vấn</div>

        <div class="faq" id="faq-list" data-reveal-children>
{chr(10).join(items)}
        </div>
      </div>
    </div>
  </section>'''

# ---------------------------------------------------------------- page
SECTIONS = [sec_hero(), sec_trust(), sec_pain(), sec_solution(), sec_features(),
            sec_compare(), sec_benefits(), sec_tech(), sec_cases(), sec_plans(),
            sec_steps(), sec_form(), sec_faq()]

page = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Uup.vn - Phần mềm trung tâm ngoại ngữ</title>
<link rel="stylesheet" href="css/main.css">
<link rel="stylesheet" href="css/home.css">
<!-- Marks scripting as available before first paint, so the scroll-reveal
     start states never apply when JS is off (content would stay invisible). -->
<script>document.documentElement.classList.add('js');</script>
</head>
<body>
<div id="app">

{header()}

<main class="page-main">

{chr(10).join(chr(10) + s for s in SECTIONS)}

</main>

{footer()}

<button class="to-top" id="to-top" type="button" aria-label="Lên đầu trang">{svg('49')}</button>

</div>

<script src="js/main.js"></script>
<script src="js/slide.js"></script>
<script src="js/ui.js"></script>
</body>
</html>
'''

out = os.path.join(ROOT, 'index.html')
open(out, 'w', encoding='utf-8').write(page)
print('wrote %s (%d KB, %d sections)' % (out, len(page.encode()) // 1024, len(SECTIONS)))
