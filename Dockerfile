FROM python:3.9
WORKDIR /tests_project/
COPY requirements.txt .
RUN pip install -r requirements.txt
CMD python -m pytest /tests_project/tests/
