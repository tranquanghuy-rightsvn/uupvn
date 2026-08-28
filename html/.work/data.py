# -*- coding: utf-8 -*-
"""Content for the Uup.vn homepage.

Everything here is Uup's own copy, taken from uup.vn (homepage + the
"Nền tảng tạo web dạy học ngoại ngữ" service page) on 2026-08-28, plus the
section skeleton the brief asked for.
"""

NAV = [
    ("Trang chủ", "index.html"),
    ("Sản phẩm", "#san-pham"),
    ("Bảng giá", "#goi-dich-vu"),
    ("Hỗ trợ", "#faq"),
    ("Về UUP", "#"),
]

# --- 1. hero -----------------------------------------------------------------
HERO_STATS = [
    ("+300", "tổ chức giáo dục"),
    ("+50.000", "học viên đang học"),
    ("+500", "đề IELTS, KET, PET…"),
    ("2-3 ngày", "có web demo"),
]

# --- 2. trusted by -----------------------------------------------------------
TRUST_COUNT = [
    ("+300", "trung tâm & tổ chức giáo dục"),
    ("+50.000", "học viên sử dụng hằng tháng"),
    ("+2.000", "lượt test đầu vào mỗi tháng"),
]

# --- 3. pain points (4 real ones from uup.vn + 1 from the brief) -------------
PAIN_ICONS = {
 # Phosphor-style glyphs, same family as the icon set in the reference build
 'manual': '<svg viewBox="0 0 256 256" fill="currentColor"><path d="M227.32,73.37,182.63,28.69a16,16,0,0,0-22.63,0L36.69,152A15.86,15.86,0,0,0,32,163.31V208a16,16,0,0,0,16,16H92.69A15.86,15.86,0,0,0,104,219.31L227.32,96a16,16,0,0,0,0-22.63ZM192,108.68,147.31,64l24-24L216,84.68ZM48,163.31l88-88L180.69,120l-88,88H48Z"/></svg>',
 'clock': '<svg viewBox="0 0 256 256" fill="currentColor"><path d="M128,24A104,104,0,1,0,232,128,104.11,104.11,0,0,0,128,24Zm0,192a88,88,0,1,1,88-88A88.1,88.1,0,0,1,128,216Zm64-88a8,8,0,0,1-8,8H128a8,8,0,0,1-8-8V72a8,8,0,0,1,16,0v48h48A8,8,0,0,1,192,128Z"/></svg>',
 'student': '<svg viewBox="0 0 256 256" fill="currentColor"><path d="M251.76,88.94l-120-64a8,8,0,0,0-7.52,0l-120,64a8,8,0,0,0,0,14.12L32,117.87v48.42a15.91,15.91,0,0,0,4.06,10.65C49.16,191.53,78.51,216,128,216a130,130,0,0,0,48-8.76V240a8,8,0,0,0,16,0V199.51a115.63,115.63,0,0,0,27.94-22.57A15.91,15.91,0,0,0,224,166.29V117.87l27.76-14.81a8,8,0,0,0,0-14.12ZM128,40.57,231,96,128,151.43,25,96ZM208,166.29h0C196.06,179.6,170.05,200,128,200s-68.06-20.4-80-33.71V126.4l76.24,40.66a8,8,0,0,0,7.52,0L208,126.4Z"/></svg>',
 'chart': '<svg viewBox="0 0 256 256" fill="currentColor"><path d="M232,208a8,8,0,0,1-8,8H32a8,8,0,0,1-8-8V48a8,8,0,0,1,16,0V156.69l50.34-50.35a8,8,0,0,1,11.32,0L128,132.69,180.69,80H168a8,8,0,0,1,0-16h32a8,8,0,0,1,8,8V104a8,8,0,0,1-16,0V91.31l-58.34,58.35a8,8,0,0,1-11.32,0L96,123.31,40,179.31V200H224A8,8,0,0,1,232,208Z"/></svg>',
 'puzzle': '<svg viewBox="0 0 256 256" fill="currentColor"><path d="M212,76H172V56a28,28,0,0,0-56,0V76H76A16,16,0,0,0,60,92v40H40a28,28,0,0,0,0,56H60v40a16,16,0,0,0,16,16h40a8,8,0,0,0,8-8V208a12,12,0,0,1,24,0v28a8,8,0,0,0,8,8h56a8,8,0,0,0,8-8V92A16,16,0,0,0,212,76Zm0,152H172V208a28,28,0,0,0-56,0v20H76V180a8,8,0,0,0-8-8H40a12,12,0,0,1,0-24H68a8,8,0,0,0,8-8V92h48a8,8,0,0,0,8-8V56a12,12,0,0,1,24,0V84a8,8,0,0,0,8,8h48Z"/></svg>',
}

