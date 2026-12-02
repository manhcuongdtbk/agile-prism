# Sản phẩm: Bản đồ trực quan PMI-ACP

Nguồn duy nhất cho Vision, Persona, Product Backlog, kế hoạch Release, Definition of Done. Quy trình từng chat nằm ở tài liệu bàn giao.

**Nhịp làm việc**: xem mục 8 Way of working. Chỉ nhắc Release khi có thay đổi: scope phình ra (nói ngay, đề xuất dời sang Release sau), đề xuất cắt hay dời, Sprint Review, handoff (PO 27/11).

## 0. Release đang làm

| Mục | Nội dung |
|---|---|
| Release | v0.1, đang ở Production: v0.1.3 (28/11). Lần đăng Production tiếp theo: v0.1.4, gộp #175 với #173 (PO 02/12) |
| Release Goal | Người đọc thật đầu tiên (P1) dùng được sản phẩm trên Staging (staging.agile-prism.pages.dev) trong giai đoạn ôn cuối trước kỳ thi cuối tháng 12, và gửi được góp ý. Sau đó tới P3 |
| Hạn | Trong tuần 23 tới 29/11 (trễ: chưa đạt phần "gửi được góp ý", #9; v0.1.4 sau Sprint 6, hạn 05/12) |
| Rủi ro lớn nhất | Nội dung có thể theo kiến thức cũ (ECO cũ, APG 1, PMBOK 6): Epic #145 đối chiếu toàn bộ với ECO 2026, APG 2, PMBOK 8 trước khi đưa P3 |
| Mạch nội dung | v0.1 chỉ gắn nhãn ECO (#173, D75), không đổi thứ tự trang lúc P1 ôn cuối. v0.2 xoay trục: câu chuyện Shop Áo Gió làm trục, ECO làm nhãn (#174, D74) |
| Việc còn lại, tiến độ | Milestone v0.1 trên GitHub |

## 1. Vision và Product Goal

| Mục | Nội dung |
|---|---|
| Vision | Người Việt ôn PMI-ACP hiểu Agile bằng hình, đúng theo ECO 2026, APG 2 và PMBOK 8, không cần đọc hết tài liệu gốc tiếng Anh |
| Product Goal (Release 1) | Người đọc thật đầu tiên dùng trang để ôn PMI-ACP tới kỳ thi, rồi giảng viên ôn thi góp ý được |
| Đo thành công Release 1 | P1 dùng trang trong giai đoạn ôn cuối và gửi góp ý có ghi persona. Hỏi trực tiếp: "Phần nào giúp nhất, phần nào bỏ qua?" |
| Chưa làm | Tài khoản, lưu tiến độ trên máy chủ, bản tiếng Anh |

## 2. Persona

P1 tới P3 dựng từ người thật sẽ đọc, P4 là extreme persona giả định. Trang này không ghi tên, nơi làm việc của người thật.

| Mã | Persona | Bối cảnh | Cần gì từ sản phẩm | Thiết bị |
|---|---|---|---|---|
| P1 | **Người đổi nghề sang quản lý** (người đọc thật đầu tiên) | Frontend developer, đang học song song PMP và ACP mỗi tuần 1 buổi, học xong giữa tháng 12, thi cuối tháng 12. Đích gần là Scrum Master. Từng làm design system và web app nhỏ bằng React, ít kinh nghiệm hệ thống lớn, ít làm việc với nhiều bên | Ôn nhanh trước thi. Thấy rõ chỗ PMP và ACP giống, khác nhau. Nhớ đúng thuật ngữ như đề thi | MacBook và Samsung S25+, Chrome. Chỉ dùng Staging |
| P2 | **Quản lý nhiều năm học lại cho chuẩn** | Khoảng 10 năm đi làm, từ Ruby on Rails sang fullstack JavaScript, rồi Technical Leader, Project Manager dự án gần 80 người, Section Lead gần 50 người. Học cùng P1 | Hệ thống hoá kinh nghiệm theo APG 2, PMBOK 8. Dùng hình để giải thích cho Team | MacBook, điện thoại Android |
| P3 | **Giảng viên ôn thi** | Dạy lớp PMP, ACP. Sẽ đọc để góp ý trước khi giới thiệu cho học viên | Nội dung đúng nguồn, có dẫn chứng. Hình đủ rõ để chiếu khi giảng | Laptop Windows, Chrome |
| P4 | **Extreme persona: người mới hoàn toàn** | Chưa làm dự án thật, chỉ đọc trên điện thoại | Ví dụ đời thường, hình xem được trên màn hình nhỏ | Điện thoại |

**Cách gửi góp ý**: mỗi phản hồi 1 dòng theo mẫu

`[P1 | MacBook | Hình 2.5-1] Nội dung góp ý, nguyên văn nếu có`

Phần trong `[ ]` đều không bắt buộc (D52): không ghi persona là PO; không ghi thiết bị là PO ở nhà (MacBook + màn LG); `[s23u]`, `[y700]`, `[s23u+y700]` là PO đang đọc trả lời trên thiết bị đó (Claude trả lời gọn cho màn nhỏ). Không dùng `@` (trên GitHub là gọi tên tài khoản) và `#` (trên GitHub là số issue). Không rõ persona thì ghi `[?]` kèm 1 câu mô tả người đó.

## 3. Product Backlog

Product Backlog nằm trên GitHub, không ghi ở đây nữa.

| Xem gì | Ở đâu |
|---|---|
| Bảng Kanban (Sprint) | github.com/users/manhcuongdtbk/projects/2 |
| Mọi việc | github.com/manhcuongdtbk/agile-prism/issues |
| Tiến độ từng Release | github.com/manhcuongdtbk/agile-prism/milestones |
| Lịch sử phát hành | CHANGELOG.md trong repo |

Quy ước: mỗi Epic là 1 issue nhãn `Epic`, các User Story là sub-issue của nó. Mỗi issue có nhãn loại theo Jira (`Epic`, `Story`, `Task`, `Bug`), nhãn Component (`content`, `ui`, `infra`), nhãn `feedback` nếu là góp ý của người đọc, nhãn `repeated` nếu góp ý đã nêu trước đó (D24), `regression` nếu lỗi sinh ra từ 1 bản sửa trước, `tech-debt` nếu là nợ kỹ thuật (D42), nhãn persona (`P1` tới `P4`) và milestone (`v0.1`, `v0.2`). Trạng thái chỉ nằm ở cột Status trên bảng Projects (Backlog, Ready, In progress, In acceptance, Done; In review thêm lại khi có #68, D51), không dùng nhãn. Refinement đầu mỗi Sprint: rà trùng, đã xong, thiếu Acceptance Criteria; story sắp vào Sprint có Acceptance Criteria theo 3 góc Three Amigos (nghiệp vụ, làm, kiểm).

## 4. Definition of Done
Áp cho mọi User Story trước khi phát hành:
1. `sh tools/check.sh` ra ĐẠT (luật đạt của từng script ghi ở đầu check.sh; `hl.py` kiểm quầng tô sáng ở MacBook, S23U dọc, Y700 dọc). Có sửa giao diện: `python3 tools/dev.py` (ma trận thiết bị: S23U, S25+, Y700 dọc và ngang, MacBook, Windows) mọi dòng `[]`. Trước khi làm thành phần mới: tìm trong trang và Design system xem đã có chưa (D44).
2. Đối chiếu ECO 2026, APG 2, PMBOK 8 cho mọi định nghĩa mới bằng tìm trong Project knowledge, ghi số trang (D54).
3. Ảnh chụp mọi chỗ dùng thành phần đã sửa ở MacBook 1440 và S23U dọc (384×719) đã xem: `python3 tools/shot.py SELECTOR…` (#123); ảnh ghép gửi PO trong tin báo cáo để duyệt trên điện thoại trước khi mở Development (D80).
4. Kiểm theo đường vào: thử đủ các đường người đọc đi tới chỗ đã sửa (cuộn tới, mở từ Danh mục, mở từ Glossary, tải lại trang); PR ghi rõ phần nào trình duyệt giả lập không đo được, cần PO thử máy thật (cải tiến Retro Sprint 3). Thay đổi về tải trang, chuyển trang, chuyển động: thử thêm ở mạng giả chậm (Slow 4G, có giới hạn băng thông) và CPU chậm, quay video và gửi PO kèm hướng dẫn thử (D68).
5. Quy tắc mới ghi ở đúng 1 nơi; đổi luật dùng chung thì có phép kiểm tự động cho luật đó.
6. Làm trên nhánh riêng, tạo và merge Pull request bằng `sh tools/ship.sh` (chỉ merge khi `check.sh` đạt, D70), Pull request vào `dev` có "Closes #số" (D26); issue giao diện dùng "Refs #số" và chỉ đóng khi PO xác nhận trên máy thật (D46). Tên Pull request viết được thành 1 dòng CHANGELOG. PR sửa gốc chung hoặc thay đổi lớn có review của 1 agent riêng (Opus 5.5 high, D67) trước khi merge (D53).
7. Đọc lại mọi thứ vừa tạo ra bên ngoài (issue, PR, trang, cài đặt) đúng như người khác sẽ thấy, không chỉ tin kết quả lệnh trả về.
8. Trước mỗi lần đăng Production: chủ sản phẩm mở thử bằng Chrome trên MacBook, laptop Windows và điện thoại Samsung S23 Ultra (S23U) hoặc S25+. Tablet ưu tiên Lenovo Legion Tab Y700 gen 2, rồi mới tới iPad gen 9. Chưa cần thử trình duyệt khác Chrome.

## 5. Risk của Product
| Risk | Response |
|---|---|
| Bản quyền: trang trích ý từ APG 2, PMBOK 8; cách kể lấy cảm hứng từ David McLachlan (D76) | Chỉ diễn giải, không chép nguyên văn dài. Ghi nguồn. Tài liệu ATP, David không chép chữ, hình (D77). Trước khi mở rộng ngoài nhóm nhỏ, hỏi ý kiến người hiểu luật (#29) |
| Thương hiệu PMI-ACP, PMBOK là của PMI | Ghi "không liên quan PMI" (E1.6) |
| Người đọc biết công cụ làm trang | Repo public nhưng commit không ghi công cụ, trang không nhắc tới |
| Nội dung theo kiến thức cũ (Claude nhớ theo ECO cũ, APG 1, PMBOK 6) | Tra Project knowledge trước khi viết (D54); Epic #145 rà toàn bộ |

## 6. Ubiquitous Language

Ubiquitous Language (khái niệm của Domain-Driven Design) là bộ tên gọi mà mọi người làm sản phẩm cùng dùng: mỗi thứ 1 tên, dùng giống nhau khi trao đổi, trong trang, trong tài liệu. Thuật ngữ Agile, PMI theo Glossary của trang chính (đối chiếu ECO 2026, APG 2, PMBOK 8, PMI Lexicon 5.0), không theo bảng này. Từ kỹ thuật theo nguồn chuẩn của từng mảng (mục "Từ kỹ thuật"). Claude ghi tên kỹ thuật kèm nguồn khi áp dụng (on-the-job training).

### Từ làm việc dùng tiếng Anh (D30)
Các từ sau dùng tiếng Anh khi trao đổi và trong tài liệu, vì tiếng Việt nghe gượng với chủ sản phẩm: **Release**, **Product**, **Scrum board**, **Handoff**, **Decision log**, **Internal docs**, **Feedback**, **Deploy**, **Promote**, **Sprint notes**, **Ubiquitous Language**, **Branch**, **Environment**. Gặp thêm từ tiếng Việt nghe gượng thì đề xuất đổi, chủ sản phẩm duyệt rồi thêm vào đây. Nội dung cho người đọc trên trang (bài, hình) vẫn theo quy ước nội dung.

### Nơi làm việc
| Tên gọi | Là gì | Ở đâu |
|---|---|---|
| Product | Agile Prism: thứ người đọc dùng, sống lâu dài. Không gọi là "project": theo PMBOK 8 (tr. 12, Bảng 1-1), project là sáng kiến tạm thời trong bối cảnh riêng để tạo value (temporary initiative in a unique context undertaken to create value). Mỗi Release giống 1 project nhỏ | agile-prism.pages.dev |
| Repo | Mã nguồn, issue, Pull request | github.com/manhcuongdtbk/agile-prism |
| Scrum board | Bảng GitHub Projects theo dõi issue. Không gọi là "project" | github.com/users/manhcuongdtbk/projects/2 |

### Các trang và môi trường
| Tên gọi | Là gì | Ở đâu |
|---|---|---|
| Bản đồ trực quan | Trang chính cho người đọc | `index.html` |
| Trang Sản phẩm | Trang này: Release, Persona, Product Backlog, Ubiquitous Language | `product.html`, chỉ ở Development (D37, #60) |
| Design system | Quy tắc giao diện, hành vi, mẫu sống | `design-system.html`, chỉ ở Development (D37, #60) |
| Development | Môi trường chủ sản phẩm xem sau mỗi lần merge, có đủ 3 trang. Chỉ chủ sản phẩm vào được. PO mặc định thử ở đây (D59) | `dev.agile-prism.pages.dev` (nhánh `dev`, phải đăng nhập) |
| Staging | Môi trường persona thử trước khi lên Production. Không phải môi trường cho tester | `staging.agile-prism.pages.dev` (nhánh `staging`, phải đăng nhập) |
| Production | Môi trường người đọc thật dùng, ổn định nhất, chỉ có Bản đồ trực quan | `agile-prism.pages.dev` (nhánh `main`) |

### Cách làm việc
| Tên gọi | Nghĩa | Ví dụ |
|---|---|---|
| Sprint | 1 hoặc nhiều chat liên tiếp (D81): chốt Sprint Goal, làm các issue trong Sprint Backlog (checkbox trong issue Sprint, D31), mỗi lượt góp ý là 1 vòng Review nhỏ, cuối chat Retrospective | Sprint 3 |
| Sprint Goal | 1 câu nói Sprint này phải đạt gì. Việc ngoài Sprint Goal thì tạo issue, để Sprint sau | "P1 đọc trên điện thoại không bối rối" |
| Daily Scrum | Dòng đầu mỗi câu trả lời một lượt feedback: tiến độ tới Sprint Goal, việc tiếp theo, trở ngại (D33) | "Sprint Goal 5/6 issue; tiếp: #18; trở ngại: chưa có số đo Y700" |
| Release, Release Goal | Nhiều Sprint gom lại, đưa lên Production; điều Release phải đạt, dùng để quyết làm hay dời việc | Mục 0 |
| Góp ý | Ý kiến của chủ sản phẩm hoặc người đọc, quy ước `[ ]` ở mục 2 | `[P1 \| s23u] …` |
| Handoff | Đóng sổ Sprint, kèm câu mở đầu chat mới; chat vẫn mở hỏi đáp tới khi PO nói "nghỉ" (D56) | Cuối mỗi chat |
| Refinement, Three Amigos | Rà và làm rõ Product Backlog đầu Sprint; 3 góc nghiệp vụ, làm, kiểm cùng xem 1 story (ACP) | Đầu Sprint 4 |
| Process check | Bước của handoff: so quy trình với những gì đã xảy ra, đề xuất tối đa 3 chỗ tailoring, hỏi "dùng được cho product khác không?" (D56) | Handoff |
| Đã kiểm, chưa kiểm | Khẳng định có bằng chứng, hoặc chỉ theo trí nhớ (giả thuyết) (D54) | "Đã kiểm: PMBOK 8 tr. 184" |
| Tên kỹ thuật, tên nội dung | Tên kỹ thuật (nhãn, nhánh, tag, file, trường trên bảng) dùng tiếng Anh. Nội dung cho người đọc (issue, commit, CHANGELOG, trang) dùng tiếng Việt | `feedback`, `v0.1.0` |
| Rà cùng loại | Sửa 1 góp ý thì tìm và sửa mọi chỗ giống vậy, rồi ghi quy tắc | Đổi "Lợi ích" thành Benefit, rà cả trang |
| User, persona | User là người dùng thật nói chung; persona là chân dung đại diện (P1…P4) | Mục 2 |
| Phone, tablet, laptop | Không nói thiết bị = MacBook; phone, tablet không nói chiều = cầm dọc (D43) | S23U, Y700, MacBook |
| Release notes | Ghi chú mỗi lần phát hành, tự sinh từ Pull request trên GitHub Release; CHANGELOG là bản cho người đọc | GitHub Release v0.1.3 |
| Devil's advocate | PO yêu cầu phản biện hết sức một ý | Khi PO viết "devil's advocate" |

### Từ kỹ thuật
Theo nguồn chuẩn của từng mảng: web theo **MDN**, kiểm thử theo **ISTQB Glossary**, kiến trúc theo **C4 model**. Gặp từ mới thì tra nguồn đó rồi thêm vào đúng nhóm.

| Tên gọi | Nghĩa (nguồn) | Ví dụ trong product |
|---|---|---|
| **Web (MDN)** | | |
| Viewport; Responsive, breakpoint | Vùng trang đang thấy; đổi bố cục theo độ rộng màn hình và các mốc đổi | 390px điện thoại; 760px, 1180px |
| Container query | Đổi bố cục theo độ rộng khung chứa, không theo màn hình | `.rm-wrap` của Hình 2.5-1 (#98) |
| Mask; Scroll-driven animation | Che mờ một phần phần tử; hiệu ứng chạy theo vị trí cuộn, không cần JavaScript | Mép mờ ở chỗ cuộn ngang (#116) |
| Overlay, Drawer, Tooltip, Toast | Lớp hiện đè lên trang; overlay trượt từ cạnh; chữ nhỏ khi rê chuột; thông báo nhỏ tự tắt | Glossary, Xem cả hình; "Có bản mới · Tải lại" |
| Anchor, deep link; History API; State restore | Link tới đúng 1 chỗ; ghi và đọc lịch sử back, forward; quay lại thì khôi phục trạng thái cũ | `#s4-9`; nút Quay lại; Back mở lại Glossary |
| Focus, focus-visible; Keyboard shortcut | Phần tử nhận bàn phím, viền chỉ hiện khi dùng bàn phím; phím tắt | Tab tới thuật ngữ; `/` `h` `?` `b` `f` |
| **Design system** | | |
| Design system; Component; Pattern; Design token | Bộ quy tắc và mẫu dùng chung; khối dùng lại được; cách giải lặp lại; giá trị gốc có tên | Trang Design system; Chip nguồn; `--pri`, `--pop-bg` |
| Chip, badge; Legend; Caption; Swimlane | Nhãn nhỏ bo tròn; phần giải thích ký hiệu; dòng tên dưới hình; mỗi hàng 1 đối tượng theo thời gian | Chip "APG 2"; Chú giải; "Hình 4.3-1"; Hình 5.4-1 |
| Tên thành phần của hình; Loading overlay | Khung hình, khối, quầng tô sáng, thanh điều khiển, ô kết quả, Xem cả hình…; lớp phủ lúc tải trang | Design system mục 12 |
| Visual consistency | Mọi thứ hoà thành 1 thể thống nhất về màu, khoảng cách, hành vi; bắt buộc cho cả ecosystem | Mép mờ 2 bên như nhau |
| **Kiểm thử (ISTQB)** | | |
| Test script, headless; Regression | Script tự kiểm bằng trình duyệt không giao diện; lỗi cũ quay lại hoặc sửa chỗ này hỏng chỗ khác | `geo.py`, `dev.py`; nhãn `regression` |
| Acceptance criteria; Acceptance testing | Điều kiện để story được chấp nhận; PO thử trên máy thật | Cột In acceptance |
| Review | Người khác (hoặc agent riêng) đọc thay đổi trước khi merge | Review agent (D53) |
| **Kiến trúc, cách viết mã (C4, chung)** | | |
| Single source of truth; Refactor | 1 nơi giữ 1 quy tắc; sửa cấu trúc, không đổi hành vi | `grid()`, `REFD` |
| User flow | Các bước người dùng đi qua để xong 1 việc, cũng là "đường vào" khi kiểm | Mở Glossary, tìm, bấm chip nguồn, Quay lại |

## 7. Decision log

Mỗi quyết định có ảnh hưởng lâu dài ghi 1 dòng: quyết gì, vì sao, đã bỏ phương án nào, khi nào nên xem lại. Kiểu ghi này trong nghề gọi là ADR (Architecture Decision Record). Không xoá dòng cũ: quyết định bị thay thì ghi dòng mới, dòng cũ ghi "thay bởi Dxx".

| Mã | Ngày | Quyết định | Vì sao | Đã bỏ | Xem lại khi |
|---|---|---|---|---|---|
| D01 | 22/11 | Trang tĩnh: HTML, CSS, JavaScript thuần, không framework, không bước build phức tạp | Nhanh, rẻ, ai cũng sửa được, chạy được ở mọi nơi | React, Next.js | Cần tài khoản, lưu tiến độ, nhiều ngôn ngữ |
| D02 | 22/11 | (Sửa bởi D40) Gốc đúng sai là APG 2, PMBOK 8, Scrum Guide 2020. Slide của David McLachlan chỉ là điểm khởi đầu | PMI nêu 2 tài liệu này cho kỳ thi | Bám nguyên slide | Có bản APG, PMBOK mới |
| D03 | 23/11 | Tên sản phẩm Agile Prism. Không đưa PMI, ACP, PMP vào tên | Tên tiếng Anh để sau làm bản tiếng Anh. Tên của PMI là nhãn hiệu | Nhìn Là Hiểu, Agile Unfolded, Agile Lens | Mở rộng thành hệ sinh thái |
| D04 | 23/11 | Repo public ở tài khoản cá nhân | Miễn phí nhiều tính năng. Chưa có thu nhập nên chưa cần bảo vệ mã | Repo private, organization | Có thu nhập, có người cộng tác |
| D05 | 23/11 | Giấy phép: giữ toàn quyền, không cho dùng lại | Chưa muốn chia sẻ, chưa muốn tốn thời gian về luật | MIT, Creative Commons | Trước khi phát hành rộng |
| D06 | 23/11 | Commit đứng tên chủ sản phẩm bằng email ẩn của GitHub, không ghi công cụ làm cùng. 27/11: 15 commit trên `dev` (25–27/11) lỡ có dòng đồng tác giả. PO chọn giữ commit cũ, chặn từ nay bằng hook `tools/hooks/commit-msg` (setup.sh bật) và `leak.py` kiểm commit chưa đẩy (#152) | Không lộ email thật, chưa muốn công khai cách làm | Ghi đồng tác giả | Khi cộng tác với developer |
| D07 | 23/11 | Cloudflare Pages: nhánh `main` là Production, nhánh `staging` là Staging, mỗi lần đẩy code tự đăng | Miễn phí, HTTPS sẵn, cùng 1 tên miền cho 2 môi trường | GitHub Pages (không khoá được Staging), Netlify | Cần tên miền riêng |
| D08 | 23/11 | Staging khoá bằng Cloudflare Access, đăng nhập bằng mã gửi email | Chặn thật ở máy chủ, không cần viết mã | Basic Auth (artifact không hỗ trợ), mật khẩu trong JavaScript (không an toàn) | Thêm người cộng tác cần xem Staging |
| D09 | 23/11 | (Thay bởi D37) Trang Sản phẩm, Design system chỉ có ở Staging. Production có trang 404 riêng | Người đọc không thấy trang nội bộ. Không có 404 thì Cloudflare trả trang chính cho mọi địa chỉ lạ | Chặn bằng mật khẩu | |
| D10 | 23/11 | (Thay bởi D22) 1 chat là 1 Release, 1 lượt góp ý là 1 Sprint. Release 1 kéo sang 2 chat | Giữ nhịp phát hành đều, không mất việc khi chat dài | | |
| D11 | 23/11 | Đo lượt quay lại dời sang Release 2 | Chỉ 2 người đọc, hỏi trực tiếp nhanh hơn | Bật ngay Cloudflare Web Analytics | Có người đọc thứ 3 trở đi |
| D12 | 23/11 | Chỉ hỗ trợ Chrome trong Release 1 | Mọi persona đều dùng Chrome | Thử mọi trình duyệt | Có người đọc dùng Safari, Firefox |
| D13 | 23/11 | Làm việc tập trung trên GitHub: mã ở repo, Product Backlog là Issues và sub-issue, Release là Milestone, phát hành qua Pull request `staging` → `main`. Ngừng bản xem trong chat | 1 nơi duy nhất, bảng Kanban như Jira, miễn phí với repo public | Jira, Product Backlog trên trang Sản phẩm, bản xem trong chat | Cần tính năng Jira mà GitHub không có |
| D14 | 23/11 | (Thay bởi D15) Phiên bản: Release N là vN.0.0. Trước khi đạt Release Goal là vN.0.0-beta.k. Sửa lỗi nhỏ sau đó là vN.0.k | Biết người đọc đang dùng bản nào, quay lại bản cũ được | Không đánh số | |
| D15 | 23/11 | Đánh số 0.x tới khi ra mắt công khai. Mỗi Release là 1 milestone `v0.N`, mỗi lần đăng Production tăng số cuối (`v0.1.0`, `v0.1.1`…). `v1.0.0` là lúc ra mắt công khai. Thay D14 | 0.x là quy ước phổ biến cho sản phẩm chưa ổn định, chưa ra thị trường | Bắt đầu từ v1 (D14) | Ra mắt công khai |
| D16 | 23/11 | Dùng GitHub như Jira: nhãn loại issue `Epic`, `Story`, `Task`, `Bug`, Sub-task là sub-issue, cột To Do, In Progress, In Review, Done (cột sửa bởi D21, D46, D51: Backlog, Ready, In progress, In acceptance, Done), Fix Version là milestone. Tên kỹ thuật (nhãn, nhánh, tag, file, trường) tiếng Anh, nội dung (issue, commit, CHANGELOG) tiếng Việt | Chủ sản phẩm quen Jira, không phải học mới. Chuyển sang Jira sau này gần như không phải ghép tên | Tên tiếng Việt, tầng Feature | Product phình to, Jira có giá trị rõ |
| D17 | 23/11 | 3 môi trường: Development (nhánh `dev`, nhóm làm sản phẩm), Staging (nhánh `staging`, persona thử trước), Production (nhánh `main`, ổn định nhất). Development và Staging chung 1 chính sách đăng nhập Cloudflare Access (sửa ở Sprint 1, ghi ở D27: Development tách chính sách riêng, chỉ PO) | Production phải ổn định khi có người đọc thật. Persona thử trước trên Staging | 2 môi trường | Có persona ngoài gia đình (P3): tách chính sách đăng nhập Development riêng |
| D18 | 24/11 | Phát hành 3 bước: mỗi Sprint tự đẩy Development. Chủ sản phẩm mở Sprint mới mà không phản đối gì thì tự đẩy Development lên Staging. Lên Production chỉ khi chủ sản phẩm nói "phát hành": tạo Pull request, merge, tăng số phiên bản | Tin nhắn góp ý tiếp theo chính là Sprint Review, không thêm tin nhắn. Bước người đọc thật thấy thì giữ 1 câu duyệt rõ ràng | Chủ sản phẩm duyệt mọi bước, tự đăng thẳng Production | Có người đọc ngoài gia đình |
| D19 | 24/11 | Số phiên bản gắn với code, không gắn với môi trường. Code ở Development và Staging chưa có số: gọi là "bản chưa phát hành" và nhận ra bằng mã commit. Số chỉ đặt lúc chủ sản phẩm nói "phát hành": tag + GitHub Release ghi lại lần phát hành đó. Không dùng nhãn tạm kiểu `-rc.1` | Một số chỉ ứng với đúng 1 trạng thái code. Đội 2 người không cần nhãn tạm | Mỗi môi trường 1 số riêng; nhãn `-rc` ở Staging | Có nhiều người kiểm Staging song song |
| D20 | 24/11 | Bổ sung D18: lỗi do persona đang dùng Staging báo (hiện là P1) thì sửa xong đẩy Development lên Staging ngay, không đợi đầu Sprint sau | P1 chỉ đọc Staging, lỗi của P1 cần tới tay P1 sớm | Đợi đầu Sprint | Có nhiều persona dùng Staging |
| D21 | 24/11 | Trạng thái issue chỉ nằm ở cột Status trên bảng Projects. Bỏ 2 nhãn `in progress`, `in review`. Trường Iteration chưa dùng | 1 thông tin ở 1 nơi. Sprint của mình là 1 lượt góp ý, không cố định thời gian | Giữ nhãn song song với cột | Sprint có độ dài cố định |
| D22 | 24/11 | Làm Scrum cho đúng: 1 chat là 1 Sprint, có Sprint Goal. Sprint Backlog là cột Ready (sửa bởi D31: checkbox trong issue Sprint). Retrospective cuối chat, cả chủ sản phẩm và Developers cùng nói. Release gồm nhiều Sprint. Thay D10 | Trước đây mượn vai trò Scrum nhưng nhịp giống Kanban: Sprint không cố định, không có Sprint Goal, retro 1 chiều. Dùng đúng Scrum trên chính sản phẩm là cách học ACP trực quan nhất | Gọi đúng tên là Kanban (WIP limit, Lead Time) | Có thêm người làm sản phẩm |
| D23 | 24/11 | Chống quên khi chat bị nén: Developers giữ Sprint notes (Sprint Goal, việc xong, câu hỏi chờ, quyết định chưa ghi), cập nhật sau mỗi câu trả lời. Sau mỗi lần nén thì đọc lại sổ Sprint, tài liệu bàn giao, Decision log rồi mới trả lời. Bàn giao khi xong Sprint Goal, hoặc ngay sau lần nén đầu tiên (thời điểm bàn giao thay bởi D45, D56, D60) | Nén chat làm chủ sản phẩm chờ lâu và Developers quên quyết định cũ | Để chat dài tới khi nén nhiều lần | Công cụ chat có bộ nhớ dài hơn |
| D24 | 24/11 | Cách trao đổi: mỗi câu trả lời gói trong 1 màn hình theo khung Kết quả, Cần bạn quyết, Tiếp theo; chi tiết kỹ thuật ghi vào comment issue. Câu cần quyết hỏi bằng ô trắc nghiệm có đề xuất. Góp ý nêu lại thì gắn nhãn `repeated`, retro đếm nhãn này. Mọi chữ "xong" kèm bằng chứng (link, commit, kết quả script). Cột In progress chỉ 1 issue tại 1 lúc | Câu trả lời dài làm sót ý. Không đo được góp ý bị nhắc lại. Từng báo xong khi chưa kiểm | Giữ cách trả lời cũ | |
| D25 | 24/11 | Persona không dùng GitHub của dự án. Góp ý của persona đi qua chủ sản phẩm, sau này qua #9 (góp ý ngay trên trang). Script kiểm tra vào thư mục `tools/` của repo (#25). Logo, slogan tạm dừng tới sau kỳ thi của P1. Câu tình huống kiểu đề thi để sau khi nội dung ổn (#27) | Không mặc định developer nào cũng dùng được GitHub của dự án. Còn khoảng 5 tuần trước kỳ thi, nội dung đúng là ưu tiên | P1 tự tạo issue | Có persona muốn tham gia GitHub |
| D26 | 24/11 | Mỗi issue 1 nhánh tách từ `dev`, tên `loại/số-mô-tả` (ví dụ `fix/24-xem-ca-hinh`, `task/25-tools`). Xong thì Pull request vào `dev`, thân ghi "Closes #số", Developers merge. `dev` là nhánh mặc định của repo nên merge xong issue tự đóng, thẻ tự sang Done, nhánh tự xoá. Mở Pull request thì thẻ tự sang In progress. `dev` chỉ chứa việc đã xong, nên đẩy lên Staging lúc nào cũng an toàn, kể cả khi sửa lỗi P1 (D20). Thay việc commit thẳng lên `dev` | Việc làm dở không lọt lên Staging. Sửa lỗi không bị mất khi đẩy lần sau. Bảng tự cập nhật, không phải kéo thẻ bằng Chrome | Commit thẳng `dev`; sửa thẳng `staging` | Có nhiều người làm song song |
| D27 | 24/11 | Giữ repo public tới khi có doanh thu. Thông tin kinh doanh (giá bán, đối thủ, pháp lý, chiến lược kiếm tiền) và tài liệu hạ tầng không đưa lên GitHub, chỉ để ở nơi riêng tư. Development chỉ chủ sản phẩm vào được, Staging cho chủ sản phẩm và persona. Không dùng dịch vụ trả phí; xem trang Billing của Cloudflare theo D39 | Tận dụng tính năng miễn phí của repo public (GitHub Actions không giới hạn) mà không lộ thứ có giá trị cho đối thủ. Chưa có doanh thu thì chưa chi tiền | Chuyển repo private ngay | Có doanh thu, hoặc có tính năng trả phí |
| D29 | 24/11 | Phát hành: Developers tạo tag và GitHub Release qua Chrome, bấm "Generate release notes" để ghi chú tự gom từ Pull request; chủ sản phẩm chỉ cần nói "phát hành". Đẩy Development lên Staging bằng Pull request `dev` → `staging` | Giảm việc tay của chủ sản phẩm. Xem lại được mỗi lần persona nhận những gì | Chủ sản phẩm tự tạo Release; merge thẳng không Pull request | GitHub cho phép đẩy tag qua API |
| D30 | 24/11 | Từ làm việc dùng tiếng Anh (danh sách ở mục 6). Câu lệnh của chủ sản phẩm: "release" để đưa lên Production (D18, D29), "handoff" để kết thúc chat. Từ tiếng Việt cũ ("phát hành", "bàn giao") vẫn hiểu như nhau | Tiếng Việt cho các từ này nghe gượng, làm trao đổi chậm | Dịch hết sang tiếng Việt | |
| D31 | 24/11 | Mỗi Sprint 1 issue nhãn `Sprint` (Sprint Goal, Sprint Backlog bằng checkbox, Review, Retro), đóng khi handoff. Quy trình gom về 1 chỗ: mục 8 Way of working. Sprint Backlog là checkbox trong issue Sprint, không dùng cột Ready | Lưu lịch sử Sprint, đo được tiến bộ; PO đọc quy trình ở 1 trang. Checkbox tạo được bằng API, không cần Chrome | Cột Ready (phải kéo thẻ bằng Chrome), ghi đè retro trong tài liệu handoff | |
| D32 | 24/11 | Chấp nhận repo GitHub để lộ việc dùng công cụ AI: kết nối GitHub tự gắn dòng ghi tên công cụ vào cuối mọi issue, Pull request, comment và không gỡ được qua API. Vẫn giữ: commit đứng tên chủ sản phẩm (D06), trang cho người đọc ở Production không nhắc tới công cụ (`tools/leak.py` kiểm các file Production) | Dọn tay tốn token và chậm; repo private thì mất tính năng miễn phí của repo public (D27) | Repo private; dọn qua giao diện | Bắt đầu thu phí, hoặc có đối tác xem repo |
| D33 | 24/11 | Daily Scrum mỗi lượt feedback: dòng đầu mỗi câu trả lời nói tiến độ tới Sprint Goal, việc tiếp theo, trở ngại | Scrum Guide 2020 có Daily Scrum để Developers xem tiến độ tới Sprint Goal và điều chỉnh kế hoạch. Đội không làm theo ngày; mỗi lượt feedback là nhịp tự nhiên, không tốn thêm tin nhắn | Daily Scrum mỗi ngày; không có Daily Scrum | Có thêm người làm sản phẩm, hoặc Sprint kéo nhiều ngày |
| D34 | 24/11 | Đầu Sprint dựng môi trường bằng 1 lệnh `sh tools/setup.sh`. `check.sh` đạt thì in 1 dòng mỗi script. 2 PDF chỉ chép khi Sprint có issue `content` (#54) (cách tra sách thay bởi D54, D57: `project_search` Project knowledge, hình ở Drive) | Bỏ lãng phí (Elimination of waste) đầu mỗi Sprint: lệnh rời, kết quả in dài, tài liệu không dùng tới | Giữ 5 bước rời | Có GitHub Actions (#19): đầu Sprint đọc kết quả có sẵn, không chạy lại |
| D35 | 24/11 | Bổ sung theo Scrum Guide 2020: Sprint dài tối đa 3 ngày; Sprint Planning có thêm kế hoạch "làm thế nào" (các bước cho từng issue); Sprint Review có bước sắp xếp lại Product Backlog; Retro chọn 1 cải tiến đưa vào Sprint Backlog kế tiếp | Đối chiếu Scrum Guide 2020 thấy thiếu 4 điểm này. PO đổi khi cần, Developers chủ động gợi ý | Giữ Sprint không giới hạn thời gian | Sprint thường xuyên không xong trong 3 ngày |
| D36 | 24/11 | Trả lời tiện cho mọi thiết bị: PO có thể trả lời từ điện thoại, tablet qua thông báo của Claude app. Câu trả lời ngắn, bảng tối đa 3 cột, quyết định hỏi bằng ô chọn, chi tiết để trong issue, PR. Ảnh chụp màn hình đính thẳng trong Claude app (sửa 25/11: ảnh từ phone gửi qua Telegram rồi đính trên MacBook, tới khi có #9). Về lâu dài: nút Góp ý trên trang tự kèm thông số máy (#9) | PO không phải lúc nào cũng ngồi MacBook; chép dán giữa các máy rất phiền | Chép dòng "Màn hình này" qua lại giữa các máy | Có #9 |
| D37 | 24/11 | Trang Sản phẩm, Design system chỉ ở Development, có nút chuyển trang luôn thấy. Staging giống Production (thêm nhãn môi trường), là bản sắp phát hành cho persona. Mọi môi trường trừ Production có nhãn môi trường luôn thấy (#60). Thay D09. **Chưa làm** (27/11): #60 còn mở, `build.sh` vẫn chép 2 trang lên Staging; PO xác nhận giữ D37 | Persona không cần đọc Decision log, mô tả persona. Thanh địa chỉ ẩn trên điện thoại thì không biết đang ở môi trường nào | Giữ 2 trang ở Staging | Có persona cần đọc trang nội bộ |
| D38 | 24/11 | Retro theo Scrum Guide 2020 và APG 2: nhìn lại 5 khía cạnh (cá nhân, tương tác, quy trình, công cụ, Definition of Done); có dữ liệu (cảm nhận của PO, số đo: issue xong, nhãn `repeated`, lỗi do chính Developers gây ra); tìm nguyên nhân gốc; chọn 1 cải tiến vừa sức đưa vào Sprint Backlog kế tiếp và đo kết quả của nó ở Retro sau. Cách hỏi PO: xem D55 | Hình 4.8-1 của chính Product đối chiếu nguồn thấy thiếu (#65); dùng đúng kiến thức trên chính Product | 3 câu hỏi cũ | |
| D39 | 24/11 | Cloudflare: chỉ dùng gói Free (gói Free không tự trừ tiền, vượt giới hạn thì dừng chứ không tính phí). Xem Billing khi thêm, đổi dịch vụ Cloudflare (Pages Functions, D1, Turnstile cho #9) và khi lên Production, không xem mỗi handoff. Bản xem trước chỉ build cho nhánh `dev`, `staging` (giới hạn 500 lần build mỗi tháng) | Giảm việc lặp không có giá trị, vẫn chặn rủi ro ở đúng lúc có thay đổi | Xem Billing mỗi handoff; build mọi nhánh | Thêm dịch vụ trả phí, hoặc gần chạm giới hạn build |
| D40 | 25/11 | Gốc đúng sai là ECO (Examination Content Outline) mới nhất của từng chứng chỉ cùng tài liệu ECO đó dẫn (hiện ECO 2026, APG 2, PMBOK 8; tham khảo thêm PMI Lexicon 5.0). Sửa D02 | Đề thi bám ECO, không bám 1 cuốn sách | Chỉ APG 2, PMBOK 8 | PMI ra ECO mới |
| D41 | 25/11 | Claude chủ động cải thiện skill, tài liệu, quy trình, script rồi báo PO. Việc rủi ro cao, khó đảo ngược, tốn tiền, hoặc đổi quyết định đã chốt thì escalate: hỏi PO trước | PO không muốn nhắc từng việc nhỏ, nhưng giữ quyền với việc lớn | PO duyệt mọi thay đổi | Có thêm người cộng tác |
| D42 | 25/11 | Refactor chủ động 10 tới 20% mỗi Sprint, chỉ ở chỗ đang chạm; nợ kỹ thuật ghi nhãn `tech-debt`, 3 Sprint xem lại 1 lần | Tránh tối ưu sớm mà vẫn không để nợ dồn | Sprint riêng cho refactor | Nợ kỹ thuật làm chậm Sprint |
| D43 | 25/11 | PO không nói thiết bị = MacBook; phone, tablet không nói chiều xoay = cầm dọc | Bớt hỏi lại, PO đỡ ghi | Hỏi mỗi lần | |
| D44 | 26/11 | (Sửa bởi D79: lớp chung là skill, Way of working giữ phần riêng Scrum) Quy trình dùng chung mọi product ở Internal docs, trang "Way of working" (mọi Claude Project đọc được); tài liệu handoff trong Project chỉ giữ phần riêng. Skill đặt tiền tố tên product. Thành phần giao diện mới phải dùng lại cái có sẵn | Chuẩn bị product ôn PMP; Project docs không đọc chéo được giữa các Project; Sprint 2 lạc quẻ vì tự chế thành phần | Chép quy trình sang từng Project | Có công cụ dùng chung tốt hơn Claude Docs |
| D45 | 26/11 | Kết thúc Sprint theo thứ tự: Sprint Review → Retro → PO quyết release → handoff. Không giục handoff, release khi việc còn dở | PO thấy Sprint 2 bị giục giữa chừng | Handoff ngay sau lần nén đầu tiên bất kể việc dở | |
| D46 | 26/11 | Issue giao diện chỉ đóng khi PO xác nhận trên máy thật: PR dùng "Refs #số", thẻ chờ ở cột In acceptance (tên đầu tiên "Chờ PO thử", đổi 26/11 cho hợp các cột tiếng Anh) | Trình duyệt giả lập khác máy thật (thanh cuộn Android, timeline cuộn); Sprint 2 đóng issue rồi PO báo lại | Đóng khi merge | Có #68 tự chuyển thẻ |
| D47 | 26/11 | Góp ý ngoài Sprint Goal mà không chặn người đọc thật: chỉ ghi issue, gom sửa 1 lượt | Giữ tập trung vào Sprint Goal | Sửa ngay mọi góp ý | |
| D48 | 26/11 | Chuyển `san-pham.md` vào repo (#70), sửa bằng Pull request | 1 nơi, có lịch sử, review được | Giữ trong Project docs | Xong 02/12 (#70): `docs/product.md`, `product.html` sinh bằng `tools/mkprod.py`, `check.sh` (prod) báo khi quên sinh lại. Dòng đánh dấu riêng không đưa lên repo (D27), chuyển về tài liệu bàn giao trong Project; `prod.py` báo LỖI nếu dấu riêng xuất hiện trong file này |
| D49 | 26/11 | Sustainable pace: mỗi Sprint chốt giờ dừng trong ngày lúc Sprint Planning (Sprint 4 ngoại lệ PO chọn: D72) | Nhịp bền vững (ACP: sustainable pace) | Không giới hạn | |
| D50 | 26/11 | #9 làm theo hướng 2: ô góp ý trên trang, lưu bằng Cloudflare Free, góp ý thành issue `feedback`; khoảng 2 Sprint | P1 góp ý trực tiếp, PO không phải chuyển lời | Form ngoài, email | |
| D51 | 26/11 | Board bỏ cột In review (Developers tự merge, chưa có bước review riêng); thêm lại khi #68 có Actions tự chuyển thẻ (mở PR → In review) | Cột luôn trống là thừa; chuyển thẻ bằng Chrome tốn công | Giữ cột trống | Xong #68 |
| D52 | 27/11 | Quy ước ký hiệu đầu tin của PO bằng `[ ]` (mục 2): `[s23u]`, `[y700]`, `[P1]`, ghép được; không ghi = PO ở nhà. Không dùng `@`, `#` | `@` thành gọi tên tài khoản GitHub khi chép góp ý vào issue; `#` là số issue; `[ ]` đã có trong mẫu góp ý | `@P1`, `@nhà` | |
| D53 | 26/11 | Review code bằng 1 agent riêng (chưa xem quá trình làm) trước khi merge, chỉ cho PR sửa gốc chung hoặc thay đổi lớn; chạy nền, làm việc khác trong lúc chờ (model: D67) | Sprint 3: 4 lần review lần nào cũng bắt được lỗi do bản sửa gây ra (9 lỗi, 1 chặn merge). Mỗi lần khoảng 55–97 nghìn token, gói Pro có hạn | Review mọi PR; không review | PO nâng gói Claude |
| D54 | 27/11 | Tách "đã kiểm" (kèm bằng chứng) và "chưa kiểm" (theo trí nhớ). Kiến thức PMP, ACP luôn tra Project knowledge trước, ghi số trang. Khả năng của Claude chỉ khẳng định sau khi thử thật | Sprint 3 có 3 khẳng định sai khi chưa kiểm (xem hình trong sách, Dot voting theo PMBOK, "giống từng pixel") | Tin giọng điệu chắc chắn | |
| D55 | 27/11 | Hỏi PO: luôn kèm lựa chọn có đề xuất, không hỏi mở "còn gì?". Retro hỏi nhiều lượt: lượt 1 chọn cái nhất, lượt 2 chọn nhiều phần còn lại, lượt nào chọn hết thì thêm lượt với lựa chọn mới. Theo Nominal group (PMBOK 8 tr. 184) và kiểu diverge/converge | Câu hỏi mở khó trả lời trên phone; chỉ hỏi "nhất" thì mất các ý còn lại | Chỉ hỏi cái nhất | |
| D56 | 27/11 | Handoff là đóng sổ; chat vẫn mở hỏi đáp tới khi PO nói "nghỉ", gì chốt sau ghi vào issue Sprint kế. Handoff có process check (tối đa 3 chỗ tailoring, câu hỏi cho ecosystem), đo token (`explain-usage`), mục tự kiểm trả lời sẵn các câu PO hay hỏi. Chat vừa bị nén thì báo ngay ở dòng đầu câu trả lời kế | PO vẫn muốn hỏi sau handoff và phải hỏi "đã gọn chưa" | Kết thúc chat ngay sau handoff; agent theo dõi quy trình liên tục (tốn token) | PO nâng gói: scheduled task hằng tuần |
| D57 | 27/11 | (Sửa bởi D77) Bản gốc APG 2, PMBOK 8 giữ trên Google Drive. Project knowledge chỉ lưu chữ của PDF hơn 100 trang (để tìm), PDF ngắn (ECO 2026, Lexicon) lưu bản gốc. Cần hình trong sách thì lấy bản gốc trên Drive | Claude chỉ xử lý chữ với PDF từ 101 trang (support.claude.com); Project có giới hạn dung lượng | Cắt sách thành nhiều phần ≤100 trang | Bàn tổ chức Drive ở Epic Mạch nội dung |
| D58 | 26/11 | Bảo vệ nhánh `staging`, `main`: cấm xoá, cấm force push, không bắt review | GitHub tự xoá nhánh `staging` khi merge PR release v0.1.1 | Release bằng nhánh tạm; tắt tự xoá nhánh | |
| D59 | 26/11 | PO mặc định thử trên Development; cần thử ở nơi khác thì Claude nhắc rõ. Link "Cần thử trên máy thật" trỏ Development | PO xem ngay sau mỗi merge | Thử trên Staging | |
| D60 | 27/11 | Handoff đối chiếu có bằng chứng: Sprint notes ghi cột "Ghi vào đâu" cho mỗi quyết định (1 dòng 1 nơi); handoff trả bảng đối chiếu mỗi dòng 1 link hoặc trích dẫn ở nơi đích; 1 agent chưa xem quá trình làm kiểm Sprint notes với nơi đích và dòng cũ trái quyết định mới; Retro đếm chỗ sót PO tìm ra sau handoff (đích 0). Tách chat handoff chỉ khi chat Sprint có nguy cơ bị nén | Handoff Sprint 3 sót 7 chỗ, cả 7 không do nén mà do không có bước kiểm độc lập với trí nhớ của Claude | Luôn tách chat handoff (chỉ bỏ nguy cơ nén, không bắt được lỗi gốc) | Retro Sprint 4 còn chỗ sót |
| D61 | 27/11 | Chỉ trích PMI Lexicon 5.0. Bản 4.0 giữ trong Project knowledge chỉ để so khác biệt (thuật ngữ đổi chữ, đổi tên, bị bỏ) cho #145; xoá khi #145 xong | Tìm trong Project trả bản 4.0 lên trước, Claude đã trích nhầm (benchmarking: 4.0 "best practices", 5.0 tr. 3 "good practices") | Xoá 4.0 ngay (mất nguồn để so); giữ hẳn không quy tắc | #145 xong |
| D62 | 27/11 | Chat Sprint và chat bên lề không chạy song song: chat bên lề chạy sau chat Sprint | Opus thinking cao đốt session limit nhanh; PO chấp nhận chờ | Chạy song song | PO nâng gói Claude |
| D63 | 27/11 | (Sửa bởi D79: Claude đặt mặc định, không hỏi) Trước khi tạo agent (trong chat, review, kiểm) hoặc mở chat mới: Claude gợi ý model và mức thinking, kèm lý do và ước token, để PO chọn. Mọi chỗ nói model ghi "tên model + mức thinking" (ví dụ Opus 5.5 high). Áp cả cho review của D53 (review: sửa bởi D67, mặc định Opus 5.5 high, không hỏi mỗi lần) | Cùng model khác mức thinking cho kết quả rất khác. Benchmark 27/11 đọc lại chat Sprint 2: Opus 5.5 high ra 65 quyết định, khoảng 390 nghìn token; Sonnet 5.5 (theo phiên, chưa đo được) ra 43, khoảng 158 nghìn | Claude tự chọn rồi phải chạy lại | Có benchmark mới, hoặc PO đổi gói |
| D64 | 27/11 | (Sửa bởi D79: Claude đặt model, không hỏi) Chat bên lề có sửa tài liệu hoặc code: cuối chat có 1 agent kiểm độc lập như handoff (hỏi PO chọn model, mức thinking trước). Mở rộng D60 | Chat rà soát 27/11 dù chưa bị nén vẫn sót 11 chỗ agent bắt được | Chỉ kiểm ở handoff Sprint | |
| D65 | 27/11 | Thiết lập làm việc mặc định từ Sprint 4: mỗi product 1 Space (màn hình ảo macOS) riêng; Agile Prism: nửa trái Claude mac app, nửa phải Chrome có tab Development và DevTools | Bớt chép, đính ảnh giữa các app | Chrome split view, nửa trái Claude web app | Retro Sprint 4: 0 lần phải chép, đính ảnh, giữ |
| D66 | 28/11 | Lớp phủ đang tải cả trang: luôn đục; mở trang, rời trang thì chờ 150 ms (tính từ lúc bắt đầu chuyển trang) mới hiện; đã hiện thì giữ ít nhất 400 ms; bản đồ nhỏ chạy liền qua 2 trang; quay lại từ bộ nhớ đệm thì gỡ ngay. Chi tiết ở Design system mục Đang tải (#139) | PO thử máy thật 5 lượt: khựng, chạy lại 2 lần, nháy, chỉ có chữ khi mạng chậm. Chờ trước rồi giữ tối thiểu là cách hay dùng cho chỉ báo đang tải | Lớp phủ trong 92% có blur; hiện ngay; bỏ lớp phủ khi chuyển trang | Người đọc báo chậm; #169 (giảm chuyển động) |
| D67 | 28/11 | Review gốc chung mặc định Opus 5.5 high, không hỏi PO mỗi lần (sửa D63 cho review); chỉ hỏi khi định dùng model khác (sửa bởi D79: đổi model thì ghi 1 dòng lý do, không hỏi) | Benchmark 28/11 trên 2 diff #139: Opus bắt 3 lỗi chặn, Sonnet 5.5 medium bắt 1 (xếp nhẹ hơn) và sót 2; Sonnet chỉ ít token hơn khoảng 25%, nhanh gấp 3–4 lần, có tìm ra 1 lỗi Opus sót (#169) | Lần 2 trở đi dùng Sonnet (đề xuất Retro, bỏ sau benchmark); Opus và Sonnet song song | Có thêm số đo, hoặc PO đổi gói |
| D68 | 28/11 | Thay đổi về tải trang, chuyển trang, chuyển động: trước khi nhờ PO thử, giả mạng chậm (Slow 4G có giới hạn băng thông) và CPU chậm, quay video, gửi PO video làm bằng chứng. Vào Definition of Done mục 4 | #139 cần 5 lượt PO thử, 4 lượt chưa đạt: trình duyệt không giao diện trên máy chủ cục bộ không có độ trễ mạng. Video phát được trong Claude mac app (PO thử 28/11) | Chỉ đo trạng thái bằng script | |
| D69 | 28/11 | (Sửa bởi D80: gộp vào 1 dòng đầu) Đầu mỗi lượt góp ý và đầu handoff: báo thời gian dự kiến 3 điểm (nhanh nhất / thường / lâu nhất, Multipoint estimating của PMBOK 8), hỏi hết câu cần hỏi ngay, rồi báo "Hỏi xong"; câu mới phát sinh gom vào cuối lượt | PO phải ngóng chờ, không yên tâm làm việc khác; mỗi lượt #139 mất 36–60 phút | Hỏi giữa chừng khi gặp | |
| D70 | 28/11 | Tạo và merge Pull request bằng `sh tools/ship.sh`: chỉ khi `check.sh` thoát đạt mới đẩy, tạo PR, merge | Sprint 4 merge PR #160 khi `check.sh` báo LỖI: lệnh nối `\| tail -1 &&` không dừng khi lỗi | Đọc kết quả bằng mắt | Có GitHub Actions chạy check (#19) |
| D71 | 28/11 | Thông báo GitHub "PR đã merge" mà không có việc cần làm: trả lời tối đa 1 dòng (sửa quy tắc "không trả lời riêng") | Hệ thống buộc phải có câu trả lời cho mỗi thông báo: Sprint 4 có 6 lần | Không trả lời | Công cụ cho phép bỏ qua thông báo |
| D72 | 28/11 | Chat Sprint dùng Opus 5.5 high (thay medium); Sprint 5 quay lại chốt giờ dừng (D49), Sprint 4 là ngoại lệ PO chọn | Retro Sprint 4: kỳ vọng ít lượt PO thử chưa đạt; Sprint 4 chạy tới 4 giờ sáng | Giữ Opus 5.5 medium | Retro Sprint 5: so số lượt PO thử chưa đạt, token (Retro Sprint 5: chưa kết luận, chờ phép so Opus 5.5 high với medium ở Jira CPB-91) |
| D73 | 28/11 | Góp ý giao diện, thẩm mỹ: liệt kê ngay từ đầu các cách làm phổ biến (kèm cái được, cái mất) để PO chọn 1 lần trước khi sửa; thay đổi gốc chung thì cho 1 agent phản biện hướng sửa trước khi viết code | #139: độ đục, chờ 150 ms, giữ 400 ms, bản đồ nhỏ chạy liền thành 4 lượt thử riêng | Sửa từng điểm theo góp ý | |
| D74 | 28/11 | Mạch Agile Prism (và mẫu cho ecosystem): câu chuyện Shop Áo Gió làm trục cuộn trang, chạy theo vòng Sprint (không kể thẳng); mỗi mục có nhãn domain/Task ECO, có cửa "Ôn theo ECO"; màn cuối Enterprise Agility (nhiều Team, portfolio, xMO, DevOps/DORA); Phụ lục chỉ để tra cứu, kiến thức chia về các màn. Khung chi tiết ở #174 (chờ thảo luận); chốt khung trước, rồi #145 rà nội dung theo khung | ATP (Atoha) đã theo ECO, P1 đã học xong; trục câu chuyện bổ sung phần lớp học thiếu. PMBOK 8 tr. 9 Bảng 2-1 cũng ghép 2 trục; ECO đổi thì chỉ đổi nhãn. ACP ECO 2026 tr. 5 nhấn Enterprise Agility, trang có 0 lần. Phụ lục lớn nhất trang (khoảng 96 KB). Rà #145 trước khung thì phải rà 2 lần | ECO làm trục; 2 cửa ngang nhau (tốn công nhất); Enterprise Agility ở Phụ lục | Tài liệu ATP, David có đủ trên Drive (đạt 28/11: chat bên lề #174 xem lại); P1 thi xong |
| D75 | 28/11 | v0.1 chỉ gắn nhãn ECO (#173), không đổi thứ tự trang; xoay trục theo D74 ở v0.2 | P1 thi cuối tháng 12, không sửa lớn lúc P1 ôn cuối | Xoay trục ngay | P1 thi xong |
| D76 | 28/11 | Agile Prism không còn là bản mở rộng slide của David McLachlan: nội dung là của product trong ecosystem, bỏ phân biệt "trong slide / ngoài slide" (#175); David chỉ là nguồn cảm hứng cách kể (tầng 3, D77). Sửa D02 phần "điểm khởi đầu" | Slide chỉ là nguồn cảm hứng ban đầu; gốc đúng sai đã là ECO 2026, APG 2, PMBOK 8 (D40) | Giữ dấu "Ngoài slide" | Hỏi người hiểu luật (#29) |
| D77 | 28/11 | Kho tri thức của ecosystem là thư mục Google Drive "Ecosystem" (organizational knowledge repositories, thuộc OPA: PMBOK 8 tr. 20–21); không tải thêm nguồn vào Project knowledge. Quy tắc ở Way of working, mục "Kho tri thức": phạm vi chỉ trong Ecosystem và đích các lối tắt, không tìm trên toàn Drive; chỉ đọc (ngoại lệ #176); lần đầu mở thư mục hỏi PO; nguồn người khác viết để chung, đầu ra của ecosystem để riêng; thư mục `10`, `19`, `20 PMI ATP/ACP`, `/PMP`, `30`, `40`, `50`; tên `<Nguồn> - <Tên> - <Phiên bản>`; thứ bậc 3 tầng (1: ECO, APG 2, PMBOK 8 kèm errata, Lexicon 5.0; 2: PMI ATP; 3: David, ghi hình lớp Atoha); configuration management so id và `modifiedTime` (Lexicon 5.0 tr. 5); Claude Docs giữ tài liệu sống, Drive giữ file gốc. Danh mục nguồn: Knowledge register. Sửa D57 | Project knowledge không đọc chéo giữa các Claude Project (D44); Drive connector đọc được PDF, Sheet, phụ đề (đã thử 28/11). Chat bên lề 28/11 tự tìm trên cả Drive của PO đúng lúc PO đang tải lên dở | Tài khoản Google riêng; không dùng connector; thư mục `00 Uploading`; chép tài liệu vào Ecosystem | Cần chia sẻ ra ngoài (D28); có product thứ 2 |
| D78 | 28/11 | Quy tắc bền (chi tiết ở Way of working, mục "Tự động hoá và quy tắc bền"): quy tắc chốt trong 1 chat ghi ngay vào nơi mọi chat đọc (Way of working, skill); nói làm thì làm ngay trong lượt, không được thì tạo issue ngay; không chép nội dung GitHub vào chat, chỉ đưa link; connector không làm được thì thử trình duyệt trước khi giao việc tay cho PO; chỉ báo xong sau khi kiểm cả phần PO làm tay; báo sớm khi chat dài, trước khi bị nén; "chưa kiểm" chỉ khi thật sự không làm được trong lượt | Chat sau có thể bắt đầu như mới nếu quy tắc chỉ nằm ở comment issue; việc hứa để sau thường làm sai hoặc không làm; chép GitHub vào chat tốn token và làm PO phải đổi qua lại | Chỉ ghi ở comment issue Sprint | |
| D79 | 02/12 | Quy tắc làm việc chung của tài khoản (skill `lam-viec-voi-ai`) là lớp 1 cho mọi product; Way of working chỉ giữ phần riêng Scrum, chỗ trùng trỏ về skill. Model, mức thinking của agent: Claude đặt mặc định, ghi 1 dòng lý do, không hỏi PO (sửa D63, D64 phần "để PO chọn"; sửa D44). Review gốc chung vẫn Opus 5.5 high (D67); kiểm cuối chat theo phép kiểm của skill dùng Opus 5.5 medium (đo 02/12: bắt nhiều lỗi thật nhất, ít báo nhầm nhất). Nơi duyệt giữ D59: Development trước, đạt thì lên Staging | 2 lớp cùng tự nhận là quy tắc chung, va nhau 9 chỗ (rà 02/12); PO muốn "Claude đặt mặc định, PO chỉ phản đối" | Giữ Way of working là lớp chung; hỏi model mỗi agent | Sau phép so Opus high với medium cho chat chính |
| D80 | 02/12 | Cắt quy trình: (1) dòng đầu mỗi lượt gộp Daily Scrum (D33), estimate 3 điểm (D69), đánh giá trước khi làm thành 1 dòng, ví dụ `#156 · 2/4 · tiếp: skill khởi tạo · trở ngại: chưa có tên · 20/30/45 phút · làm`; (2) agent kiểm lúc handoff chỉ chấm quyết định mới và phần đã sửa, Opus 5.5 medium; (3) ảnh `shot.py` gửi PO trong tin báo cáo (Definition of Done mục 3). Way of working bỏ dòng trùng skill làm việc chung | PO đọc 1 dòng trên điện thoại; agent kiểm 02/12 tốn khoảng 102 nghìn token và vẫn bắt lỗi chặn; bớt 1 lần mở Development | Thêm ảnh 390px và 768px (S23U 384px đã gần 390px); cắt Sprint notes, Decision log (đang bắt lỗi: D60) | Retro Sprint 6 |
| D81 | 02/12 | Retro Sprint 5: (1) câu mở đầu chat Sprint ghi sẵn "Cho phép add_repo push manhcuongdtbk/agile-prism" để bộ kiểm chế độ Auto có xác nhận của PO ngay từ tin đầu; (2) Sprint quá 3 ngày (D35) thì chat đầu tiên trong Project, bất kể loại, handoff Sprint trước rồi mới làm việc khác, việc dở dời Sprint sau; (3) Sprint Planning tách phần phụ thuộc quyết định chưa chốt thành issue riêng, Sprint Backlog chỉ nhận phần làm được ngay. Sprint 5 không release: v0.1.4 gộp #175 với #173 | Sprint 5 kéo 5 ngày vì chat CPB-91 chen giữa; #156 bị tên ecosystem (#184) chặn cả Sprint; bộ kiểm chặn quyền push 2/2 chat 02/12, mỗi lần tốn PO 1 lượt bấm | Release v0.1.4 ngay (chỉ 1 thay đổi nhỏ, P1 đã có trên Staging); đưa #180 vào Sprint 6 (Sprint đã đầy) | Retro Sprint 6: đếm lần bị chặn push, Sprint có đúng 3 ngày |

## 8. Way of working

Cách nhóm làm Product theo Scrum. Đây là chỗ duy nhất mô tả quy trình riêng của Agile Prism (phần dùng chung: skill làm việc chung của tài khoản là lớp 1, trang Way of working trong Internal docs giữ phần riêng Scrum, D79); Decision log chỉ ghi lý do của từng thay đổi.

<div style="overflow-x:auto"><svg viewBox="0 0 1148 80" style="width:100%;min-width:900px;height:auto" role="img" aria-label="Luồng làm việc"><defs><marker id="wa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6e727c"/></marker></defs><rect x="1" y="14" width="148" height="52" rx="8" fill="#f9d3e0" stroke="#d6457a" stroke-width="1.5"/><text x="75.0" y="37" text-anchor="middle" font-size="14" font-weight="600" fill="#2b2d33">Feedback</text><text x="75.0" y="55" text-anchor="middle" font-size="12" fill="#4b4f58">PO, P1</text><path d="M150 40h12" stroke="#6e727c" stroke-width="1.5" marker-end="url(#wa)"/><rect x="165" y="14" width="148" height="52" rx="8" fill="#f9d3e0" stroke="#d6457a" stroke-width="1.5"/><text x="239.0" y="37" text-anchor="middle" font-size="14" font-weight="600" fill="#2b2d33">Issue</text><text x="239.0" y="55" text-anchor="middle" font-size="12" fill="#4b4f58">Product Backlog</text><path d="M314 40h12" stroke="#6e727c" stroke-width="1.5" marker-end="url(#wa)"/><rect x="329" y="14" width="148" height="52" rx="8" fill="#f9d3e0" stroke="#d6457a" stroke-width="1.5"/><text x="403.0" y="37" text-anchor="middle" font-size="14" font-weight="600" fill="#2b2d33">Sprint Planning</text><text x="403.0" y="55" text-anchor="middle" font-size="12" fill="#4b4f58">issue Sprint</text><path d="M478 40h12" stroke="#6e727c" stroke-width="1.5" marker-end="url(#wa)"/><rect x="493" y="14" width="148" height="52" rx="8" fill="#f9d3e0" stroke="#d6457a" stroke-width="1.5"/><text x="567.0" y="37" text-anchor="middle" font-size="14" font-weight="600" fill="#2b2d33">Branch + PR</text><text x="567.0" y="55" text-anchor="middle" font-size="12" fill="#4b4f58">vào dev</text><path d="M642 40h12" stroke="#6e727c" stroke-width="1.5" marker-end="url(#wa)"/><rect x="657" y="14" width="148" height="52" rx="8" fill="#f9d3e0" stroke="#d6457a" stroke-width="1.5"/><text x="731.0" y="37" text-anchor="middle" font-size="14" font-weight="600" fill="#2b2d33">Development</text><text x="731.0" y="55" text-anchor="middle" font-size="12" fill="#4b4f58">PO review</text><path d="M806 40h12" stroke="#6e727c" stroke-width="1.5" marker-end="url(#wa)"/><rect x="821" y="14" width="148" height="52" rx="8" fill="#f9d3e0" stroke="#d6457a" stroke-width="1.5"/><text x="895.0" y="37" text-anchor="middle" font-size="14" font-weight="600" fill="#2b2d33">Staging</text><text x="895.0" y="55" text-anchor="middle" font-size="12" fill="#4b4f58">P1 dùng</text><path d="M970 40h12" stroke="#6e727c" stroke-width="1.5" marker-end="url(#wa)"/><rect x="985" y="14" width="148" height="52" rx="8" fill="#f9d3e0" stroke="#d6457a" stroke-width="1.5"/><text x="1059.0" y="37" text-anchor="middle" font-size="14" font-weight="600" fill="#2b2d33">Production</text><text x="1059.0" y="55" text-anchor="middle" font-size="12" fill="#4b4f58">khi &quot;release&quot;</text></svg></div>

### Vai trò
| Vai trò | Ai | Làm gì |
|---|---|---|
| Product Owner | Chủ sản phẩm | Chốt Sprint Goal, ưu tiên Product Backlog (sắp thứ tự trên Scrum board bất cứ lúc nào), duyệt quyết định, nói "release" |
| Developers | Nhóm phát triển | Làm Increment, giữ quy trình, đề xuất cải tiến. Tự thao tác GitHub, Cloudflare; chỉ nhờ PO ở mật khẩu, passkey, thanh toán, quyết định |
| Scrum Master | Chưa có người riêng | Developers tự giữ quy trình; retro 2 chiều và process check thay phần đứng ngoài nhắc |
| Stakeholder | Persona P1 (đang dùng Staging), P3 sau này | Dùng Product, gửi feedback qua PO |

### Event
| Event | Khi nào | Làm gì | Ghi ở đâu |
|---|---|---|---|
| Sprint | 1 hoặc nhiều chat liên tiếp, tối đa 3 ngày (D35); quá hạn thì chat đầu tiên trong Project handoff trước (D81) | Đạt 1 Sprint Goal | Issue nhãn `Sprint` |
| Refinement | Đầu Sprint, trước Planning | Rà trùng, đã xong, thiếu Acceptance Criteria; Three Amigos cho story sắp vào Sprint | Issue, comment |
| Sprint Planning | Đầu chat, sau `sh tools/setup.sh` (D34) | Đọc thứ tự Product Backlog PO đã xếp trên Scrum board (Chrome, tới khi có #68); Developers đề xuất Sprint Goal, việc và kế hoạch làm thế nào cho từng việc (D35), phần chờ quyết định chưa chốt tách thành issue riêng (D81), PO chốt; chốt giờ dừng (D49) | Issue Sprint: Sprint Goal, Sprint Backlog (checkbox nối tới issue) |
| Daily Scrum | Dòng đầu mỗi câu trả lời một lượt feedback (D33) | Developers nói tiến độ tới Sprint Goal, việc tiếp theo, trở ngại | Câu trả lời trong chat, Sprint notes |
| Vòng Review nhỏ | Mỗi lượt feedback trong chat | Sửa, merge vào `dev`, PO xem Development | Pull request, comment issue |
| Sprint Review | Cuối Sprint, và khi P1 dùng Staging | PO xem kết quả, P1 dùng thật; sắp xếp lại Product Backlog (D35), giữ thứ tự PO đã xếp trên Scrum board | Issue Sprint, mục Kết quả |
| Sprint Retrospective | Trước handoff | Theo D38, D55: 5 khía cạnh, dữ liệu, nguyên nhân gốc; hỏi PO nhiều lượt; đo kết quả cải tiến Sprint trước; chọn 1 cải tiến đưa vào Sprint Backlog kế tiếp | Issue Sprint, mục Retro |
| Handoff | Sau Sprint Review, Retro và quyết định release của PO (D45); việc đang dở làm xong trước | Cập nhật tài liệu, process check, đo token, đóng issue Sprint, câu mở đầu chat mới, mục tự kiểm (D56) | Project docs, Internal docs (Way of working phần Scrum, D79) |

### Artifact
| Artifact | Ở đâu | Cam kết |
|---|---|---|
| Product Backlog | Issues, Scrum board | Product Goal (mục 1) |
| Sprint Backlog | Checkbox trong issue Sprint | Sprint Goal |
| Increment | Branch `dev` → Development | Definition of Done (mục 4) |

### Luồng code và environment
| Bước | Ai | Tự động |
|---|---|---|
| `sh tools/setup.sh` đầu Sprint (D34) | Developers | Git user, Playwright, font, chạy check.sh |
| Mỗi issue 1 branch `loại/số-mô-tả`, Pull request vào `dev` có "Closes #số" (issue giao diện: "Refs #số", D46) | Developers | Mở PR: thẻ sang In progress. Merge: issue đóng, thẻ sang Done, branch tự xoá, Cloudflare deploy Development |
| `dev` → `staging` bằng Pull request | Developers, khi PO mở Sprint mới không phản đối, hoặc ngay khi sửa xong lỗi P1 báo | Cloudflare deploy Staging |
| `staging` → `main` bằng Pull request, tag, GitHub Release | Developers, khi PO nói "release" | Cloudflare deploy Production; Release notes tự gom từ Pull request; `staging`, `main` được bảo vệ (D58) |
| `sh tools/check.sh`; sửa giao diện thì thêm `python3 tools/dev.py`, `tools/shot.py`, kiểm theo đường vào, video mạng chậm khi có chuyển cảnh (D68) | Developers, trước mỗi Pull request | `sh tools/ship.sh` chạy check.sh, chỉ đạt mới tạo PR và merge (D70); chưa có GitHub Actions (#19, #68) |

### Quy tắc trao đổi
Theo D24, D36: mỗi câu trả lời gói trong 1 màn hình điện thoại, bảng tối đa 3 cột, mở đầu bằng 1 dòng gộp Daily Scrum, estimate 3 điểm, đánh giá trước khi làm (D80); trả lời các câu hỏi trước rồi mới làm việc dài; câu cần quyết hỏi bằng ô chọn có đề xuất (D55); mọi chữ "xong" có bằng chứng, tách đã kiểm và chưa kiểm (D54); kiến thức PMP, ACP ghi tên kỹ thuật kèm nguồn và số trang; WIP 1 issue ở In progress; từ làm việc dùng tiếng Anh (D30); quy ước `[ ]` đầu tin (D52). Thông báo GitHub "PR đã merge" mà không có việc cần làm thì trả lời tối đa 1 dòng (D71). Đầu mỗi lượt: dự kiến 3 điểm, hỏi hết rồi báo "Hỏi xong" (D69).
