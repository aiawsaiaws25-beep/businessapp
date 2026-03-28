import streamlit as st

st.set_page_config(page_title="Nexus Business - Streamlit", page_icon="⚡", layout="wide")

# Custom CSS to mimic the premium dark theme
st.markdown("""
<style>
    .stApp {
        background-color: #0d0f1a;
        color: #f1f5f9;
    }
    h1, h2, h3, h4, h5, h6 {
        color: white !important;
    }
    .stButton>button {
        background: linear-gradient(135deg, #4f46e5 0%, #06b6d4 100%);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 0.5rem 2rem;
        font-weight: 600;
    }
    .stButton>button:hover {
        border: 1px solid #06b6d4;
        color: white;
    }
    .card {
        background: linear-gradient(135deg, rgba(79,70,229,0.1) 0%, rgba(6,182,212,0.05) 100%);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        height: 100%;
    }
    .stat-number {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #4f46e5 0%, #06b6d4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
</style>
""", unsafe_allow_html=True)

# Navigation sidebar (Simulating simple navigation)
menu = ["Home", "About", "Services", "Why Choose Us", "Testimonials", "Contact"]
selected_section = st.sidebar.radio("Navigation", menu)

st.sidebar.markdown("---")
st.sidebar.markdown("© 2026 Nexus Business.")

if selected_section == "Home":
    st.title("Build Your Business Smarter & Faster")
    st.markdown("### We deliver forward-thinking strategies and digital solutions that help ambitious companies scale with clarity, speed, and confidence.")
    
    col1, col2, _ = st.columns([1,1,4])
    with col1:
        st.button("✦ Get Started")
    with col2:
        st.button("Contact Us →")
        
    st.markdown("---")
    sc1, sc2, sc3 = st.columns(3)
    with sc1:
        st.markdown('<div class="stat-number">500+</div>', unsafe_allow_html=True)
        st.write("Clients Served")
    with sc2:
        st.markdown('<div class="stat-number">98%</div>', unsafe_allow_html=True)
        st.write("Satisfaction Rate")
    with sc3:
        st.markdown('<div class="stat-number">12yr</div>', unsafe_allow_html=True)
        st.write("Industry Experience")

elif selected_section == "About":
    st.header("We Turn Vision Into Measurable Results")
    st.write("Nexus is a full-service business consultancy and digital agency. We partner with startups and enterprises to craft strategies that drive real, lasting growth — from brand identity to digital infrastructure.")
    
    st.image("images/about_team.png", use_container_width=True)
    
    st.subheader("Our Strengths")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="card"><h3>🎯 Strategic Focus</h3><p>Precision-driven plans aligned with your goals</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="card"><h3>🤝 Trusted Partner</h3><p>Long-term relationships built on transparency</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="card"><h3>⚡ Fast Delivery</h3><p>Agile execution without compromising quality</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="card"><h3>📈 Proven Growth</h3><p>Data-backed results across every industry</p></div>', unsafe_allow_html=True)

elif selected_section == "Services":
    st.header("Services Built to Scale You")
    
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="card"><h3>🗺️ Business Strategy</h3><p>Craft a clear roadmap that accelerates sustainable growth.</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="card"><h3>📣 Digital Marketing</h3><p>Data-driven campaigns across SEO, paid ads, and social media.</p></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="card"><h3>🎨 Brand & Design</h3><p>Premium visual identities and digital experiences.</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="card"><h3>📊 Analytics & Insights</h3><p>Turn raw data into powerful decisions. Real-time dashboards.</p></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="card"><h3>💻 Web Development</h3><p>Fast, responsive, and beautifully engineered websites.</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="card"><h3>🛡️ Ongoing Support</h3><p>Dedicated support, maintenance, and consulting.</p></div>', unsafe_allow_html=True)

elif selected_section == "Why Choose Us":
    st.header("The Nexus Difference")
    st.write("We're not just a vendor — we're a growth partner committed to your success.")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="card"><h2 class="stat-number">01</h2><h3>Results-First Mindset</h3><p>We pursue revenue, retention, and real growth.</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="card"><h2 class="stat-number">03</h2><h3>Expert Team</h3><p>Strategy, design, engineering, and marketing all under one roof.</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="card"><h2 class="stat-number">02</h2><h3>Full Transparency</h3><p>Clear timelines, honest pricing, and regular updates.</p></div>', unsafe_allow_html=True)
        st.markdown('<div class="card"><h2 class="stat-number">04</h2><h3>Scalable Solutions</h3><p>Built to grow with you. Our systems flex to meet your needs.</p></div>', unsafe_allow_html=True)

elif selected_section == "Testimonials":
    st.header("Trusted by Industry Leaders")
    
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="card">⭐ ⭐ ⭐ ⭐ ⭐<br/><br/>"Nexus completely transformed how we approach our digital presence... An absolute game-changer."<br/><br/><b>Sarah Mitchell</b><br/>CEO, Brightwave Technologies</div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="card">⭐ ⭐ ⭐ ⭐ ⭐<br/><br/>"They delivered a roadmap that was bold but achievable — and we are already ahead of our targets."<br/><br/><b>James Okafor</b><br/>Founder, Kova Ventures</div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="card">⭐ ⭐ ⭐ ⭐ ⭐<br/><br/>"Working with Nexus felt like having an elite in-house team. Speed of execution sets them apart."<br/><br/><b>Amara Nwosu</b><br/>COO, Elevate Retail Group</div>', unsafe_allow_html=True)

elif selected_section == "Contact":
    st.header("Let's Start Your Growth Story")
    
    c1, c2 = st.columns([1, 1.5])
    
    with c1:
        st.markdown("### Contact Details")
        st.markdown("**Phone:** +1 (555) 012-3456")
        st.markdown("**Email:** hello@nexusbusiness.com")
        st.markdown("**Address:** 350 Fifth Avenue, New York, NY 10118")
        st.info("🗺️ Interactive Map Placeholder")
        
    with c2:
        st.markdown("### Send Us a Message")
        with st.form("contact_form"):
            col1, col2 = st.columns(2)
            fname = col1.text_input("First Name")
            lname = col2.text_input("Last Name")
            email = st.text_input("Email Address")
            service = st.selectbox("Service Interested In", ["Business Strategy", "Brand & Design", "Web Development", "Digital Marketing", "Analytics & Insights", "Ongoing Support", "Other"])
            msg = st.text_area("Your Message")
            
            submitted = st.form_submit_button("✦ Send Message")
            if submitted:
                st.success("Message sent! We'll get back to you within 24 hours.")
