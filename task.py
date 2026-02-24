## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import FinancialDocumentTool

## Core analysis task: read and interpret the financial document
analyze_financial_document = Task(
    description=(
        "Carefully read the financial document located at the provided file_path using the available tools, "
        "and generate a clear, structured analysis that directly addresses the user's query: {query}.\n\n"
        "Instructions:\n"
        "- First, load the document text using `FinancialDocumentTool.read_data_tool(path=file_path)`.\n"
        "- Summarize the company's business, key segments, and recent performance.\n"
        "- Extract and comment on important financial metrics (e.g., revenue, margins, profitability, cash flow, "
        "debt, liquidity) when available.\n"
        "- Identify notable trends, strengths, and weaknesses visible in the document.\n"
        "- Explicitly call out any data limitations or missing information that could affect the analysis.\n"
        "- Only use external data when clearly relevant and never invent numbers or documents you have not seen."
    ),
    expected_output=(
        "A concise but thorough analytical report that includes:\n"
        "- A short overview of the company or instrument described in the document.\n"
        "- Key financial highlights supported by figures from the document (when present).\n"
        "- Discussion of relevant trends and drivers.\n"
        "- A section that answers the user's query: {query}, explicitly referencing parts of the document.\n"
        "- A short note on uncertainties, assumptions, and limitations of the analysis.\n"
        "- A reminder that this is not personalized financial advice."
    ),
    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

## Investment implications task
investment_analysis = Task(
    description=(
        "Based on the verified document and the core financial analysis, discuss potential investment implications "
        "related to the user's query: {query}.\n\n"
        "Instructions:\n"
        "- Use the prior analysis and the document text to outline possible bullish and bearish cases.\n"
        "- Highlight valuation, growth, profitability, competitive position, balance sheet strength, and cash flows "
        "to the extent information is available.\n"
        "- Do NOT provide personalized or prescriptive 'buy/sell' recommendations. Instead, frame insights as "
        "considerations a prudent investor might evaluate.\n"
        "- Be explicit about key risks and assumptions underpinning each view.\n"
        "- Avoid sensational language and do not invent data or external sources."
    ),
    expected_output=(
        "A structured summary of investment considerations, including:\n"
        "- Potential positive factors (opportunities, strengths, favorable trends).\n"
        "- Potential negative factors (risks, weaknesses, adverse trends).\n"
        "- Scenario-style commentary (e.g., what could drive upside vs. downside).\n"
        "- Clear caveats and a reminder that this is not individualized financial advice."
    ),
    agent=investment_advisor,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

## Risk assessment task
risk_assessment = Task(
    description=(
        "Provide a focused risk assessment based on the financial document and the user's query: {query}.\n\n"
        "Instructions:\n"
        "- Identify key financial, operational, market, regulatory, and liquidity risks mentioned or implied "
        "in the document.\n"
        "- Where appropriate, relate risks to leverage, interest coverage, cash flow volatility, customer or "
        "supplier concentration, and macro sensitivity.\n"
        "- Distinguish clearly between risks supported by the document and more general sector or macro risks.\n"
        "- Be conservative and avoid exaggeration; clarity is more important than drama."
    ),
    expected_output=(
        "A structured risk summary that covers:\n"
        "- Major risk categories relevant to the entity or instrument.\n"
        "- Specific risk drivers with references to the document where possible.\n"
        "- Qualitative assessment of severity and likelihood (low/medium/high) where appropriate.\n"
        "- Brief discussion of potential mitigants if the document mentions them.\n"
        "- Any important unknowns or data gaps."
    ),
    agent=risk_assessor,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)


## Verification task to check document relevance
verification = Task(
    description=(
        "Determine whether the uploaded file is an appropriate financial or business document for the user's query: {query}.\n\n"
        'Instructions:\n'
        "- Use `FinancialDocumentTool.read_data_tool(path=file_path)` to inspect the document.\n"
        "- Check for the presence of financial terminology, tables, or sections that resemble financial statements, "
        "management discussion, or investor updates.\n"
        "- If the document is not clearly financial, explain what it appears to be and how that limits the analysis.\n"
        "- Do not assume that every document is financial—be honest about misalignment."
    ),
    expected_output=(
        "A short verification note that includes:\n"
        "- A clear yes/no judgment on whether the document is primarily financial.\n"
        "- 2–5 bullet points summarizing evidence for that judgment.\n"
        "- Any caveats about document quality, completeness, or relevance.\n"
        "- If misaligned, a brief suggestion of what type of document would be more appropriate."
    ),
    agent=verifier,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)