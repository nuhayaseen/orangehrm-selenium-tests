FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["pytest", "test_orangehrm_login_dashboard.py", "--junitxml=reports/results.xml", "--html=reports/report.html", "--self-contained-html"]