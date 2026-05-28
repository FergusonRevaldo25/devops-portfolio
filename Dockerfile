FROM python:3.11-slim 
WORKDIR /app 
RUN pip install flask 
COPY app.py . 
ENV APP_VERSION=v1.0.0 
CMD ["python", "app.py"] 
EXPOSE 5000 
