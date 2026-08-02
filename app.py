import io
import streamlit as st
from pypdf import PdfReader, PdfWriter

# Page Configuration
st.set_page_config(
    page_title="PDF Toolkit | Ibrahim Amusan", 
    page_icon="📄", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# SIDEBAR: DEVELOPER BRANDING & CONTACT
# ==========================================
with st.sidebar:
    st.title("📄 PDF Toolkit")
    st.caption("Version 2.2")
    
    st.divider()
    
    st.markdown("### 👨‍💻 Developer Info")
    st.markdown("**Created by:** Ibrahim Amusan")
    st.markdown("📧 **Email:** [ibamusan@gmail.com](mailto:ibamusan@gmail.com)")

    st.divider()
    
    st.markdown("### 🔒 Privacy & Security")
    st.info(
        "Files are processed temporarily in system memory and are **never saved or stored** on any server."
    )

# ==========================================
# MAIN HEADER
# ==========================================
st.title("📄 Professional PDF Toolkit")
st.markdown("Developed by **Ibrahim Amusan** — Streamlined utility to merge, split, and protect PDF documents.")
st.divider()

tab1, tab2 = st.tabs(["🔗 Merge PDFs", "✂️ Split PDF"])

# ==========================================
# TAB 1: MERGE PDFS
# ==========================================
with tab1:
    st.subheader("Merge PDF Documents")
    st.caption("Upload and combine PDF files in your preferred sequence.")
    
    uploaded_files = st.file_uploader(
        "Upload PDF files:", 
        type="pdf", 
        accept_multiple_files=True,
        key="merger_uploader"
    )

    if uploaded_files:
        file_count = len(uploaded_files)

        if file_count < 2:
            st.warning("Please select at least 2 PDF files to merge.")
        else:
            st.divider()
            
            # --- FILE ORDERING CONTROL (3 Options) ---
            st.markdown("### 🔀 Set File Sequence Order")
            sort_option = st.radio(
                "Choose how to order your files:",
                options=["Original Upload Order", "Alphabetical (A–Z)", "Alphabetical (Z–A)"],
                horizontal=True
            )

            # Determine file sequence based on selection
            if sort_option == "Alphabetical (A–Z)":
                files_to_process = sorted(uploaded_files, key=lambda x: x.name)
            elif sort_option == "Alphabetical (Z–A)":
                files_to_process = sorted(uploaded_files, key=lambda x: x.name, reverse=True)
            else:
                files_to_process = uploaded_files

            # Calculate total pages for chosen order
            total_pages_count = 0
            file_details = []

            for idx, pdf_file in enumerate(files_to_process, 1):
                try:
                    reader = PdfReader(pdf_file)
                    pages = len(reader.pages)
                    total_pages_count += pages
                    file_details.append((idx, pdf_file.name, pages))
                except Exception:
                    file_details.append((idx, pdf_file.name, "Unknown"))

            # Metrics Summary
            col_m1, col_m2 = st.columns(2)
            with col_m1:
                st.metric(label="Files Selected to Merge", value=len(files_to_process))
            with col_m2:
                st.metric(label="Total Output Pages", value=total_pages_count)

            # Expandable Sequence Preview
            with st.expander("👁️ Preview Final Merge Sequence", expanded=True):
                for idx, name, pages in file_details:
                    st.write(f"**{idx}.** `{name}` — *({pages} pages)*")

            st.divider()

            # Settings: Output Name & Password
            c1, c2 = st.columns(2)
            with c1:
                custom_name = st.text_input("Output File Name:", value="merged_document")
            with c2:
                pdf_password = st.text_input("Protect Output with Password (Optional):", type="password")

            # Format file extension
            clean_name = custom_name.strip() if custom_name.strip() else "merged_document"
            if not clean_name.lower().endswith(".pdf"):
                clean_name += ".pdf"

            # Action Button
            if st.button("Merge PDFs Now", type="primary", use_container_width=True):
                progress_bar = st.progress(0)
                status_text = st.empty()

                merger = PdfWriter()

                for i, pdf in enumerate(files_to_process):
                    status_text.text(f"Merging ({i + 1}/{len(files_to_process)}): {pdf.name}")
                    pdf.seek(0)
                    merger.append(pdf)
                    progress_bar.progress((i + 1) / len(files_to_process))

                if pdf_password:
                    status_text.text("Applying password encryption...")
                    merger.encrypt(pdf_password)

                output_stream = io.BytesIO()
                merger.write(output_stream)
                merger.close()
                output_stream.seek(0)

                status_text.empty()
                progress_bar.empty()

                st.success(f"Successfully merged **{len(files_to_process)} files** into **{clean_name}**!")
                
                st.download_button(
                    label=f"⬇️ Download '{clean_name}'",
                    data=output_stream,
                    file_name=clean_name,
                    mime="application/pdf",
                    use_container_width=True
                )

# ==========================================
# TAB 2: SPLIT PDF
# ==========================================
with tab2:
    st.subheader("Extract Pages from PDF")
    
    single_file = st.file_uploader("Upload a PDF document to split:", type="pdf", key="splitter_uploader")

    if single_file:
        reader = PdfReader(single_file)
        num_pages = len(reader.pages)
        
        st.info(f"Document: **{single_file.name}** | Total Pages: **{num_pages}**")

        page_selection = st.text_input(
            "Enter page numbers or ranges to extract (e.g., 1, 3-5):",
            value=f"1-{num_pages}"
        )

        if st.button("Extract Selected Pages", type="primary", use_container_width=True):
            try:
                writer = PdfWriter()
                pages_to_extract = set()
                
                for part in page_selection.split(','):
                    part = part.strip()
                    if '-' in part:
                        start, end = map(int, part.split('-'))
                        pages_to_extract.update(range(start, end + 1))
                    elif part.isdigit():
                        pages_to_extract.add(int(part))

                extracted_count = 0
                for p in sorted(pages_to_extract):
                    if 1 <= p <= num_pages:
                        writer.add_page(reader.pages[p - 1])
                        extracted_count += 1

                if extracted_count > 0:
                    output_stream = io.BytesIO()
                    writer.write(output_stream)
                    writer.close()
                    output_stream.seek(0)

                    st.success(f"Successfully extracted {extracted_count} page(s)!")
                    st.download_button(
                        label="⬇️ Download Extracted PDF",
                        data=output_stream,
                        file_name=f"extracted_{single_file.name}",
                        mime="application/pdf",
                        use_container_width=True
                    )
                else:
                    st.error("No valid page numbers found in the specified range.")
            except Exception:
                st.error("Invalid page range format. Please use numbers and hyphens (e.g., 1, 3-5).")

# ==========================================
# FOOTER CREDIT
# ==========================================
st.divider()
st.caption("Designed & Developed by Ibrahim Amusan | Email: ibamusan@gmail.com")