PAINS = [
    ("manual", "Dạy thủ công, không dùng phần mềm",
     "Giáo án, đề kiểm tra và bài tập nằm rải rác trên giấy, Word, Zalo. Mỗi lớp mới lại làm lại từ đầu."),
    ("clock", "Tốn thời gian chấm, chữa bài",
     "Giáo viên mất hàng giờ mỗi tuần để chấm trắc nghiệm, chữa Writing và nghe lại từng bài Speaking."),
    ("student", "Học viên không có chỗ luyện tập",
     "Ngoài giờ lên lớp, học viên không có công cụ nào để tự luyện đề và ôn từ vựng nên tiến bộ chậm."),
    ("chart", "Khó kiểm soát kết quả học viên",
     "Không có báo cáo tập trung, trung tâm chỉ biết học viên yếu ở đâu khi đã quá muộn để can thiệp."),
    ("puzzle", "Quản lý nhiều công cụ rời rạc",
     "Mỗi việc một nền tảng: một chỗ giao bài, một chỗ chấm, một chỗ thu học phí — dữ liệu không nối được với nhau."),
]

# --- 4. solutions (real, from the service page) ------------------------------
SOLUTIONS = [
    ("AI LMS riêng", "Web riêng theo tên miền của bạn",
     "Trung tâm sở hữu website học tập riêng theo tên miền, logo và nhận diện thương hiệu của mình."),
    ("AI tạo đề", "Kiểm tra & đánh giá",
     "Đề Cambridge, IELTS, TOEIC, THPT; trắc nghiệm chấm tự động; chống gian lận khi thi."),
    ("AI chấm bài", "Speaking & Writing",
     "AI chấm IELTS Speaking, Writing, chấm phát âm và ngữ pháp, trả kết quả ngay sau khi học viên nộp."),
    ("Giao bài tập", "Bài tập trên lớp & ở nhà",
     "Giao bài theo lớp hoặc theo link, kèm deadline, nhắc học viên và theo dõi tỷ lệ hoàn thành."),
    ("Quản lý lớp học", "Bài giảng & điểm danh",
     "Quản lý lớp, tạo bài giảng online, điểm danh, nhận xét học viên và quản lý giáo viên."),
    ("Báo cáo học tập", "Thống kê 3 cấp độ",
     "Báo cáo theo học viên, theo lớp và toàn trung tâm; phân tích điểm mạnh — điểm yếu theo dạng câu."),
]

# --- 5. feature cards --------------------------------------------------------
FEATURES = [
    ("mockup-1.png", "Kiểm tra & đánh giá học viên",
     "Test đầu vào, test định kỳ và luyện đề trên cùng một hệ thống. Đề IELTS mô phỏng đúng thi máy, "
     "đề tiêu chuẩn Cambridge và Bộ Giáo dục."),
    ("mockup-2.png", "Chấm tự động bằng AI",
     "Trắc nghiệm chấm tức thì; Speaking và Writing do AI chấm theo band điểm IELTS, giáo viên chỉ cần "
     "soát lại và nhận xét."),
    ("mockup-3.png", "Giao bài tập & theo dõi tiến độ",
     "Giao bài theo lớp, đặt deadline, tự động nhắc học viên và theo dõi tỷ lệ hoàn thành theo từng buổi."),
    ("solution-standard.png", "Website riêng cho trung tâm",
     "Tên miền, logo và nhận diện thương hiệu của bạn. Dữ liệu độc lập, không dùng chung với trung tâm khác."),
    ("mockup-4.png", "Ghi nhớ từ vựng hiệu quả",
     "Flashcard, ôn tập thông minh theo thuật toán lặp lại, game từ vựng và luyện phát âm có chấm điểm."),
    ("solution-professional.png", "Đóng gói & bán khoá học online",
     "Tạo bộ đề, khoá học rồi bán trực tiếp trên web, tích hợp cổng thanh toán — không giới hạn địa lý."),
]

