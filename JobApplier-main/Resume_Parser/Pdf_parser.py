import requests
import pdfplumber
import fitz
from config import *
from typing import Dict, Any
from io import BytesIO
import os
import logging

# Configure logging to suppress pdfplumber warnings
logging.getLogger('pdfminer').setLevel(logging.ERROR)

def extract_links_from_pdf_url(url: str):
    """
    Downloads a PDF from the given URL and extracts all hyperlinks from it.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
        pdf_data = BytesIO(response.content)

        doc = fitz.open(stream=pdf_data, filetype="pdf")
        links = []

        for page in doc:
            for link in page.get_links():
                if link.get('uri'):
                    links.append(link['uri'])

        return links

    except Exception as e:
        print(f"Error extracting links: {e}")
        return []

def extract_links_from_pdf_file(filepath: str):
    """
    Extracts all hyperlinks from a local PDF file.
    
    Args:
        filepath (str): Path to the local PDF file
        
    Returns:
        list: List of extracted hyperlinks
    """
    try:
        doc = fitz.open(filepath)
        links = []
        
        for page in doc:
            for link in page.get_links():
                if link.get('uri'):
                    links.append(link['uri'])
                    
        return links
        
    except Exception as e:
        print(f"Error extracting links: {e}")
        return []

def parse_pdf_from_url(url: str) -> str:
    """
    Parse PDF content directly from URL without downloading it to disk.
    
    Args:
        url (str): URL of the PDF file
        
    Returns:
        str: Extracted text from the PDF
        
    Raises:
        Exception: If there's an error downloading or parsing the PDF
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        pdf_content = BytesIO(response.content)
        
        with pdfplumber.open(pdf_content) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text
        
    except requests.exceptions.RequestException as e:
        raise Exception(f"Error downloading PDF: {str(e)}")
    except Exception as e:
        raise Exception(f"Error parsing PDF: {str(e)}")

def parse_pdf_from_file(file_path: str) -> str:
    """
    Parse PDF content from a local file.
    
    Args:
        file_path (str): Path to the local PDF file
        
    Returns:
        str: Extracted text from the PDF
        
    Raises:
        Exception: If there's an error reading or parsing the PDF
    """
    try:
        with pdfplumber.open(file_path) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() or ""
        return text
    except Exception as e:
        raise Exception(f"Error parsing PDF file: {str(e)}")
    
def download_pdf_from_url(url: str) -> str:
    """
    Download PDF content from a URL and save it locally.
    
    Args:
        url (str): URL of the PDF file
        
    Returns:
        str: Path to the saved PDF file
        
    Raises:
        Exception: If there's an error downloading or saving the PDF
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        # Generate filename from URL
        filename = url.split('/')[-1]
        filename = filename.split('?')[0];
        if not filename.endswith('.pdf'):
            filename += '.pdf'
            
        # Save the PDF
        # Create directory if it doesn't exist
        os.makedirs(config.DownloadPathPDF, exist_ok=True)
        
        # Save PDF in the directory
        filepath = os.path.join(config.DownloadPathPDF, filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)

        return filename
    except requests.exceptions.RequestException as e:
        raise Exception(f"Error downloading PDF: {str(e)}")
    except IOError as e:
        raise Exception(f"Error saving PDF: {str(e)}")

    