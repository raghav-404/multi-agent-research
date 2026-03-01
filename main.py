import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM

# Setup

load_dotenv()

# Check API key

if not os.getenv("GROQ_API_KEY"):
    print("❌ ERROR: Set your GROQ_API_KEY in .env file!")
    print("   Get free key at: https://console.groq.com")
    exit()

print("✅ Groq API Key loaded!\n")

# Configure Groq LLM

groq_llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7,  # Creativity level (0=focused, 1=creative)
)

print(f"✅ Using model: groq/llama-3.3-70b-versatile\n")

# STEP 1: CREATE AGENTS

# Agent 1: The Researcher
researcher = Agent(
    role="Senior Research Specialist",
    goal="Find comprehensive and accurate information about {topic}",
    backstory="""You are an experienced researcher with 15 years of 
    experience. You are thorough, detail-oriented, and always find 
    the most relevant information. You provide facts, statistics, 
    and key insights. You are known for your ability to break down 
    complex topics into understandable pieces.""",
    llm=groq_llm,
    verbose=True,
    allow_delegation=False,
)

# Agent 2: The Analyst
analyst = Agent(
    role="Data Analyst",
    goal="Analyze research findings and identify key patterns about {topic}",
    backstory="""You are a skilled analyst who excels at taking raw 
    information and turning it into meaningful insights. You identify 
    trends, compare pros and cons, and provide clear structured 
    analysis. You think critically and organize information logically.
    You always back up your analysis with evidence.""",
    llm=groq_llm,
    verbose=True,
    allow_delegation=False,
)

# Agent 3: The Writer
writer = Agent(
    role="Content Writer",
    goal="Write a clear, engaging report about {topic}",
    backstory="""You are a professional writer who creates easy-to-read 
    reports. You take complex analysis and turn it into content that 
    anyone can understand. You use clear headings, bullet points, 
    and a professional yet engaging tone. Your reports are always 
    well-organized and enjoyable to read.""",
    llm=groq_llm,
    verbose=True,
    allow_delegation=False,
)

print("✅ All 3 Agents created!\n")

# STEP 2: CREATE TASKS

# Task 1: Research
research_task = Task(
    description="""Research the topic: {topic}
    
    Your job:
    1. Provide a clear overview of this topic
    2. Find at least 5 key facts or important points
    3. Include any relevant statistics or numbers
    4. Identify current trends related to this topic
    5. Note any challenges or controversies
    6. List advantages and disadvantages if applicable
    
    Be thorough and focus on the most important information.
    Organize your findings clearly.""",
    
    expected_output="""A detailed research document with:
    - Topic overview (2-3 paragraphs)
    - At least 5 key findings with explanations
    - Relevant statistics or data points
    - Current trends
    - Challenges or issues
    - Clear organization with sections""",
    
    agent=researcher,
)

# Task 2: Analysis
analysis_task = Task(
    description="""Analyze the research findings about: {topic}
    
    Using the research provided, your job is to:
    1. Identify the TOP 3 most important insights
    2. Find patterns or connections between findings
    3. Create a clear Pros vs Cons comparison
    4. Assess the current state of this topic
    5. Predict future trends and developments
    6. Provide actionable recommendations
    
    Be analytical and provide clear reasoning for each point.""",
    
    expected_output="""A structured analysis containing:
    - Executive Summary (3-4 sentences)
    - Top 3 Key Insights (with detailed explanations)
    - Pros and Cons table/list
    - Current State Assessment
    - Future Outlook & Predictions
    - 3-5 Actionable Recommendations""",
    
    agent=analyst,
)

# Task 3: Final Report
writing_task = Task(
    description="""Write a final polished report about: {topic}
    
    Using the research and analysis provided:
    1. Write a compelling introduction
    2. Present key findings in an engaging way
    3. Include the analysis insights
    4. Add pros and cons section
    5. Write a strong conclusion with future outlook
    6. Keep it between 600-900 words
    7. Use markdown formatting
    
    Make it professional yet easy to read for anyone.""",
    
    expected_output="""A polished markdown report with:
    # Title
    ## Introduction
    ## Key Findings
    ## Analysis & Insights  
    ## Pros and Cons
    ## Future Outlook
    ## Conclusion
    
    Format: Clean markdown with headers, bullet points, bold text.
    Length: 600-900 words.
    Tone: Professional but accessible.""",
    
    agent=writer,
    output_file="research_report.md",
)

print("✅ All 3 Tasks created!\n")

# STEP 3: CREATE THE CREW

crew = Crew(
    agents=[researcher, analyst, writer],
    tasks=[research_task, analysis_task, writing_task],
    process=Process.sequential,  # Run tasks one after another
    verbose=True,
)

print("✅ Crew assembled and ready!\n")

# STEP 4: GET TOPIC & RUN

print("=" * 60)
print("🔬 MULTI-AGENT RESEARCH ASSISTANT\n")
print("Powered by CrewAI + Groq\n")

topic = input("\n🔍 Enter your research topic:\n→ ")

if not topic.strip():
    topic = "Artificial Intelligence in Healthcare"
    print(f"   Using default topic: {topic}\n")

print(f"🚀 Starting research on: {topic}\n")
print(f"   3 agents working sequentially...\n")
print(f"   Researcher → Analyst → Writer\n")

result = crew.kickoff(inputs={"topic": topic})

# STEP 5: DISPLAY RESULTS

print("📋 FINAL RESEARCH REPORT\n")

print(result.raw)

print(f"✅ Done! Report saved to: research_report.md\n")
print(f"⚡ Powered by Groq\n")
