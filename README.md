# 📄 Professional PDF Toolkit (v2.2)

A fast, web-based utility for managing PDF documents. Built with **Python**, **Streamlit**, and **PyPDF**, this app allows users to merge, split, and password-protect PDF files directly inside their browser with **zero server-side file storage**.

## ✨ Features

- 🔗 **Unlimited PDF Merging:** Combine any number of PDF files into a single document.
- 🔀 **Flexible Sequence Sorting:** Choose between *Original Upload Order*, *Alphabetical (A–Z)*, or *Reverse Alphabetical (Z–A)* before merging.
- ✂️ **Page Extraction & Splitting:** Extract specific pages or page ranges (e.g., `1, 3-5, 8`) into a new PDF.
- 🔐 **Optional Password Protection:** Secure merged output files with password encryption.
- 📊 **Document Summaries:** View individual page counts, total output pages, and real-time processing status bars.
- 🔒 **100% Privacy First:** All files are processed strictly in system memory (`io.BytesIO`) and are never written to disk or stored on external servers.

## 🌐 Live Demo

Access the live cloud-hosted application here:  
👉 **[Launch PDF Toolkit](https://pdf-toolkit-ibrahim.streamlit.app)** *(Replace with your Streamlit Cloud URL)*

## 💻 Running the App Locally

If Streamlit Cloud is unavailable, or if you prefer to run the application offline on your local machine, follow these steps:

### Prerequisites
- **Python 3.8+** installed on your computer.

### Step-by-Step Setup

1. **Clone or Download this Repository**
   ```bash
   git clone [https://github.com/YOUR_GITHUB_USERNAME/pdf-toolkit.git](https://github.com/YOUR_GITHUB_USERNAME/pdf-toolkit.git)
   cd pdf-toolkit
