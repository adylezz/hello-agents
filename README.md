# Hello, Agents! 🤖

### From your first tool call to blockchain-connected AI agents.

A hands-on, beginner-friendly starter kit for understanding
how AI agents work under the hood.

Build AI agents from scratch using Python, Gemini,
Model Context Protocol (MCP), and real-world blockchain data
from Stellar.

No agent orchestration frameworks required.

---

## About the Project

Hello, Agents! is an educational project designed to help
developers understand the fundamental building blocks of
agentic AI systems.

Instead of hiding the implementation behind high-level
frameworks, this project explores how language models,
tools, external APIs, and specialized AI components
work together.

The project was developed as educational material for
"Del prompt al bloque", a technical event exploring
Artificial Intelligence and Stellar blockchain technology.

## What You Will Learn

- Large Language Models and AI agents
- Function calling and tool execution
- JSON Schema and structured arguments
- Agentic loops
- Context management
- Model Context Protocol (MCP)
- Dynamic tool discovery
- External API integration
- Agent specialization
- Sequential orchestration
- Context passing between agents
- Basic observability and error handling
- Blockchain data retrieval
- Evidence-based report generation

## Architecture

```mermaid
flowchart TD
    U[User] --> O[Python Orchestrator]
    O --> A[Data Analyst Agent]
    A <--> G[Gemini LLM]
    A <--> C[MCP Client]
    C <--> S[MCP Server]
    S --> M[Mathematical Tools]
    S --> H[Stellar Tools]
    H <--> B[Stellar Horizon API]
    A --> E[Analytical Findings and Tool Evidence]
    E --> R[Report Writer]
    R <--> G
    R --> F[Final Report]
```

The system uses deterministic sequential orchestration.

The Data Analyst Agent dynamically selects and executes
tools through MCP. Its findings and original tool
observations are then passed to a specialized Report
Writer.

The Report Writer is a single-step LLM component without
external tool access.

## Learning Path

| Module | Topic | Description |
|---|---|---|
| 01 | Tool Calling | Learn how LLMs request external functions |
| 02 | MCP | Build an MCP server, client and blockchain integration |
| 03 | Multi-Agent Architecture | Coordinate specialized AI components |

## Project Structure

```text
hello-agents/
├── 01_tool_calling/
│   ├── tools.py
│   ├── main.py
│   ├── test_gemini.py
│   ├── gemini_agent.py
│   ├── agent_loop.py
│   └── list_models.py
├── 02_mcp/
│   ├── server.py
│   ├── client.py
│   ├── mcp_agent.py
│   ├── stellar_tools.py
│   └── test_stellar.py
├── 03_multi_agent/
│   ├── config.py
│   ├── data_agent.py
│   ├── report_agent.py
│   └── orchestrator.py
├── docs/
├── .env.example
├── .gitignore
├── requirements.txt
├── LICENSE
└── README.md
```

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Runtime and orchestration |
| Google Gemini | Large Language Model |
| Google Gen AI SDK | LLM integration |
| MCP Python SDK | Tool discovery and execution |
| Stellar Horizon | Blockchain data retrieval |
| Requests | HTTP API integration |
| Asyncio | Asynchronous execution |
| JSON Schema | Tool definitions |

## Getting Started

### Prerequisites

- Python 3.13 (tested version)
- Git
- A Google Gemini API key
- Internet connection

Node.js is optional and only required if you want to
use MCP Inspector.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/hello-agents.git
cd hello-agents
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Windows (Command Prompt):

