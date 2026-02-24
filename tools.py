## Importing libraries and files
import os
from dotenv import load_dotenv
from pypdf import PdfReader

load_dotenv()

from crewai_tools.tools.serper_dev_tool import SerperDevTool

## Creating search tool
search_tool = SerperDevTool()


## Creating custom pdf reader tool
class FinancialDocumentTool:
    @staticmethod
    def read_data_tool(path: str = "data/sample.pdf") -> str:
        """Read and clean text content from a PDF file.

        Args:
            path: Path of the PDF file.

        Returns:
            Combined cleaned text content from all pages.
        """

        if not os.path.exists(path):
            raise FileNotFoundError(f"PDF file not found at path: {path}")

        reader = PdfReader(path)
        pages_text: list[str] = []

        for page in reader.pages:
            raw_text = page.extract_text() or ""

            # Normalize whitespace and remove empty lines
            normalized_lines = [
                line.strip()
                for line in raw_text.splitlines()
                if line.strip()
            ]
            page_text = "\n".join(normalized_lines)
            if page_text:
                pages_text.append(page_text)

        full_report = "\n\n".join(pages_text).strip()
        return full_report

## Creating Investment Analysis Tool
class InvestmentTool:
    @staticmethod
    def analyze_investment_tool(financial_document_data: str) -> str:
        """Lightweight preprocessing of financial document text.

        This helper normalizes whitespace so that downstream LLMs
        receive a cleaner text representation of the document.
        """
        if not isinstance(financial_document_data, str):
            return ""

        # Collapse all runs of whitespace into single spaces
        cleaned = " ".join(financial_document_data.split())
        return cleaned


## Creating Risk Assessment Tool
class RiskTool:
    @staticmethod
    def create_risk_assessment_tool(financial_document_data: str) -> str:
        """Placeholder for risk assessment logic.

        Currently returns the raw text so agents can reason over it.
        """
        if not isinstance(financial_document_data, str):
            return ""

        return financial_document_data