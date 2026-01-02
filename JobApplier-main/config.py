from dotenv import load_dotenv
import os

class config:
    MONGO_URI = "mongodb://localhost:27017/"
    BaseDownloadPath = 'Downloaded/'
    DownloadPathPDF = BaseDownloadPath + 'PDF/'
    RESUME_URL = os.getenv('RESUME_URL')
    COMPANY_NAME="ycombinator"
    GEMINI_API_KEY="AIzaSyDvASnvXEe81Cfi1v9KmCnY9tkmKV7UDlY"
    GEMINI_MODEL = "gemini-2.0-flash"
