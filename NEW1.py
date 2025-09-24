import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Saai Narayan Prasanna - Data Analyst",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling with your preferred colors
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #0D47A1;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #000000;
        margin-bottom: 2rem;
    }
    .section-header {
        color: #0D47A1;
        border-bottom: 2px solid #0D47A1;
        padding-bottom: 0.5rem;
        margin-bottom: 1rem;
    }
    .skill-category {
        background-color: #B7D1E4;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        color: #000000;
    }
    .project-card {
        border: 1px solid #0D47A1;
        border-radius: 0.5rem;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        background-color: #B7D1E4;
        color: #000000;
    }
    .contact-info {
        background-color: #B7D1E4;
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 2rem;
        color: #000000;
    }
    .stApp {
        background-color: #FFFEF7;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.title("📋 Navigation")
st.sidebar.markdown("---")

# Initialize session state for page if not exists
if 'current_page' not in st.session_state:
    st.session_state.current_page = "🏠 Home"

# Navigation buttons
if st.sidebar.button("🏠 Home", use_container_width=True):
    st.session_state.current_page = "🏠 Home"

if st.sidebar.button("👤 About Me", use_container_width=True):
    st.session_state.current_page = "👤 About Me"

if st.sidebar.button("🛠️ Technical Skills", use_container_width=True):
    st.session_state.current_page = "🛠️ Technical Skills"

if st.sidebar.button("🎯 Projects", use_container_width=True):
    st.session_state.current_page = "🎯 Projects"

if st.sidebar.button("💼 Experience", use_container_width=True):
    st.session_state.current_page = "💼 Experience"

if st.sidebar.button("🎓 Education", use_container_width=True):
    st.session_state.current_page = "🎓 Education"

if st.sidebar.button("📞 Contact", use_container_width=True):
    st.session_state.current_page = "📞 Contact"

# Get current page
page = st.session_state.current_page

st.sidebar.markdown("---")
st.sidebar.markdown("### Quick Links")
st.sidebar.markdown("🔗 [LinkedIn Profile](https://www.linkedin.com/in/saai-narayan-prasanna-4a14871b1)")
st.sidebar.markdown("📝 [Medium Blog](https://medium.com/@saainarayanp/real-life-application-of-statistics-in-manufacturing-sector-d9b01ef1a7e8)")

# Main Content Area
if page == "🏠 Home":
    st.markdown('<h1 class="main-header">SAAI NARAYAN PRASANNA</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Aspiring Data Analyst | Statistical Analysis Enthusiast</p>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="contact-info">
    <h3>📍 Based in Chennai, Tamil Nadu</h3>
    <p><strong>Transitioning to Data Analytics</strong> with a strong foundation in statistical analysis, Python programming, and data visualization.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick highlights
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Programming Languages", "2", delta="Python, C++")
    with col2:
        st.metric("ML Algorithms", "7+", delta="Regression, Clustering, etc.")
    with col3:
        st.metric("Years Experience", "2", delta="Jan 2023 - Jan 2025")
    
    st.markdown("---")
    st.info("💡 **Navigate using the sidebar** to explore my background, skills, projects, and experience in detail.")

elif page == "👤 About Me":
    st.markdown('<h2 class="section-header">Professional Summary</h2>', unsafe_allow_html=True)
    
    st.write("""
    Motivated aspiring Data Analyst with strong foundation in statistical analysis, Python programming, 
    and data visualization through comprehensive coursework and hands-on projects. Proficient in SQL, 
    Excel, and Tableau with demonstrated ability to clean, analyze, and visualize complex datasets to 
    extract meaningful insights. 
    
    Completed multiple projects including predictive modeling and exploratory data analysis using 
    real-world datasets. Strong analytical mindset combined with excellent problem-solving skills and 
    attention to detail. Eager to leverage technical expertise and passion for data-driven decision 
    making to contribute to organizational success.
    """)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🌟 Key Strengths")
        st.write("• Statistical analysis and hypothesis testing")
        st.write("• Python programming and data manipulation")
        st.write("• Data visualization and dashboard creation")
        st.write("• Process improvement and quality control")
        st.write("• Technical documentation and communication")
    
    with col2:
        st.subheader("🎯 Career Goals")
        st.write("• Transition into data analyst role")
        st.write("• Apply statistical methods to business problems")
        st.write("• Create impactful data visualizations")
        st.write("• Drive data-driven decision making")
        st.write("• Continue learning advanced analytics")

elif page == "🛠️ Technical Skills":
    st.markdown('<h2 class="section-header">Technical Skills</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="skill-category">
        <h4>💻 Programming Languages</h4>
        <ul>
        <li>Python</li>
        <li>C++</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="skill-category">
        <h4>📊 Data Analysis & Visualization</h4>
        <ul>
        <li>Pandas, NumPy</li>
        <li>Matplotlib, Seaborn</li>
        <li>Tableau, Power BI</li>
        <li>Excel (Advanced)</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="skill-category">
        <h4>🔧 Tools & Databases</h4>
        <ul>
        <li>MySQL</li>
        <li>Jupyter Notebook</li>
        <li>Microsoft Word, Google Docs</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="skill-category">
        <h4>📈 Statistical Methods</h4>
        <ul>
        <li>Descriptive Statistics</li>
        <li>Hypothesis Testing</li>
        <li>ANOVA Test</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="skill-category">
        <h4>🤖 Machine Learning</h4>
        <ul>
        <li>Linear & Logistic Regression</li>
        <li>Decision Tree, Random Forest</li>
        <li>K-Means, Hierarchical Clustering</li>
        <li>Time Series Analysis</li>
        <li>Scikit-learn Library</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="skill-category">
        <h4>📝 Content Development</h4>
        <ul>
        <li>Technical Documentation</li>
        <li>User Manuals</li>
        <li>Process Documentation</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

elif page == "🎯 Projects":
    st.markdown('<h2 class="section-header">Featured Project</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="project-card">
    <h3>🏭 Intelligent Process Control and Capability Monitoring System Dashboard</h3>
    <p><strong>Objective:</strong> Developed statistical process control methodology for automotive plate holders used in car seat recliner mechanisms.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔍 Key Accomplishments")
        st.write("• **Statistical Analysis:** Implemented X-Bar and S control charts to monitor manufacturing process variation and quality control")
        st.write("• **Capability Assessment:** Calculated four key capability metrics (Cp, Cpk, Pp, Ppk) to evaluate process performance and manufacturing standards")
        st.write("• **Data Simulation:** Generated synthetic manufacturing data using Python to simulate production of two plate holders per second in a factory environment")
        st.write("• **Real-time Monitoring:** Built live interactive dashboard using Streamlit library for real-time defect detection and quality assessment")
        st.write("• **Quality Control:** Implemented automated flagging system to identify defective vs. non-defective parts in real-time production scenarios")
    
    with col2:
        st.subheader("⚙️ Technologies Used")
        st.write("• **Python** - Data simulation and analysis")
        st.write("• **Statistical Process Control** - X-Bar and S charts")
        st.write("• **Power BI** - Dashboard creation and comprehensive visualization")
        st.write("• **Streamlit** - Real-time monitoring interface")
        st.write("• **Manufacturing Analytics** - Quality control metrics")
        
        st.subheader("📊 Key Outcomes")
        st.write("• Process capability indices (Cp, Cpk, Pp, Ppk)")
        st.write("• Real-time defect detection system")
        st.write("• Production simulation: 2 parts per second")
        st.write("• Automated quality assessment")
    
    st.markdown("---")
    st.success("📝 **Published Blog:** [Real-life Application of Statistics in Manufacturing Sector](https://medium.com/@saainarayanp/real-life-application-of-statistics-in-manufacturing-sector-d9b01ef1a7e8)")

elif page == "💼 Experience":
    st.markdown('<h2 class="section-header">Professional Experience</h2>', unsafe_allow_html=True)
    
    st.subheader("Technical Content Writer | Appstra Technologies")
    st.write("**📅 January 2023 - January 2025 | 📍 Chennai, Tamil Nadu**")
    
    st.markdown("### 🎯 Key Responsibilities")
    
    # Updated with simple bullet points as requested
    st.write("• **Analyzed educational data and user engagement metrics to optimize content strategy**")
    st.write("• **Created technical documentation and frameworks for 50+ educational products**") 
    st.write("• **Collaborated with cross-functional teams to translate complex concepts into accessible content**")
    
    st.markdown("---")
    
    # Expanded descriptions in smaller text
    with st.expander("View Detailed Responsibilities"):
        st.write("**📊 Data Research & Analysis:** Conducted comprehensive research and analysis of educational data, curriculum standards, and learning outcomes to develop evidence-based content for educational materials.")
        st.write("**📈 Content Strategy & Planning:** Analyzed user engagement metrics and feedback data to optimize content structure, resulting in improved learning outcomes and increased adoption rates across 50+ educational products.")
        st.write("**📋 Technical Documentation:** Created detailed technical specifications, style guides, and content frameworks for educational toolkits, ensuring consistency and quality across multiple product lines.")
        st.write("**🤝 Cross-functional Collaboration:** Collaborated with subject matter experts, designers, and product teams to translate complex educational concepts into accessible content, managing projects with timelines and deliverables.")
        st.write("**🎯 Project Management:** Managed multiple concurrent content projects with varying deadlines, coordinating resources and deliverables while maintaining attention to detail and meeting publication schedules.")

elif page == "🎓 Education":
    st.markdown('<h2 class="section-header">Education & Additional Information</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎓 Education")
        st.info("""
        **Bachelor of Engineering in Aeronautical Engineering**  
        📍 Madras Institute of Technology  
        📅 Graduated: 2019
        """)
        
        st.subheader("🌐 Languages")
        st.write("• **English** - Full Working Proficiency")
        st.write("• **Tamil** - Native Speaker")
        
    with col2:
        st.subheader("🎨 Extra-Curricular Activities")
        st.write("• **🎵 Carnatic Music** - Traditional Indian classical music")
        st.write("• **🎾 Tennis** - Regular recreational player")
        st.write("• **🎨 Mandala Art** - Creative geometric art form")
        
        st.subheader("📚 Continuous Learning")
        st.write("• Self-taught Python and data analysis")
        st.write("• Active in data science communities")
        st.write("• Regular reader of analytics blogs and publications")

elif page == "📞 Contact":
    st.markdown('<h2 class="section-header">Get In Touch</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="contact-info">
    <h3>📧 Email</h3>
    <p><a href="mailto:saainarayanp@gmail.com">saainarayanp@gmail.com</a></p>
    
    <h3>📱 Phone</h3>
    <p>+91 9840309209</p>
    
    <h3>🔗 LinkedIn</h3>
    <p><a href="https://www.linkedin.com/in/saai-narayan-prasanna-4a14871b1" target="_blank">linkedin.com/in/saai-narayan-prasanna-4a14871b1</a></p>
    
    <h3>📍 Location</h3>
    <p>Chennai, Tamil Nadu, India</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("💼 Ready to Contribute")
        st.write("• Available for immediate opportunities")
        st.write("• Open to full-time data analyst positions")
        st.write("• Interested in challenging analytical projects")
        st.write("• Eager to apply statistical expertise")
    
    with col2:
        st.subheader("🚀 Let's Connect")
        st.write("• Always open to discussing data analytics")
        st.write("• Happy to share project insights")
        st.write("• Available for technical conversations")
        st.write("• Ready to contribute to your team's success")
    
    st.success("🎯 **Thank you for reviewing my profile! I look forward to discussing how I can contribute to your organization's data-driven success.**")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("*Created with Streamlit*")
st.sidebar.markdown("*© 2025 Saai Narayan Prasanna*")