# --- 6. comparison tabs -----------------------------------------------------
COMPARE = [
    {
        "id": "tu-xay",
        "label": "So với tự xây dựng LMS",
        "cols": ["Tiêu chí", "Tự xây dựng LMS", "Uup"],
        "rows": [
            ("Chi phí ban đầu", ("no", "300 triệu – 1 tỷ cho bản đầu tiên"), ("yes", "Từ 4,5 triệu / 3 tháng")),
            ("Thời gian có sản phẩm", ("no", "6 – 18 tháng"), ("yes", "2 – 3 ngày có web demo")),
            ("Đội ngũ cần có", ("no", "PM, dev, tester, DevOps"), ("yes", "Không cần đội kỹ thuật")),
            ("Kho nội dung sẵn có", ("no", "Phải tự số hoá từ đầu"), ("yes", "+500 đề IELTS, KET, PET, MOVER…")),
            ("Cập nhật tính năng", ("no", "Tự làm, tự chịu chi phí"), ("yes", "Cập nhật liên tục, đã gồm trong gói")),
            ("Rủi ro kỹ thuật", ("no", "Phụ thuộc vào người viết code"), ("yes", "Hạ tầng cloud, có backup, có SLA")),
        ],
    },
    {
        "id": "lms-khac",
        "label": "So với LMS khác",
        "cols": ["Tiêu chí", "Phần mềm LMS phổ thông", "Uup"],
        "rows": [
            ("Web riêng theo thương hiệu", ("no", "Dùng chung tên miền nhà cung cấp"), ("yes", "Tên miền, logo của trung tâm")),
            ("Chuyên biệt cho tiếng Anh", ("no", "LMS đa ngành, không có dạng đề IELTS"), ("yes", "IELTS, TOEIC, Cambridge, THPT")),
            ("AI chấm Speaking / Writing", ("no", "Thường không có hoặc mua thêm"), ("yes", "Có sẵn, tính theo lượt chấm")),
            ("Test đầu vào cho khách mới", ("no", "Tính vào quota học viên"), ("yes", "Quota riêng, tới 2.000 khách/tháng")),
            ("Bán khoá học online", ("no", "Cần tích hợp bên thứ ba"), ("yes", "Có sẵn cổng thanh toán")),
            ("Hỗ trợ triển khai", ("no", "Tài liệu tự đọc"), ("yes", "Up đề, đào tạo giáo viên, support 8:00–17:00")),
        ],
    },
    {
        "id": "tools-le",
        "label": "So với dùng tool rời lẻ",
        "cols": ["Tiêu chí", "Google Form + Zalo + Drive…", "Uup"],
        "rows": [
            ("Số công cụ phải quản lý", ("no", "4 – 6 công cụ rời rạc"), ("yes", "Một hệ thống duy nhất")),
            ("Dữ liệu học viên", ("no", "Phân tán, phải tổng hợp tay"), ("yes", "Tập trung, báo cáo tự động")),
            ("Chấm nói và viết", ("no", "Giáo viên chấm tay 100%"), ("yes", "AI chấm trước, giáo viên soát lại")),
            ("Chống gian lận khi thi", ("no", "Gần như không có"), ("yes", "Có cơ chế chống gian lận")),
            ("Hình ảnh trước khách hàng", ("no", "Link Google Form thiếu chuyên nghiệp"), ("yes", "Web riêng mang thương hiệu")),
            ("Khả năng mở rộng", ("no", "Càng đông càng rối"), ("yes", "Thêm lớp, thêm chi nhánh trong vài phút")),
        ],
    },
]

