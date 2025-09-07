import os
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import DocumentContentFormat  # requires v4 SDK
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
AZURE_KEY = os.getenv("AZURE_FORMRECOGNIZER_KEY")
AZURE_ENDPOINT = os.getenv("AZURE_FORMRECOGNIZER_ENDPOINT")

# Initialize the Document Intelligence Client
client = DocumentIntelligenceClient(
    endpoint=AZURE_ENDPOINT,
    credential=AzureKeyCredential(AZURE_KEY)
)


def extract_text_from_pdf(pdf_path: str, output_md_path: str):
    """
    Extracts Markdown-formatted text from a PDF using Azure Document Intelligence
    and saves it to a .md file.
    """
    try:
        with open(pdf_path, "rb") as pdf_file:
            poller = client.begin_analyze_document(
                model_id="prebuilt-layout",  # use layout model for structured output
                body=pdf_file,
                output_content_format=DocumentContentFormat.MARKDOWN,  # request markdown output
            )
            result = poller.result()

        markdown_content = getattr(result, "content", "").strip()
        if not markdown_content:
            raise RuntimeError("❌ OCR returned empty content")

        # Save as Markdown file
        with open(output_md_path, "w", encoding="utf-8") as md_file:
            md_file.write(markdown_content)

        print(f"✅ Markdown content saved to {output_md_path}")

    except Exception as e:
        print(f"❌ An error occurred: {e}")


if __name__ == "__main__":
    pdf_file_path = "input/Service - Merged.pdf"
    output_md_path = "output/Service - Merged.md"
    extract_text_from_pdf(pdf_file_path, output_md_path)
