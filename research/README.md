# 📈 Thị trường việc làm Data & AI tại Việt Nam 2026

<p align="center">
  <a href="../README.md"><img src="https://img.shields.io/badge/Trang_chủ-Home-orange?style=for-the-badge" alt="Trang chủ"></a>
  <a href="./README.en.md"><img src="https://img.shields.io/badge/Language-English-red?style=for-the-badge" alt="English"></a>
</p>

> Mình thu thập hơn 10.000 tin tuyển dụng từ tháng 3/2026 đến đầu 2027, rồi đếm xem nhà tuyển dụng thật sự cần gì. Các roadmap trong repo dùng số liệu ở đây để đối chiếu.

<!-- -->

> 💬 **Góc nhìn cá nhân:** Cách phân nhóm và nhận xét ở đây là của bản thân mình, không đại diện cho tất cả mọi quan điểm. Nếu thấy lệch so với góc nhìn của bạn thì vui lòng bỏ qua nhé, haha 😄

## Năm điều đáng nhớ

1. **AI Engineer và Data Engineer chiếm 45% số tin.** Data Analyst đứng thứ ba với 16%.
2. **Cửa cho người mới hẹp.** Intern, Fresher và Junior cộng lại chỉ khoảng 14% số tin xác định được cấp. Riêng Data Analyst là 20%.
3. **Đừng tin nhãn "Fresher".** 82% tin gắn nhãn này và có ghi số năm lại đòi từ 2 năm kinh nghiệm.
4. **SQL là vé vào cửa của mọi nghề phân tích.** DA, BI, BI Engineer, AE và DE đều có từ 76% tin trở lên nhắc tới SQL.
5. **Lương trần công bố ở Senior:** trung vị 40 triệu cho nhóm DA/BI và 60 triệu cho nhóm DE/AE/BI Engineer. Chỉ khoảng 12% tin có ghi lương.

## 1. Dữ liệu từ đâu ra?

![Các bước làm sạch dữ liệu](./images/vi/01-funnel.svg)

**Cách đọc:** mỗi thanh là số tin còn lại sau một bước. Số màu xám là lượng tin bị bỏ ở bước đó.

- Nguồn: 93% từ LinkedIn, còn lại từ JobOKO, CareerViet, VietnamWorks, CareerLink, TopDev và trang công ty.
- Tin trùng là tin có cùng tiêu đề, công ty và địa điểm. Mình giữ bản mới nhất.
- 97 tin đăng ở Việt Nam nhưng làm việc ở Bangkok, Malaysia… bị loại.
- 467 tin "Khác" gồm gán nhãn dữ liệu, DBA, nghiên cứu thị trường, quản trị và chất lượng dữ liệu. Các biểu đồ sau mục 2 không tính nhóm này.

## 2. Nghề nào được tuyển nhiều?

![Số tin theo nhóm nghề](./images/vi/02-roles.svg)

**Cách đọc:** số đậm là số tin, số xám là tỷ trọng trên 7.140 tin. Mỗi tin chỉ thuộc một nhóm, xếp theo tiêu đề. ([roles.csv](./data/roles.csv))

- **Title "Analytics Engineer" (88 tin) và "BI Engineer" (28 tin) rất hiếm.** Nếu bạn theo hai hướng này, hãy tìm cả "Data Engineer" và "BI Developer", rồi đọc JD để lọc.
- Business Analyst nằm trong dữ liệu vì hay được xếp chung, nhưng công việc chủ yếu là phân tích nghiệp vụ.

## 3. Hà Nội hay TP.HCM?

![Tỷ trọng theo thành phố](./images/vi/03-cities.svg)

**Cách đọc:** mỗi hàng là 100% số tin của một nhóm nghề. ([cities.csv](./data/cities.csv))

- Hai thành phố gần ngang nhau ở nhóm AI, Data Engineer và Data Scientist.
- Business Analyst nghiêng về Hà Nội (57%). BI Analyst/Developer và Analytics Engineer nghiêng về TP.HCM (63–64%).

## 4. Nhà tuyển dụng cần kỹ năng gì?

![Bảng nhiệt kỹ năng theo nhóm nghề](./images/vi/04-skills.svg)