# --- 7. benefits ------------------------------------------------------------
BENEFITS = [
    ("Chủ trung tâm", ["Kiểm soát toàn bộ hoạt động đào tạo trên một dashboard.",
                       "Tăng chất lượng đào tạo nhờ dữ liệu học tập minh bạch.",
                       "Mở rộng quy mô, thêm chi nhánh mà không tăng đội ngũ vận hành.",
                       "Sở hữu web riêng, xây dựng thương hiệu dài hạn."]),
    ("Giáo viên", ["Tiết kiệm hàng giờ mỗi tuần nhờ chấm bài tự động.",
                   "Giảm việc thủ công: giao bài, nhắc deadline, tổng hợp điểm.",
                   "Có sẵn kho đề và học liệu, không phải soạn lại từ đầu.",
                   "Nhận xét, sửa điểm và theo dõi từng học viên ngay trên lớp."]),
    ("Học viên", ["Học và luyện đề mọi lúc, trên máy tính hoặc điện thoại.",
                  "AI hỗ trợ luyện Speaking, Writing và phát âm.",
                  "Flashcard, game từ vựng giúp ghi nhớ lâu hơn.",
                  "Theo dõi tiến bộ của chính mình qua từng bài."]),
    ("Phụ huynh", ["Theo dõi tình hình học tập của con theo thời gian thực.",
                   "Nhận báo cáo định kỳ và nhận xét của giáo viên.",
                   "Biết con còn yếu ở kỹ năng nào để phối hợp cùng trung tâm.",
                   "Minh bạch về số buổi học và bài tập đã hoàn thành."]),
]

# --- 8. technology & security ----------------------------------------------
TECH = [
    ("ai", "AI hỗ trợ học tập", "AI tạo đề, chấm IELTS Speaking & Writing, chấm phát âm và luyện nói Live Talk."),
    ("cloud", "Cloud Infrastructure", "Hạ tầng đặt trên nền tảng cloud lớn, tự động mở rộng theo lượng truy cập."),
    ("backup", "Backup dữ liệu", "Sao lưu định kỳ, khôi phục được theo mốc thời gian khi có sự cố."),
    ("role", "Phân quyền người dùng", "Vai trò riêng cho Admin, giáo viên, trợ giảng, học viên và phụ huynh."),
    ("lock", "Bảo mật thông tin", "Áp dụng tiêu chuẩn bảo mật quốc tế. Uup cam kết không sử dụng dữ liệu của bạn khi chưa được đồng ý."),
    ("scale", "Khả năng mở rộng", "Thêm học viên, dung lượng lưu trữ hoặc tính năng AI theo nhu cầu từng giai đoạn."),
]

TECH_LOGOS = [
    ("tech-aws.png", "Amazon Web Services"),
    ("tech-gcloud.png", "Google Cloud"),
    ("tech-openai.jpg", "OpenAI"),
    ("tech-cloudflare.jpg", "Cloudflare"),
]

# --- 9. case studies + testimonials ----------------------------------------
CASES = [
    ("project-1.jpg", "Trung tâm Anh ngữ IELTS Masters",
     "Uup triển khai website học tập trực tuyến cho IELTS Masters — trung tâm đào tạo IELTS đã giúp hàng "
     "ngàn học viên chinh phục mục tiêu tiếng Anh.",
     [("3 ngày", "có web demo"), ("100%", "trắc nghiệm chấm tự động")]),
    ("project-2.jpg", "Trung tâm Anh ngữ ANU Language",
     "ANU Language ra mắt website học tập trên nền tảng Uup, trở thành “trợ lý công nghệ” cho việc quản lý "
     "học viên và giảng dạy.",
     [("+500", "đề có sẵn"), ("50GB", "lưu trữ học liệu")]),
    ("project-3.jpg", "Trung tâm Ms.Phương Cambridge",
     "Uup đồng hành cùng Ms.Phương Cambridge xây dựng hệ thống website học tập trực tuyến, tối ưu giảng dạy "
     "và trải nghiệm của học viên.",
     [("2 buổi", "đào tạo giáo viên"), ("24/7", "học viên tự luyện")]),
]