```cmd
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a template.

```dotenv
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=your_available_model
```

Get an API key from Google AI Studio:

https://aistudio.google.com/

Model availability, pricing and rate limits depend on
your API project.

Never commit your `.env` file.

## Module 01 — Tool Calling

Start by understanding how tools are defined and
executed using Python.

```bash
python 01_tool_calling/main.py
```

Test your Gemini connection:

```bash
python 01_tool_calling/test_gemini.py
```

Run your first tool-calling agent:

```bash
python 01_tool_calling/gemini_agent.py
```

Run an agentic loop:

```bash
python 01_tool_calling/agent_loop.py
```

Example prompt:

> Calculate the total and average of 100, 200 and 300.

## Module 02 — Model Context Protocol

Explore how tools can be exposed through an MCP server
and dynamically discovered by a client.

Run the MCP client:

```bash
python 02_mcp/client.py
```

Run the Gemini-powered MCP agent:

```bash
python 02_mcp/mcp_agent.py
```

Test the Stellar Horizon integration:

```bash
python 02_mcp/test_stellar.py
```

### Available MCP Tools

| Tool | Description |
|---|---|
| calculate_average | Calculate the arithmetic mean |
| calculate_total | Calculate the sum of numerical values |
| calculate_percentage_change | Calculate percentage change |
| get_stellar_account | Retrieve public account information |
| get_stellar_balances | Retrieve public asset balances |
| get_stellar_transactions | Retrieve recent associated transactions |

### Optional: MCP Inspector

Use MCP Inspector to explore and execute tools
without involving an LLM.

Windows:

```cmd
npx -y @modelcontextprotocol/inspector .venv\Scripts\python.exe 02_mcp/server.py
```

macOS / Linux:

```bash
npx -y @modelcontextprotocol/inspector .venv/bin/python 02_mcp/server.py
```

## Module 03 — Multi-Agent Architecture

Run the complete system:

```bash
python 03_multi_agent/orchestrator.py
```

### Example 1 — Business Data Analysis

Prompt:

> Analyze sales of 100, 200 and 300 USD.
> Calculate total and average sales.
> Compare the total against a previous period of
> 400 USD and generate a business report.

Expected numerical results:

| Metric | Result |
|---|---:|
| Total sales | 600 USD |
| Average sales | 200 USD |
| Previous period | 400 USD |
| Growth | 50% |

### Example 2 — Stellar Blockchain Analysis

Prompt:

> Analyze the Stellar account
> GAGLR37JR6ASERAOJOYQ5IGWTQ725ATZJXDYJ7UEJYZSWP2U3DL4C3HI.
> Retrieve its account information, asset balances
> and last 3 transactions.
> Calculate the total transaction fees in stroops
> and generate a report based only on verified data.

The agent retrieves public blockchain data, performs
calculations and generates a structured report.

Results may change because the project queries live
Stellar Mainnet data.

The example account is public and is not required
to belong to the user.

## Security and Responsible AI

This project incorporates basic safeguards:

- Read-only blockchain tools
- Environment variables for API credentials
- Tool-name validation
- Input validation for selected tools
- Maximum agent loop iterations
- Separation of component responsibilities
- Tool execution logs
- Basic API error handling

No private keys are required.

The project does not sign transactions, transfer funds,
or execute financial operations.

Public blockchain data is sent to the configured LLM
provider for analysis.

## Limitations

This is an educational prototype, not a production-ready
financial or autonomous agent system.

- LLM responses may contain unsupported interpretations.
- Prompt instructions do not guarantee factual accuracy.
- API quotas and availability may affect execution.
- Blockchain data changes over time.
- Separate API requests may reflect different ledger states.
- Transaction fees are not necessarily paid by the
  analyzed account.
- Transaction metadata does not establish payment direction
  or transaction purpose.
- Asset balances cannot be combined without a common valuation.
- Automated evaluation and comprehensive testing are not
  yet implemented.
- The current implementation has been tested on Windows.
- The system does not include persistent memory.

## Future Improvements

- Automated agent evaluation
- Structured output validation
- Additional MCP integrations
- Persistent memory
- Human-in-the-loop approval
- Improved observability
- Cross-platform testing
- More advanced orchestration patterns

## Resources

- Model Context Protocol: https://modelcontextprotocol.io/
- MCP Python SDK: https://github.com/modelcontextprotocol/python-sdk
- Google AI for Developers: https://ai.google.dev/
- Stellar Developers: https://developers.stellar.org/
- Stellar Horizon API: https://developers.stellar.org/docs/data/apis/horizon

## Author

**Adriana Ledezma**

MBA in Artificial Intelligence & Big Data —
University of São Paulo.

Interested in Applied AI, Machine Learning,
Data Analytics and Agentic Systems.

## License

MIT License.

## Acknowledgments

Created to make agentic AI more accessible through
hands-on learning and practical experimentation.

**Learn by building. Build to understand.**