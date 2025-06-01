from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os
from datetime import datetime

def add_code_block(doc, code, language='python'):
    p = doc.add_paragraph()
    run = p.add_run(code)
    run.font.name = 'Courier New'
    run.font.size = Pt(10)
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.right_indent = Inches(0.5)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(12)

def add_heading_with_number(doc, text, level):
    heading = doc.add_heading(text, level)
    return heading

def create_title_page(doc):
    # Add title
    title = doc.add_heading('Getting Started with Agentic AI Applications', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Add subtitle
    subtitle = doc.add_paragraph('A Comprehensive Guide to Building Intelligent Systems')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Add author
    author = doc.add_paragraph('Vara Imandi')
    author.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Add author title
    author_title = doc.add_paragraph('Enterprise Architect & AI Specialist')
    author_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Add date
    date = doc.add_paragraph(datetime.now().strftime('%B %Y'))
    date.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_page_break()

def create_copyright_page(doc):
    copyright_text = doc.add_paragraph()
    copyright_text.alignment = WD_ALIGN_PARAGRAPH.CENTER
    copyright_text.add_run('Copyright © 2024 Vara Imandi\n').bold = True
    copyright_text.add_run('All rights reserved.')
    
    doc.add_page_break()

def create_toc(doc):
    doc.add_heading('Table of Contents', 0)
    
    toc_entries = [
        ('Preface', 1),
        ('Part I: Foundations', 1),
        ('Chapter 1: Understanding Modern AI Systems', 2),
        ('Chapter 2: Building Context-Aware LLM Applications', 2),
        ('Chapter 3: Vector Databases and Search', 2),
        ('Part II: Multi-Agent Systems', 1),
        ('Chapter 4: Building Multi-Agent Applications', 2),
        ('Chapter 5: Agentic Workflows with LangGraph', 2),
        ('Chapter 6: Advanced Agent Patterns', 2),
        ('Part III: Enterprise Integration', 1),
        ('Chapter 7: Agent Interoperability', 2),
        ('Chapter 8: Observability and Monitoring', 2),
        ('Part IV: Best Practices and Future Directions', 1),
        ('Chapter 9: Production Deployment', 2),
        ('Chapter 10: Future of Agentic AI', 2),
        ('Appendices', 1),
        ('References', 1)
    ]
    
    for entry, level in toc_entries:
        p = doc.add_paragraph()
        p.style = f'Heading {level}'
        p.add_run(entry)
    
    doc.add_page_break()

def create_chapter_1(doc):
    doc.add_heading('Chapter 1: Understanding Modern AI Systems', 0)
    
    # Introduction
    doc.add_heading('The Rise of Large Language Models', 1)
    doc.add_paragraph('The field of artificial intelligence has undergone a remarkable transformation in recent years, moving from rule-based systems to sophisticated neural networks capable of understanding and generating human language.')
    
    # Evolution of AI Systems
    doc.add_heading('The Evolution of AI Systems', 2)
    evolution_points = [
        ('Rule-Based Systems (1950s-1980s)', [
            'Explicit programming of decision rules',
            'Limited flexibility and scalability',
            'High maintenance costs'
        ]),
        ('Statistical Machine Learning (1990s-2000s)', [
            'Data-driven approach',
            'Pattern recognition',
            'Limited context understanding'
        ]),
        ('Deep Learning (2010s)', [
            'Neural networks',
            'Feature learning',
            'Improved accuracy'
        ]),
        ('Transformer Models (2017-Present)', [
            'Attention mechanisms',
            'Parallel processing',
            'Context awareness'
        ]),
        ('Large Language Models (2018-Present)', [
            'Massive scale',
            'Few-shot learning',
            'Natural language understanding'
        ]),
        ('Agentic Systems (2020-Present)', [
            'Autonomous decision-making',
            'Tool usage',
            'Multi-agent collaboration'
        ])
    ]
    
    for title, points in evolution_points:
        doc.add_heading(title, 3)
        for point in points:
            p = doc.add_paragraph(style='List Bullet')
            p.add_run(point)
    
    # Hands-on Exercise
    doc.add_heading('Hands-on Exercise: Setting Up Your Development Environment', 2)
    
    # Prerequisites
    doc.add_heading('Prerequisites', 3)
    prerequisites = [
        'Python 3.9+',
        'Git',
        'Virtual environment tool (venv or conda)',
        'Code editor (VS Code recommended)'
    ]
    
    for prereq in prerequisites:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(prereq)
    
    # Environment Setup
    doc.add_heading('Environment Setup', 3)
    setup_steps = [
        ('Create a new directory for your project', '''
mkdir agentic-ai-project
cd agentic-ai-project
'''),
        ('Create a virtual environment', '''
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\\Scripts\\activate
# On Unix or MacOS:
source venv/bin/activate
'''),
        ('Install required packages', '''
pip install -r requirements.txt
''')
    ]
    
    for title, code in setup_steps:
        doc.add_heading(title, 4)
        add_code_block(doc, code)
    
    doc.add_page_break()

def create_chapter_2(doc):
    doc.add_heading('Chapter 2: Building Context-Aware LLM Applications', 0)
    doc.add_heading('Introduction', 1)
    doc.add_paragraph(
        'Context-aware applications are at the heart of modern AI. They allow large language models (LLMs) to retain, recall, and use information across multiple interactions, making them more useful and intelligent. In this chapter, you will learn how to build such applications using components like Model I/O, loaders, memory, and retrieval chains.'
    )

    doc.add_heading('Understanding Model I/O', 1)
    doc.add_paragraph('Model I/O refers to how you interact with an LLM: the prompts you send, the responses you receive, and how you parse and use those responses.')
    doc.add_heading('Key Concepts:', 2)
    doc.add_paragraph('- Prompts: The input you provide to the model.')
    doc.add_paragraph('- Responses: The output generated by the model.')
    doc.add_paragraph('- Parsers: Tools to extract structured data from model responses.')

    doc.add_heading('Retrieval Chains Using Loaders and Retrievers', 1)
    doc.add_paragraph('Retrieval chains allow you to fetch relevant information from external sources (documents, databases, APIs) and feed it into the LLM for context-aware responses.')
    doc.add_paragraph('Insert diagram: Retrieval Chain Architecture (User Query → Loader → Retriever → LLM → Response)')

    doc.add_heading('Implementing Memory', 1)
    doc.add_paragraph('Memory enables your application to remember previous interactions. Common types include:')
    doc.add_paragraph('- Buffer Memory: Stores recent messages.')
    doc.add_paragraph('- Summarization Memory: Stores summaries of past conversations.')
    doc.add_paragraph('- Vector-Backed Memory: Stores embeddings for semantic recall.')

    doc.add_heading('Combining Modules into Coherent, State-Aware Workflows', 1)
    doc.add_paragraph('By combining Model I/O, retrieval, and memory, you can build workflows that maintain state and context across user sessions.')

    doc.add_heading('An Introduction to Model Context Protocol (MCP)', 1)
    doc.add_paragraph('MCP is a conceptual protocol for managing context in LLM applications. It defines how context is passed, updated, and used throughout the workflow.')

    doc.add_heading('Hands-on Exercise: Building a Context-Aware Chat Application', 1)
    doc.add_paragraph('In this exercise, you will build a simple chat application that remembers previous messages and can retrieve relevant information from a set of documents.')

    doc.add_heading('Step 1: Install Required Libraries', 2)
    add_code_block(doc, 'pip install langchain openai chromadb python-dotenv')

    doc.add_heading('Step 2: Prepare Your Documents', 2)
    doc.add_paragraph('Create a folder named "docs" and add a few .txt files with sample content.')

    doc.add_heading('Step 3: Implement the Loader and Retriever', 2)
    add_code_block(doc, '''from langchain.document_loaders import TextLoader
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings

# Load documents
documents = TextLoader('docs/').load()

# Create vector store
vectorstore = Chroma.from_documents(documents, OpenAIEmbeddings())
''')

    doc.add_heading('Step 4: Add Memory to Your Application', 2)
    add_code_block(doc, '''from langchain.memory import ConversationBufferMemory
memory = ConversationBufferMemory()
''')

    doc.add_heading('Step 5: Create the Retrieval Chain', 2)
    add_code_block(doc, '''from langchain.chains import ConversationalRetrievalChain
from langchain.llms import OpenAI

llm = OpenAI()
retriever = vectorstore.as_retriever()
chain = ConversationalRetrievalChain(llm=llm, retriever=retriever, memory=memory)
''')

    doc.add_heading('Step 6: Run the Chat Application', 2)
    add_code_block(doc, '''while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    response = chain.run(user_input)
    print("AI:", response)
''')

    doc.add_heading('Testing Your Application', 2)
    doc.add_paragraph('Start the chat, ask questions about your documents, and see how the AI remembers context and retrieves relevant information.')

    doc.add_heading('Summary', 1)
    doc.add_paragraph('You have now built a context-aware LLM application using retrieval chains and memory. This foundation will help you build more advanced, stateful AI systems.')
    doc.add_page_break()

def create_chapter_3(doc):
    doc.add_heading('Chapter 3: Vector Databases and Search', 0)
    doc.add_heading('Introduction', 1)
    doc.add_paragraph(
        'Vector databases are essential for storing and retrieving high-dimensional data, such as embeddings generated by LLMs. In this chapter, you will learn about vector search, hybrid search, indexing techniques, and how to implement similarity and hybrid search in practice.'
    )

    doc.add_heading('Rationale for Vector Databases', 1)
    doc.add_paragraph('Traditional databases are not optimized for similarity search on high-dimensional vectors. Vector databases enable efficient storage and retrieval of embeddings, which are crucial for semantic search and generative AI applications.')

    doc.add_heading('Vector Search, Text Search, Hybrid Search', 1)
    doc.add_paragraph('- Vector Search: Finds similar items based on vector distance (e.g., cosine similarity).')
    doc.add_paragraph('- Text Search: Finds items based on keyword matching.')
    doc.add_paragraph('- Hybrid Search: Combines both approaches for better relevance.')

    doc.add_heading('Indexing Techniques', 1)
    doc.add_paragraph('- Product Quantization (PQ): Compresses vectors for efficient search.')
    doc.add_paragraph('- Locality Sensitive Hashing (LSH): Hashes similar vectors to the same bucket.')
    doc.add_paragraph('- Hierarchical Navigable Small World (HNSW): Graph-based index for fast nearest neighbor search.')

    doc.add_heading('Retrieval Methods', 1)
    doc.add_paragraph('- Cosine Similarity: Measures the angle between vectors.')
    doc.add_paragraph('- Nearest Neighbor Search: Finds the closest vectors in the database.')

    doc.add_heading('Relevance Scoring in Hybrid Search', 1)
    doc.add_paragraph('Reciprocal Rank Fusion (RRF) is used to combine scores from different retrieval methods for improved relevance.')

    doc.add_heading('Auto-Cut Feature', 1)
    doc.add_paragraph('Auto-cut dynamically removes irrelevant results based on a threshold, improving search quality.')

    doc.add_heading('Improving Search Relevance', 1)
    doc.add_paragraph('Use language models to re-rank search results for better semantic relevance.')

    doc.add_heading('Challenges', 1)
    doc.add_paragraph('- Scaling optimization')
    doc.add_paragraph('- Reliability optimization')
    doc.add_paragraph('- Cost optimization')

    doc.add_heading('Hands-on Exercise: Implementing Similarity and Hybrid Search', 1)
    doc.add_heading('Step 1: Install Required Libraries', 2)
    add_code_block(doc, 'pip install chromadb langchain openai')

    doc.add_heading('Step 2: Prepare Your Data', 2)
    doc.add_paragraph('Create a CSV or TXT file with sample text data for indexing.')

    doc.add_heading('Step 3: Create a Vector Store and Index Data', 2)
    add_code_block(doc, '''from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings

# Sample data
documents = ["AI is transforming the world.", "Vector search enables semantic retrieval."]
embeddings = OpenAIEmbeddings()
vectorstore = Chroma.from_texts(documents, embeddings)
''')

    doc.add_heading('Step 4: Perform Similarity Search', 2)
    add_code_block(doc, '''query = "How is AI changing things?"
results = vectorstore.similarity_search(query)
for r in results:
    print(r.page_content)
''')

    doc.add_heading('Step 5: Perform Hybrid Search', 2)
    doc.add_paragraph('Combine keyword and vector search for improved results. (See LangChain documentation for advanced hybrid search examples.)')

    doc.add_heading('Step 6: Experiment with Indexing Techniques', 2)
    doc.add_paragraph('Try using different indexing methods (PQ, LSH, HNSW) if supported by your vector database.')

    doc.add_heading('Summary', 1)
    doc.add_paragraph('You have learned how to use vector databases for similarity and hybrid search, and how to optimize search relevance and performance.')
    doc.add_page_break()

def create_chapter_4(doc):
    doc.add_heading('Chapter 4: Building Multi-Agent Applications', 0)
    doc.add_heading('Introduction', 1)
    doc.add_paragraph('Multi-agent applications leverage multiple autonomous agents to solve complex, multi-step tasks. In this chapter, you will learn how to design, build, and orchestrate collaborative agents using modern frameworks.')

    doc.add_heading('Introduction to Tools, Agents, and Autonomous Behavior', 1)
    doc.add_paragraph('- Tools: External functions or APIs agents can use.')
    doc.add_paragraph('- Agents: Autonomous entities that can reason, plan, and act.')
    doc.add_paragraph('- Autonomous Behavior: Agents operate independently to achieve goals.')

    doc.add_heading('Tools for Building Multi-Agent Systems', 1)
    doc.add_paragraph('Popular frameworks include LangChain agents and toolkits, which provide abstractions for building and managing agents.')

    doc.add_heading('Designing Task-Specific Agents', 1)
    doc.add_paragraph('Examples:')
    doc.add_paragraph('- Planner: Breaks down tasks into steps.')
    doc.add_paragraph('- Executor: Carries out actions.')
    doc.add_paragraph('- Summarizer: Condenses information.')

    doc.add_heading('Communication Protocols Between Agents', 1)
    doc.add_paragraph('Agents communicate via message passing, shared memory, or APIs. Define clear protocols for coordination.')

    doc.add_heading('Hands-on Exercise: Create a Multi-Agent System for a Business Use Case', 1)
    doc.add_heading('Step 1: Define the Use Case', 2)
    doc.add_paragraph('Example: Automate customer support with a planner agent, executor agent, and summarizer agent.')

    doc.add_heading('Step 2: Implement Agents', 2)
    add_code_block(doc, '''from langchain.agents import initialize_agent, Tool
from langchain.llms import OpenAI

llm = OpenAI()

def planner(input):
    return "Plan: " + input

def executor(input):
    return "Executed: " + input

def summarizer(input):
    return "Summary: " + input

tools = [
    Tool(name="Planner", func=planner, description="Plans tasks"),
    Tool(name="Executor", func=executor, description="Executes tasks"),
    Tool(name="Summarizer", func=summarizer, description="Summarizes results")
]

agent = initialize_agent(tools, llm, agent="zero-shot-react-description")
''')

    doc.add_heading('Step 3: Run the Multi-Agent Workflow', 2)
    add_code_block(doc, '''result = agent.run("Help a customer reset their password.")
print(result)
''')

    doc.add_heading('Step 4: Experiment and Extend', 2)
    doc.add_paragraph('Try adding more agents, tools, or business logic to your workflow.')

    doc.add_heading('Summary', 1)
    doc.add_paragraph('You have built a basic multi-agent system and learned how to coordinate agents for complex tasks.')
    doc.add_page_break()

def create_chapter_5(doc):
    doc.add_heading('Chapter 5: Agentic Workflows with LangGraph', 0)
    doc.add_heading('Introduction', 1)
    doc.add_paragraph('LangGraph enables you to orchestrate agentic workflows using a node-based, graph-oriented approach. This chapter covers graph-based orchestration, async execution, and memory-aware agent routing.')

    doc.add_heading('Graph-Based Orchestration Models', 1)
    doc.add_paragraph('Workflows are modeled as graphs: nodes represent agents or functions, edges represent data/control flow.')
    doc.add_paragraph('Insert diagram: Node-Edge Workflow (Nodes: Planner, Executor, Summarizer; Edges: Data flow between them)')

    doc.add_heading('Coordinated LLM Agents Using LangGraph', 1)
    doc.add_paragraph('- Nodes: Functions or agents')
    doc.add_paragraph('- Edges: Data/control flow')
    doc.add_paragraph('- Cycles: Iteration, self-correction')
    doc.add_paragraph('- State: Shared or passed between nodes')

    doc.add_heading('Node-Based Task Design', 1)
    doc.add_paragraph('Design each node for a specific function. Example: one node for planning, another for execution, another for summarization.')

    doc.add_heading('Async vs Sync Execution', 1)
    doc.add_paragraph('Async execution allows nodes to run in parallel, improving efficiency. Sync execution runs nodes sequentially.')

    doc.add_heading('Conditional Routing and Stateful Transitions', 1)
    doc.add_paragraph('Use conditions to route data between nodes based on state or results.')

    doc.add_heading('Integrating Memory into LangGraph Workflows', 1)
    doc.add_paragraph('Pass memory or context between nodes to maintain state across the workflow.')

    doc.add_heading('Hands-on Exercise: Build a LangGraph Workflow', 1)
    doc.add_heading('Step 1: Install Required Libraries', 2)
    add_code_block(doc, 'pip install langgraph')

    doc.add_heading('Step 2: Define Nodes and Edges', 2)
    add_code_block(doc, '''# Pseudocode for LangGraph
nodes = ["planner", "executor", "summarizer"]
edges = [("planner", "executor"), ("executor", "summarizer")]
''')

    doc.add_heading('Step 3: Implement Node Functions', 2)
    add_code_block(doc, '''def planner(state):
    # Plan tasks
    return state

def executor(state):
    # Execute tasks
    return state

def summarizer(state):
    # Summarize results
    return state
''')

    doc.add_heading('Step 4: Orchestrate the Workflow', 2)
    add_code_block(doc, '''# Pseudocode for orchestrating the workflow
state = {}
for node in nodes:
    if node == "planner":
        state = planner(state)
    elif node == "executor":
        state = executor(state)
    elif node == "summarizer":
        state = summarizer(state)
''')

    doc.add_heading('Step 5: Experiment with Async Execution', 2)
    doc.add_paragraph('Try running nodes in parallel using Python async features or a workflow engine.')

    doc.add_heading('Summary', 1)
    doc.add_paragraph('You have learned to design and orchestrate agentic workflows using LangGraph concepts.')
    doc.add_page_break()

def create_chapter_6(doc):
    doc.add_heading('Chapter 6: Advanced Agent Patterns', 0)
    doc.add_heading('Introduction', 1)
    doc.add_paragraph('Advanced agentic design patterns enable LLMs to reason, reflect, and act dynamically. In this chapter, you will learn about ReAct, Reflection, and CodeAct patterns, and how to combine them for powerful agentic workflows.')

    doc.add_heading('ReAct (Reason + Act) Framework', 1)
    doc.add_paragraph('The ReAct pattern enables agents to reason about a problem, take an action, observe the result, and repeat as needed. This loop improves decision-making and adaptability.')
    doc.add_paragraph('Insert diagram: ReAct Loop (Reason → Act → Observe → Repeat)')

    doc.add_heading('Reflection: Self-Checking and Improvement', 1)
    doc.add_paragraph('Reflection allows agents to review their actions, check for errors, and improve their approach. This is key for self-correcting systems.')

    doc.add_heading('CodeAct: Write + Execute Code Dynamically', 1)
    doc.add_paragraph('CodeAct enables agents to generate and execute code on the fly, allowing for dynamic problem-solving and automation.')

    doc.add_heading('Combining Patterns into Flexible Agents', 1)
    doc.add_paragraph('By combining ReAct, Reflection, and CodeAct, you can build agents that plan, act, self-correct, and adapt to new challenges.')

    doc.add_heading('Use Cases', 1)
    doc.add_paragraph('- Coding agents')
    doc.add_paragraph('- Research agents')
    doc.add_paragraph('- Evaluators')

    doc.add_heading('Hands-on Exercise: Building ReAct, Reflection, and CodeAct Workflows', 1)
    doc.add_heading('Step 1: Implement a ReAct Agent', 2)
    add_code_block(doc, '''def react_agent(prompt):
    # Reason
    reasoning = f"Reasoning about: {prompt}"
    # Act
    action = f"Action taken for: {prompt}"
    # Observe
    observation = f"Observed result for: {prompt}"
    return f"{reasoning}\n{action}\n{observation}"
''')

    doc.add_heading('Step 2: Add Reflection', 2)
    add_code_block(doc, '''def reflect(agent_output):
    # Simple self-check
    if "error" in agent_output.lower():
        return "Reflection: Detected an error. Revising approach."
    return "Reflection: No errors detected."
''')

    doc.add_heading('Step 3: Add CodeAct Capability', 2)
    add_code_block(doc, '''def codeact(code_str):
    try:
        exec(code_str)
        return "Code executed successfully."
    except Exception as e:
        return f"Execution error: {e}"
''')

    doc.add_heading('Step 4: Combine Patterns', 2)
    add_code_block(doc, '''prompt = "Calculate the sum of 2 and 2."
output = react_agent(prompt)
reflection = reflect(output)
code_result = codeact("print(2+2)")
print(output, reflection, code_result)
''')

    doc.add_heading('Summary', 1)
    doc.add_paragraph('You have implemented advanced agentic patterns for dynamic reasoning, self-correction, and code execution.')
    doc.add_page_break()

def create_chapter_7(doc):
    doc.add_heading('Chapter 7: Agent Interoperability', 0)
    doc.add_heading('Introduction', 1)
    doc.add_paragraph('Interoperability allows agents to communicate and collaborate across platforms and APIs. This chapter covers cross-agent communication, token hand-off, and building language-agnostic endpoints.')

    doc.add_heading('Google A2A (Agents-to-Agents) Overview', 1)
    doc.add_paragraph('A2A is a conceptual model for agent-to-agent communication, enabling seamless orchestration across different systems.')

    doc.add_heading('Cross-Agent Communication Architecture', 1)
    doc.add_paragraph('Agents can communicate via REST APIs, message queues, or direct protocol calls. Design your architecture for reliability and security.')
    doc.add_paragraph('Insert diagram: Cross-Agent Communication (Agent A ↔ API ↔ Agent B)')

    doc.add_heading('Creating API-Ready Agents', 1)
    doc.add_paragraph('Expose agent functionality via RESTful APIs for easy integration with other systems.')

    doc.add_heading('Token Hand-Off Strategies', 1)
    doc.add_paragraph('Pass authentication tokens securely between agents to maintain context and permissions.')

    doc.add_heading('Building Language-Agnostic Agent Endpoints', 1)
    doc.add_paragraph('Design endpoints that can be called from any programming language, using standard protocols (e.g., HTTP, JSON).')

    doc.add_heading('Hands-on Exercise: Deploy Agents That Call and Respond to Each Other', 1)
    doc.add_heading('Step 1: Create Two Simple API Agents', 2)
    add_code_block(doc, '''# Agent A (FastAPI)
from fastapi import FastAPI
app = FastAPI()

@app.post("/ask")
def ask_agent_b(question: str):
    # Simulate calling Agent B
    return {"response": f"Agent B received: {question}"}
''')
    add_code_block(doc, '''# Agent B (Flask)
from flask import Flask, request
app = Flask(__name__)

@app.route("/respond", methods=["POST"])
def respond():
    data = request.json
    return {"reply": f"Agent B replies to: {data['question']}"}
''')

    doc.add_heading('Step 2: Test Cross-Agent Calls', 2)
    doc.add_paragraph('Use curl or Postman to send requests between the two agents and observe the responses.')

    doc.add_heading('Summary', 1)
    doc.add_paragraph('You have built interoperable agents that communicate via APIs, a foundation for scalable agentic systems.')
    doc.add_page_break()

def create_chapter_8(doc):
    doc.add_heading('Chapter 8: Observability and Monitoring', 0)
    doc.add_heading('Introduction', 1)
    doc.add_paragraph('Observability is crucial for tracking, debugging, and evaluating agent behavior and LLM performance. This chapter covers logging, tracing, and visual debugging.')

    doc.add_heading('Logging and Tracing Agent Decisions', 1)
    doc.add_paragraph('Log all agent actions, decisions, and errors for later analysis. Use structured logging for clarity.')

    doc.add_heading('Callback Mechanisms in LangChain & LangGraph', 1)
    doc.add_paragraph('Use callbacks to monitor agent events, such as token usage, latency, and success rate.')

    doc.add_heading('Tracking Token Usage, Latency, Success Rate', 1)
    doc.add_paragraph('Collect metrics on resource usage and performance to optimize your workflows.')

    doc.add_heading('Visual Debugging of Agent Flows', 1)
    doc.add_paragraph('Use tools like Mermaid diagrams or workflow visualizers to debug and optimize agent flows.')

    doc.add_heading('Hands-on Exercise: Add Observability to Your Agent Workflow', 1)
    doc.add_heading('Step 1: Add Logging to Your Agent', 2)
    add_code_block(doc, '''import logging
logging.basicConfig(level=logging.INFO)

def agent_action(action):
    logging.info(f"Agent action: {action}")
    return f"Action performed: {action}"
''')

    doc.add_heading('Step 2: Track Metrics', 2)
    add_code_block(doc, '''import time
start = time.time()
# ... run agent task ...
end = time.time()
print(f"Task duration: {end - start} seconds")
''')

    doc.add_heading('Step 3: Visualize the Workflow', 2)
    doc.add_paragraph('Draw a flowchart of your agent workflow using Mermaid or a diagramming tool.')

    doc.add_heading('Summary', 1)
    doc.add_paragraph('You have added observability to your agent workflows, enabling better monitoring and debugging.')
    doc.add_page_break()

def create_chapter_9(doc):
    doc.add_heading('Chapter 9: Production Deployment', 0)
    doc.add_heading('Introduction', 1)
    doc.add_paragraph('Deploying agentic AI applications to production requires attention to security, performance, and scalability. This chapter covers best practices for robust deployment.')

    doc.add_heading('Security Best Practices', 1)
    doc.add_paragraph('- Use environment variables for secrets')
    doc.add_paragraph('- Apply least privilege principles')
    doc.add_paragraph('- Regularly update dependencies')

    doc.add_heading('Performance Optimization', 1)
    doc.add_paragraph('- Use batching and async processing')
    doc.add_paragraph('- Cache frequent queries')
    doc.add_paragraph('- Monitor and tune resource usage')

    doc.add_heading('Scaling Strategies', 1)
    doc.add_paragraph('- Use containerization (Docker)')
    doc.add_paragraph('- Deploy with orchestration tools (Kubernetes)')
    doc.add_paragraph('- Implement load balancing')

    doc.add_heading('Hands-on Exercise: Deploying to Production', 1)
    doc.add_heading('Step 1: Containerize Your Application', 2)
    add_code_block(doc, '''# Dockerfile
FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "main.py"]
''')

    doc.add_heading('Step 2: Deploy with Docker', 2)
    add_code_block(doc, '''docker build -t agentic-app .
docker run -d -p 8080:8080 agentic-app
''')

    doc.add_heading('Step 3: Monitor and Scale', 2)
    doc.add_paragraph('Use monitoring tools (Prometheus, Grafana) and orchestration (Kubernetes) to scale and manage your deployment.')

    doc.add_heading('Summary', 1)
    doc.add_paragraph('You have learned best practices for deploying agentic AI applications to production.')
    doc.add_page_break()

def create_chapter_10(doc):
    doc.add_heading('Chapter 10: Future of Agentic AI', 0)
    doc.add_heading('Introduction', 1)
    doc.add_paragraph('Agentic AI is a rapidly evolving field. This chapter explores emerging trends, research directions, and ethical considerations for the future.')

    doc.add_heading('Emerging Trends', 1)
    doc.add_paragraph('- Multi-modal agents (text, image, audio)')
    doc.add_paragraph('- Self-improving and lifelong learning agents')
    doc.add_paragraph('- Human-in-the-loop systems')

    doc.add_heading('Research Directions', 1)
    doc.add_paragraph('- Explainable AI for agents')
    doc.add_paragraph('- Robustness and safety in autonomous systems')
    doc.add_paragraph('- Scalable agent collaboration')

    doc.add_heading('Ethical Considerations', 1)
    doc.add_paragraph('- Fairness and bias mitigation')
    doc.add_paragraph('- Privacy and data protection')
    doc.add_paragraph('- Responsible deployment and oversight')

    doc.add_heading('Summary', 1)
    doc.add_paragraph('You are now equipped to explore and contribute to the future of agentic AI.')
    doc.add_page_break()

def create_appendices(doc):
    doc.add_heading('Appendices', 0)
    doc.add_heading('A: Development Environment Setup', 1)
    doc.add_paragraph('Step-by-step instructions for setting up your Python environment, installing dependencies, and configuring your project.')
    add_code_block(doc, '''python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
''')

    doc.add_heading('B: API Reference', 1)
    doc.add_paragraph('Document the key APIs used in your agentic applications, including endpoints, parameters, and example requests.')

    doc.add_heading('C: Troubleshooting Guide', 1)
    doc.add_paragraph('Common issues and solutions for developing, deploying, and scaling agentic AI applications.')

    doc.add_heading('D: Additional Resources', 1)
    doc.add_paragraph('Links to open-source projects, documentation, and community forums for further learning.')
    doc.add_page_break()

def create_references(doc):
    doc.add_heading('References', 0)
    doc.add_paragraph('Academic Papers:')
    doc.add_paragraph('- Stanford, MIT, Harvard, and other leading institutions (see their official AI research pages)')
    doc.add_paragraph('Technical Documentation:')
    doc.add_paragraph('- LangChain, OpenAI, ChromaDB, FastAPI, Flask, Docker, Kubernetes')
    doc.add_paragraph('Online Resources:')
    doc.add_paragraph('- arXiv.org, Papers with Code, Hugging Face, GitHub, Stack Overflow')
    doc.add_page_break()

def main():
    # Create a new Document
    doc = Document()
    
    # Set up document properties
    doc.core_properties.title = 'Getting Started with Agentic AI Applications'
    doc.core_properties.author = 'Vara Imandi'
    
    # Create title page
    create_title_page(doc)
    
    # Create copyright page
    create_copyright_page(doc)
    
    # Create table of contents
    create_toc(doc)
    
    # Add chapters
    create_chapter_1(doc)
    create_chapter_2(doc)
    create_chapter_3(doc)
    create_chapter_4(doc)
    create_chapter_5(doc)
    create_chapter_6(doc)
    create_chapter_7(doc)
    create_chapter_8(doc)
    create_chapter_9(doc)
    create_chapter_10(doc)
    create_appendices(doc)
    create_references(doc)
    
    # Save the document
    doc.save('Getting_Started_with_Agentic_AI_Applications.docx')

if __name__ == '__main__':
    main() 