TESTIMONIALS = [
    ("Phần mềm của em giải quyết phần lớn thứ chị cần. Còn ít cái nữa chị tin là em sẽ làm được như chị mong muốn.",
     "Chị Nga", "Trung tâm Uni English", "avatar-nga.png"),
    ("Giao diện đơn giản nhưng đẹp. Cả giáo viên và học viên bên anh đều rất thích.",
     "Anh Hòa", "Trung tâm tiếng Anh Global", "avatar-hoa.jpg"),
    ("Chị đánh giá dịch vụ hỗ trợ bên em rất tốt, bạn support bên em hướng dẫn chị rất tận tình, cám ơn các em nhé!",
     "Chị Lan", "Trung tâm tiếng Anh Mrs Lan", "avatar-lan.jpg"),
    ("Tôi được các bạn tại Uup tư vấn rất nhiệt tình và hài lòng với chất lượng dịch vụ. Chi phí mà Uup đưa ra "
     "cũng rất hợp lý với tôi. Chúc các bạn sẽ phát triển mạnh trong thời gian tới!",
     "Anh Bùi Phú Viện", "Xây dựng app Viện Âm Nhạc", "avatar-vien.png"),
    ("Các bạn tại Uup rất nhiệt tình hỗ trợ, không chỉ trong giai đoạn triển khai mà kể cả giai đoạn sau khi "
     "bàn giao dự án. Các bạn lập trình tại đây có năng lực, có khả năng triển khai những yêu cầu khó mà chúng "
     "tôi đưa ra. Chúc công ty ngày càng phát triển!",
     "Anh Thạch", "Quản lý tại trường T78", "avatar-thach.png"),
]

# --- 10. plans (real numbers from uup.vn) ----------------------------------
PLANS = [
    {
        "name": "Standard", "featured": False,
        "for": "Trung tâm nhỏ, mới bắt đầu chuyển đổi số.",
        "price": "4.500.000đ", "unit": "/ 3 tháng · 13.500.000đ / 12 tháng",
        "items": ["200 học viên / tháng", "300 khách test đầu vào / tháng",
                  "30 tài khoản Admin – Giáo viên – Trợ giảng", "Kho +500 đề, 20GB lưu trữ",
                  "Up đề tới 1.000 câu hỏi, 2 buổi hướng dẫn"],
    },
    {
        "name": "Professional", "featured": True,
        "for": "Trung tâm đang tăng trưởng, nhiều lớp và nhiều chi nhánh.",
        "price": "12.000.000đ", "unit": "/ 3 tháng · 35.000.000đ / 12 tháng",
        "items": ["500 học viên / tháng", "2.000 khách test đầu vào / tháng",
                  "100 tài khoản Admin – Giáo viên – Trợ giảng", "Kho +500 đề, 50GB lưu trữ",
                  "Up đề tới 3.000 câu hỏi, 2 buổi hướng dẫn"],
    },
    {
        "name": "Enterprise", "featured": False,
        "for": "Hệ thống lớn, cần tính năng và quy trình riêng.",
        "price": "Liên hệ", "unit": "báo giá theo yêu cầu",
        "items": ["Không giới hạn học viên và tài khoản", "Tính năng phát triển riêng theo yêu cầu",
                  "Web + app cho iOS và Android", "Tích hợp CRM, hệ thống nội bộ sẵn có",
                  "Đội ngũ hỗ trợ riêng, SLA cam kết"],
    },
]