**Cách đọc:** dò theo cột để xem một nghề cần gì, dò theo hàng để xem một kỹ năng dùng được ở đâu. Ô ghi 76 nghĩa là 76% tin của nhóm đó có nhắc tới kỹ năng. ([skills.csv](./data/skills.csv) có đủ 33 kỹ năng)

- **SQL và Python** mở được nhiều nghề nhất. Riêng Business Analyst gần như không cần Python (5%).
- **Power BI** dẫn đầu nhóm công cụ BI ở cả DA (63%) và BI (71%), trước Tableau và Looker.
- **Spark và Airflow** là dấu hiệu của Data Engineer. **dbt** là dấu hiệu của Analytics Engineer.

## 5. Bốn nghề trong bộ roadmap

![Top kỹ năng của DA, BI, BI Engineer và AE](./images/vi/05-roadmap-skills.svg)

**Cách đọc:** 8 kỹ năng hay gặp nhất của từng nghề. BI Engineer và AE có ít tin, nên lệch vài phần trăm không có ý nghĩa.

- **"Stakeholder" nằm trong top 5 của cả bốn nghề.** Kỹ năng làm việc với người khác được ghi thẳng vào JD, không phải phần phụ.
- **AE đòi dbt ở 52% tin, BI Engineer chỉ 7%.** BI Engineer tại Việt Nam thiên về data modeling, ETL và Power BI.
- Muốn đi từ DA sang AE, khoảng cách lớn nhất là dbt (8% → 52%), data modeling (31% → 69%) và Git (4% → 31%).

## 6. Cấp bậc nào được tuyển?

![Tỷ trọng cấp bậc](./images/vi/06-levels.svg)

**Cách đọc:** màu càng đậm thì cấp càng cao. Đoạn quá ngắn không ghi số. Hàng "Tất cả" là trung bình chung. ([levels.csv](./data/levels.csv))

- Mid và Senior chiếm 78%.
- Cửa vào rộng nhất là Data Analyst (20% Intern/Fresher/Junior) và AI Engineer (18%). Hẹp nhất là Analytics Engineer (5%) và ML/MLOps (6%).

## 7. Cần bao nhiêu năm kinh nghiệm?

![Phân bố số năm kinh nghiệm tối thiểu](./images/vi/07-experience.svg)

**Cách đọc:** tin ghi "2–4 năm" được tính là 2. ([experience.csv](./data/experience.csv))

- Trung vị là 3 năm. Gần một phần ba số tin (32%) nhận người có dưới 3 năm.
- Gần như không tin nào ghi rõ "0 năm" (16 tin). Người mới thường phải ứng tuyển vào tin ghi 1 năm và dùng project để bù.

## 8. Cái bẫy của nhãn "Fresher"

![Nhãn Fresher so với số năm yêu cầu](./images/vi/08-fresher-label.svg)

**Cách đọc:** chỉ xét tin mang nhãn "Fresher" trong dữ liệu gốc. Cột đậm là tin đòi từ 2 năm trở lên. ([source_label_vs_years.csv](./data/source_label_vs_years.csv))

- Đây là cột cấp bậc trong file mình cào về. Nhãn sai có thể đến từ trang đăng tin hoặc từ bước cào, không hẳn do nhà tuyển dụng.
- **Khi tìm việc:** đừng chỉ lọc theo cấp bậc. Hãy đọc phần yêu cầu. Chiều ngược lại cũng đúng: một số tin ghi "Senior" chỉ đòi 2 năm.

## 9. GenAI đã vào tới đâu?

![Tỷ lệ tin nhắc GenAI theo nhóm nghề](./images/vi/09-genai.svg)

**Cách đọc:** tính cả tin yêu cầu xây ứng dụng LLM lẫn tin chỉ cần biết dùng trợ lý AI.

- Ở Data Engineer và Analytics Engineer, khoảng 1 trên 5 tin đã nhắc GenAI.
- Ở DA và BI, con số mới là 8–11%. Biết dùng AI là điểm cộng, còn SQL và Power BI vẫn là phần chính.

## 10. Lương công bố

![Lương trần công bố theo cấp và nhóm nghề](./images/vi/10-salary.svg)

**Cách đọc:** mỗi thanh chứa 50% số mức nằm giữa, vạch đen là trung vị, `n` là số mức lương. "Lương trần" là con số cao nhất trong tin, kể cả dạng "up to". ([salary_by_family_level.csv](./data/salary_by_family_level.csv))

