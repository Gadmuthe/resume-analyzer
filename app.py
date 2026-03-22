import streamlit as st

st.set_page_config(page_title="AI Resume Analyzer", layout="centered")

st.title("📄 AI Resume Analyzer")
st.markdown("Select your field and job role to analyze your resume.")

# Step 1: Select Field
field = st.selectbox(
    "Select Your Field",
    [
        "Cybersecurity",
        "Cloud Computing",
        "Software Development",
        "AI/ML",
        "Blockchain",
        "Automobile",
        "Mechanical",
        "Civil",
        "Electrical & Electronics",
        "Computer Science"
    ]
)

# Step 2: Role mapping
roles_dict = {
    "Cybersecurity": [
        "Security Analyst", "Penetration Tester", "SOC Analyst", "Digital Forensics Expert"
    ],
    "Cloud Computing": [
        "Cloud Engineer", "DevOps Engineer", "Cloud Architect"
    ],
    "Software Development": [
        "Frontend Developer", "Backend Developer", "Full Stack Developer"
    ],
    "AI/ML": [
        "ML Engineer", "Data Scientist", "AI Engineer"
    ],
    "Blockchain": [
        "Blockchain Developer", "Smart Contract Developer"
    ],
    "Automobile": [
        "Automobile Engineer", "Design Engineer"
    ],
    "Mechanical": [
        "Mechanical Engineer", "Production Engineer"
    ],
    "Civil": [
        "Site Engineer", "Structural Engineer"
    ],
    "Electrical & Electronics": [
        "Electrical Engineer", "Embedded Engineer"
    ],
    "Computer Science": [
        "Software Engineer", "System Engineer"
    ]
}

# Step 3: Select Role (based on field)
role = st.selectbox("Select Job Role", roles_dict[field])

# Step 4: Resume Input
resume = st.text_area("Paste your resume skills")

# Step 5: Job Description mapping
job_descriptions = {
    "Security Analyst": "network security siem firewall risk assessment incident response",
    "Penetration Tester": "ethical hacking kali linux metasploit burp suite vulnerability testing",
    "SOC Analyst": "log analysis siem monitoring incident detection threat analysis",
    "Digital Forensics Expert": "forensics data recovery evidence analysis cybercrime investigation",

    "Cloud Engineer": "aws azure cloud docker kubernetes linux networking",
    "DevOps Engineer": "ci cd docker kubernetes automation scripting jenkins",
    "Cloud Architect": "cloud design aws architecture scalability security",

    "Frontend Developer": "html css javascript react ui ux",
    "Backend Developer": "python java nodejs api database",
    "Full Stack Developer": "frontend backend database api integration",

    "ML Engineer": "machine learning python sklearn model training",
    "Data Scientist": "data analysis python pandas numpy visualization",
    "AI Engineer": "deep learning tensorflow neural networks",

    "Blockchain Developer": "blockchain solidity smart contracts ethereum",
    "Smart Contract Developer": "solidity web3 ethereum smart contracts",

    "Automobile Engineer": "vehicle design engine systems automotive testing",
    "Design Engineer": "cad design solidworks mechanical drawing",

    "Mechanical Engineer": "thermodynamics manufacturing cad solidworks",
    "Production Engineer": "production process quality control manufacturing",

    "Site Engineer": "construction site management civil drawing",
    "Structural Engineer": "structural analysis design building materials",

    "Electrical Engineer": "circuits power systems electrical machines",
    "Embedded Engineer": "microcontroller embedded systems c programming",

    "Software Engineer": "data structures algorithms programming problem solving",
    "System Engineer": "system design networking operating systems"
}

# Step 6: Analyze Button
if st.button("Analyze Resume"):

    job_description = job_descriptions[role]

    resume_words = set(resume.lower().split())
    job_words = set(job_description.split())

    matched_skills = resume_words & job_words
    missing_skills = job_words - resume_words

    match_percentage = (len(matched_skills) / len(job_words)) * 100

    st.subheader("📊 Results")
    st.write("Match Percentage:", round(match_percentage, 2), "%")
    st.write("✅ Matched Skills:", matched_skills)
    st.write("❌ Missing Skills:", missing_skills)

    if match_percentage < 50:
        st.error("You need to improve your skills.")
    elif match_percentage < 75:
        st.warning("You are on the right track.")
    else:
        st.success("Strong profile!")