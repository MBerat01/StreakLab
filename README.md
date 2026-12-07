
# 🔥 StreakLab

### Discipline. Consistency. Growth.

A Python-based habit tracking and statistical
performance analysis application.

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.68.0-FF4B4B?logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-3.1.2-150458?logo=pandas&logoColor=white)
![Altair](https://img.shields.io/badge/Altair-6.3.0-22C55E)
![Tests](https://img.shields.io/badge/Unit%20Tests-28%2F28-brightgreen)
![Version](https://img.shields.io/badge/Version-1.0-orange)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streaklab.streamlit.app)

---

## 📖 About the Project

StreakLab is a habit tracking application designed
to help users build consistent daily routines,
monitor their progress, and evaluate their
performance through statistical analysis.

The application combines custom Python algorithms,
persistent local JSON storage, interactive data
visualizations, and a modern Streamlit dashboard.

StreakLab was developed as a term project for the
Elective Computer Programming course at Hacettepe
University, Department of Statistics.

---

## 🚀 Live Demo

Experience StreakLab directly in your browser without installing anything.

**[Launch StreakLab](https://streaklab.streamlit.app)**

> Note: The live application is a demonstration version. Data is shared
> between visitors, and permanent storage is not guaranteed.


## ✨ Key Features

### Habit Management

- Create, update, and delete habits.
- Record daily habit completions.
- Prevent duplicate daily completions.
- View historical completion records.
- Confirm deletion before removing records.

### Streak Tracking

- Current streak calculation.
- Longest streak calculation.
- Automatic detection of missed days.
- Support for month and year transitions.
- Leap-year handling.

### Statistical Analysis

- Overall habit success rate.
- Weekly success rate.
- Daily performance rate.
- Period-based performance analysis.
- Habit performance rankings.
- 7, 30, and 90-day analysis periods.
- Habit-specific filtering.
- CSV report export.

### Data Visualization

- Interactive performance dashboard.
- Daily progress indicators.
- GitHub-style 90-day activity heatmap.
- Weekly activity calendar.
- Daily performance bar charts.
- Success rate trend charts.
- Habit comparison charts.

### User Interface

- Modern dark theme.
- Custom CSS components.
- Professional metric cards.
- Five navigation sections.
- Interactive Streamlit components.
- Layout adjustments for smaller screens.

---

## 🖥️ Application Pages

| Page | Description |
|---|---|
| Home | Daily goals and performance dashboard |
| My Habits | Habit management and streak tracking |
| Calendar | 90-day activity heatmap |
| Statistics | Statistical analysis and CSV reports |
| About | Project information and methodology |

---

## 📸 Application Screenshots

### 🏠 Performance Dashboard

![Dashboard](screenshots/dashboard.png)

### 📋 Habit Management

![Habit Management](screenshots/habits.png)

### 📅 Activity Calendar

![Activity Calendar](screenshots/calendar.png)

### 📊 Statistical Analysis

![Statistical Analysis](screenshots/statistics.png)

### ℹ️ About the Project

![About](screenshots/about.png)

---


## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web interface |
| Pandas | Data processing and analysis |
| Altair | Statistical visualizations |
| JSON | Local data storage |
| Datetime | Date and time calculations |
| CSS | Custom interface design |
| Unittest | Automated software testing |

---

## 📂 Project Structure

```text
StreakLab/
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── main.py
├── habits.py
├── storage.py
├── streak.py
│
├── test_storage.py
├── test_streak.py
├── test_dogrulama.py
├── test_istatistik.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

### Module Responsibilities

| File | Responsibility |
|---|---|
| app.py | Streamlit web application |
| main.py | Command-line interface |
| habits.py | Habit management operations |
| storage.py | JSON storage and data validation |
| streak.py | Streak and statistical algorithms |
| config.toml | Streamlit theme configuration |

Local data files are created when needed and
excluded from version control for privacy.

---

## 📐 Statistical Methodology

### Overall Success Rate

$$
B = \frac{T}{G} \times 100
$$

- T: Number of completed days
- G: Total days since the habit was created

### Weekly Success Rate

$$
B_7 = \frac{T_7}{G_7} \times 100
$$

- T₇: Completed days within the last seven days
- G₇: Active days within the last seven days

Days before the habit creation date are excluded
from the denominator.

### Daily Performance Rate

$$
P_t = \frac{T_t}{A_t} \times 100
$$

- Tₜ: Number of completed habits on day t
- Aₜ: Number of active habits on day t

### Period-Based Success Rate

$$
P = \frac{\sum_t T_t}{\sum_t A_t} \times 100
$$

The period-based success rate accounts for the
total number of active habit opportunities
throughout the selected analysis period.

### Streak Algorithm

Current and longest streaks are calculated
using custom Python algorithms based on date
comparisons, loops, and conditional statements.

An unfinished current day does not immediately
break an existing streak.

---

## 🧪 Software Testing

StreakLab includes 28 automated unit tests
implemented using Python's unittest framework.

| Test Category | Passed | Total |
|---|---:|---:|
| Data validation | 8 | 8 |
| Statistical calculations | 7 | 7 |
| File operations | 3 | 3 |
| Streak algorithms | 10 | 10 |
| **Total** | **28** | **28** |

### Latest Test Result

```text
Ran 28 tests in 0.002s

OK
```

Additionally, 35 manual test checks were
completed during interface development,
visualization testing, and final verification.

These manual checks include repeated regression
checks across different development stages.

### Run the Tests

```bash
python -m unittest discover -v
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/MBerat01/StreakLab.git
cd StreakLab
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Web Application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

### Command-Line Version

StreakLab also includes a terminal-based
interface.

```bash
python main.py
```

---

## 🔒 Data Privacy and Limitations

StreakLab stores habit records locally
using JSON files.

Personal habit records, local ID counters,
virtual environments, and backup files are
excluded from Git version control.

The current version is designed for
single-user local operation.

Cloud deployment may not guarantee persistent
JSON storage across application restarts.

Multi-user authentication and database-based
storage are potential future improvements.

---

## 🇹🇷 Proje Hakkında

StreakLab, Python ile geliştirilen bir alışkanlık
takip ve devamlılık hesaplama uygulamasıdır.

Kullanıcıların günlük alışkanlıklarını yönetmesini,
tamamlanan hedeflerini kaydetmesini, devamlılık
serilerini hesaplamasını ve performanslarını
istatistiksel olarak değerlendirmesini sağlar.

Proje kapsamında;

- Temel Python programlama yapıları,
- Modüler yazılım geliştirme,
- Dosya işlemleri ve JSON veri yönetimi,
- Veri doğrulama ve hata yönetimi,
- İstatistiksel hesaplama algoritmaları,
- Otomatik yazılım testleri,
- Etkileşimli veri görselleştirme,
- Kullanıcı arayüzü tasarımı

bir arada uygulanmıştır.

Bu proje Hacettepe Üniversitesi Fen Fakültesi
İstatistik Bölümü, Seçmeli Bilgisayar Programlama
dersi kapsamında geliştirilmiştir.

---

## 👨‍💻 Developer

**Mehmet Berat Sıdal**

Hacettepe University  
Faculty of Science  
Department of Statistics

GitHub: [MBerat01](https://github.com/MBerat01)

---

## 🔮 Future Improvements

- Database integration.
- Multi-user authentication.
- Cloud-based persistent storage.
- Habit reminder notifications.
- Custom habit frequencies.
- Advanced statistical reports.
- Data import and export options.

---
## 📄 License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

### 🔥 Small habits. Big changes.

**StreakLab © 2026 — Mehmet Berat Sıdal**