| Trần trung vị (triệu/tháng) | Junior | Mid | Senior |
|---|---|---|---|
| DA + BI | 15 | 30 | 40 |
| DE + AE + BI Engineer | 25 | 40 | 60 |
| AI + ML | 30 | 45 | 65 |
| Business Analyst | 20 | 34 | 40 |

- Mình gộp các nghề gần nhau để mỗi ô có ít nhất 15 mức. Riêng AE chỉ có 1 mức Senior, nên không thể nói riêng về AE.
- **Đừng dùng lương trần làm kỳ vọng.** Với tin Senior nhóm DA/BI ghi đủ hai đầu, khoảng điển hình là 30–39 triệu.

## 11. Đối chiếu với các roadmap

![Khoảng lương trong roadmap so với tin tuyển dụng](./images/vi/11-salary-vs-roadmap.svg)

**Cách đọc:** thanh màu là khoảng trong roadmap, thanh xám đi từ mức sàn trung vị tới mức trần ở phân vị 75 của tin tuyển dụng. Biểu đồ dùng số sau khi cập nhật.

Sau khi đối chiếu, mình đã hạ ba khoảng Senior:

| Roadmap | Trước | Sau |
|---|---|---|
| BI | 40–75 | 30–65 |
| BI Engineer | 45–85 | 35–80 |
| Analytics Engineer | 45–90 | 35–80 |

Các khoảng Junior và Mid giữ nguyên vì vẫn nằm trong vùng dữ liệu. Khoảng Lead cũng giữ nguyên vì chỉ có 5–6 mức lương, quá ít để kết luận.

## 12. Ai đang tuyển?

![Công ty đăng nhiều tin nhất](./images/vi/12-companies.svg)

**Cách đọc:** số tin không trùng trong 9 nhóm nghề. Nhiều tin không đồng nghĩa với nhiều chỗ làm, vì một vị trí có thể đăng nhiều lần với tiêu đề khác nhau. ([top_companies.csv](./data/top_companies.csv))

## 13. Vì sao không có biểu đồ xu hướng?

![Số tin thu thập theo tháng](./images/vi/13-crawl-months.svg)

Số tin mỗi tháng phụ thuộc vào lịch thu thập, không phản ánh nhu cầu tuyển. Vẽ xu hướng từ đây sẽ gây hiểu lầm.

## Giới hạn cần nhớ

- Dữ liệu chủ yếu từ LinkedIn và thiếu gần hết quý 1/2026, nên không đại diện cho toàn thị trường. Tin chỉ đăng trên Facebook hoặc tuyển qua giới thiệu không có ở đây.
- **Nhóm nghề, cấp bậc, kỹ năng và lương được trích tự động.** Mình chỉ kiểm tra tay vài trăm mẫu, nên vẫn còn sai sót.
- Cấp bậc lấy theo tiêu đề. Nếu tiêu đề không ghi thì theo số năm: dưới 2 là Junior, 2 đến dưới 4 là Mid, từ 4 là Senior. Có 12% tin không xếp được.
- Kỹ năng "có nhắc tới" không đồng nghĩa với "bắt buộc". Tin viết hoàn toàn bằng tiếng Anh có thể đòi tiếng Anh mà không ghi ra.
- Công ty ghi lương có thể khác công ty ghi "Thoả thuận". Số liệu trộn cả gross và net, USD đổi theo 26.000 đồng.

## Tự chạy lại

```bash
python3 research/make_charts.py   # vẽ lại 26 biểu đồ từ data/, không cần cài gì
uv run research/analyze.py        # tính lại data/ từ file Excel
```

Dữ liệu từng tin nằm ở [xomjob-job-listings-2026-public.xlsx](./xomjob-job-listings-2026-public.xlsx) (10.352 dòng, khoảng 17 MB). Email và số điện thoại trong mô tả đã được che tự động bằng [mask_contacts.py](./mask_contacts.py), nên có thể còn sót vài chỗ. Nội dung JD thuộc về công ty đăng tin. Nếu bạn muốn gỡ tin của mình, hãy mở một issue.

Thư mục [data](./data) có các bảng tổng hợp dùng để vẽ biểu đồ.
