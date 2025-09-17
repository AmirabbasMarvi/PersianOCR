# Persian & English OCR with Tkinter

![OCR Example](screenshot.png) <!-- Optional: Add a screenshot of the app -->

## Project Description
This project is a simple **OCR (Optical Character Recognition) tool** for extracting **Persian and English text** from images.  
It is built using **Python** and the following libraries: **pytesseract, OpenCV, arabic_reshaper, python-bidi, and Tkinter**.

**Features:**
- Extract text from images (`png`, `jpg`, `jpeg`, `webp`)  
- Image preprocessing for better OCR accuracy (grayscale + binary)  
- Properly display Persian text with connected letters and right-to-left alignment  
- Simple graphical interface with Tkinter  
- Save extracted text automatically to `output.txt`  

---

## Prerequisites
You need Python 3 installed and the following Python packages:

```bash
pip install pytesseract pillow opencv-python arabic-reshaper python-bidi
