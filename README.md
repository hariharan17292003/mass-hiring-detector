<<<<<<< HEAD
# Mass Hiring Signal Detector

## Setup and Run

### 1. Clone the repository

```bash
git clone <your-github-repository>
cd mass-hiring-detector
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the API

```bash
uvicorn handler:app --reload
```

Open:

* http://127.0.0.1:8000
* http://127.0.0.1:8000/docs

---

## Data Ingestion Approach

The system uses Google News RSS as the primary public data source. For each company listed in `companies.txt`, it searches for hiring-related news using the company's name and the keyword "hiring". RSS feeds were selected because they are free, publicly available, require no API key, and provide structured data suitable for automated processing.

The system extracts the article title, summary, publication date, and source URL. The detector analyzes both the title and summary to improve recall.

---

## Scoring Logic

Each detected signal receives a confidence score between 0 and 100.

Scoring considers:

* Number of hiring-related keywords detected.
* Presence of large hiring numbers (500+, 1000+, 5000+, 10000+).
* Availability of article summary.

Higher scores indicate stronger evidence of a genuine large-scale hiring announcement.

---

## Assumptions and Limitations

The detector assumes that Google News RSS provides recent and relevant articles.

Limitations include:

* Some articles may mention hiring without indicating a large-scale recruitment campaign.
* The system currently relies on keyword matching and numeric extraction instead of advanced natural language understanding.
* Duplicate news stories from multiple publishers may appear.
* Company press releases and careers pages are not yet included.

Future improvements would include duplicate detection, sentiment analysis, additional trusted data sources, and more advanced text classification.
=======
# mass-hiring-detector
>>>>>>> 4f7431d3502f19643e6b42bc83046a988dec5952