# --- 11. rollout ----------------------------------------------------------
STEPS = [
    ("Đăng ký tư vấn", "Để lại thông tin, Uup liên hệ trong vòng 24 giờ để tìm hiểu nhu cầu của trung tâm."),
    ("Demo sản phẩm", "Dùng thử tài khoản demo, xem đúng luồng test — giao bài — chấm — báo cáo."),
    ("Khởi tạo hệ thống", "Uup dựng web theo tên miền, logo của bạn. Có web demo trong 2 – 3 ngày."),
    ("Đào tạo giáo viên", "2 buổi hướng dẫn sử dụng cho Admin và giáo viên, kèm tài liệu và up đề ban đầu."),
    ("Đồng hành & hỗ trợ", "Support 8:00 – 17:00 (T2 – T6), cập nhật tính năng mới liên tục."),
]

# --- 12. form ------------------------------------------------------------
SCALE_OPTIONS = ["Dưới 100 học viên", "100 – 300 học viên", "300 – 500 học viên",
                 "500 – 1.000 học viên", "Trên 1.000 học viên"]
PROGRAM_OPTIONS = ["IELTS", "TOEIC", "Cambridge (KET, PET, FCE…)", "Tiếng Anh THPT / Bộ Giáo dục",
                   "Tiếng Anh trẻ em", "Tiếng Anh giao tiếp", "Ngoại ngữ khác"]

# --- 13. FAQ (real Q&A from uup.vn) -------------------------------------
FAQ = [
    ("Thời gian để hoàn thành website kiểm tra là bao lâu?",
     "Thời gian từ khi ký hợp đồng đến khi có website demo là 2 – 3 ngày."),
    ("Uup có làm app cho phần mềm kiểm tra online không?",
     "Uup có làm app. Chi phí xây dựng app phát sinh thêm so với web, dao động từ 20 triệu đến 50 triệu. "
     "Thời gian triển khai từ 6 đến 8 tuần."),
    ("Dữ liệu của trung tâm có được bảo vệ an toàn không?",
     "Uup sử dụng những tiêu chuẩn bảo mật trên thế giới để bảo vệ dữ liệu của bạn. Ngoài ra chúng tôi cam kết "
     "không tự ý sử dụng dữ liệu của bạn nếu chưa có sự đồng ý."),
    ("Uup có xây dựng các phần mềm khác phục vụ cho trung tâm không?",
     "Ngoài phần mềm kiểm tra online, Uup có xây dựng các phần mềm khác như web/app học online, CRM dành cho "
     "trung tâm… và các phần mềm theo yêu cầu."),
    ("Uup có xây dựng phần mềm riêng theo yêu cầu không?",
     "Có. Uup nhận xây dựng phần mềm riêng theo yêu cầu của từng trung tâm."),
    ("Có hỗ trợ chuyển dữ liệu và đào tạo giáo viên không?",
     "Có. Gói dịch vụ đã bao gồm việc up đề ban đầu (1.000 – 3.000 câu hỏi tuỳ gói) và 2 buổi hướng dẫn sử "
     "dụng cho Admin cùng giáo viên."),
]

CONTACT = {
    "address": "Tầng 5, số 1, ngõ 329, đường Cầu Giấy, Hà Nội, Việt Nam",
    "email": "uup.vn.mkt@gmail.com",
    "phone": "0986 212 354",
}

FOOTER_LINKS = [
    ("Sản phẩm", [("Kiểm tra & đánh giá", "#san-pham"), ("Chấm bài bằng AI", "#san-pham"),
                  ("Giao bài tập", "#san-pham"), ("Báo cáo học tập", "#san-pham"),
                  ("Bán khoá học online", "#san-pham")]),
    ("Công ty", [("Tuyển dụng", "#"), ("Hợp tác", "#"), ("Tài liệu / tài nguyên", "#"),
                 ("Các dự án", "#"), ("Về UUP", "#")]),
    ("Hỗ trợ", [("Câu hỏi thường gặp", "#faq"), ("Hướng dẫn sử dụng", "#"),
                ("Đăng ký tư vấn", "#tu-van"), ("Liên hệ", "#tu-van")]),
]
