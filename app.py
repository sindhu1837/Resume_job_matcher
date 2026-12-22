import json
import streamlit as st
import streamlit.components.v1 as components
from pypdf import PdfReader

st.set_page_config(page_title="Resume Job Matcher", page_icon="🎯")

# ---------- look and feel ----------
st.markdown("""
<style>
html { background: radial-gradient(circle at 20% 20%, #1e1b4b, #0b1020 60%) fixed; }
.stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
    background: transparent !important;
}
[data-testid="stTextArea"] div[data-baseweb="textarea"],
[data-testid="stTextArea"] textarea,
[data-testid="stFileUploaderDropzone"] {
    background: rgba(11, 16, 32, 0.55) !important;
    border: 1px solid rgba(34, 211, 238, 0.35) !important;
    border-radius: 12px !important;
    backdrop-filter: blur(6px);
    color: #E5E7EB !important;
}
[data-testid="stTextArea"] div[data-baseweb="textarea"]:focus-within {
    border-color: #22D3EE !important;
    box-shadow: 0 0 12px rgba(34, 211, 238, 0.45);
}
.stButton > button {
    background: transparent !important;
    border: 1px solid #22D3EE !important;
    color: #22D3EE !important;
    border-radius: 12px !important;
}
.stButton > button:hover {
    background: rgba(34, 211, 238, 0.15) !important;
    box-shadow: 0 0 14px rgba(34, 211, 238, 0.5);
}
[data-testid="stAlert"] {
    background: rgba(11, 16, 32, 0.55) !important;
    border: 1px solid rgba(124, 58, 237, 0.45);
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

particle_js = """
(function () {
  if (document.getElementById("tech-bg")) return;
  const canvas = document.createElement("canvas");
  canvas.id = "tech-bg";
  canvas.style.cssText = "position:fixed;top:0;left:0;width:100%;height:100%;z-index:-1;pointer-events:none;";
  document.body.appendChild(canvas);
  const ctx = canvas.getContext("2d");
  let w, h;
  function resize() { w = canvas.width = window.innerWidth; h = canvas.height = window.innerHeight; }
  resize();
  window.addEventListener("resize", resize);

  const symbols = ["0", "1", "</>", "{ }", "AI", "()", "=>", "01", "py", "sql"];
  const nodes = [];
  for (let i = 0; i < 70; i++) {
    nodes.push({ x: Math.random() * w, y: Math.random() * h,
                 vx: (Math.random() - 0.5) * 0.6, vy: (Math.random() - 0.5) * 0.6 });
  }
  const chars = [];
  for (let i = 0; i < 25; i++) {
    chars.push({ x: Math.random() * w, y: Math.random() * h,
                 s: symbols[Math.floor(Math.random() * symbols.length)],
                 v: 0.3 + Math.random() * 0.7, size: 12 + Math.random() * 10 });
  }

  function draw() {
    ctx.clearRect(0, 0, w, h);
    for (const n of nodes) {
      n.x += n.vx; n.y += n.vy;
      if (n.x < 0 || n.x > w) n.vx *= -1;
      if (n.y < 0 || n.y > h) n.vy *= -1;
      ctx.beginPath();
      ctx.arc(n.x, n.y, 2, 0, Math.PI * 2);
      ctx.fillStyle = "rgba(34, 211, 238, 0.8)";
      ctx.fill();
    }
    for (let i = 0; i < nodes.length; i++) {
      for (let j = i + 1; j < nodes.length; j++) {
        const dx = nodes[i].x - nodes[j].x, dy = nodes[i].y - nodes[j].y;
        const d = Math.sqrt(dx * dx + dy * dy);
        if (d < 130) {
          ctx.beginPath();
          ctx.moveTo(nodes[i].x, nodes[i].y);
          ctx.lineTo(nodes[j].x, nodes[j].y);
          ctx.strokeStyle = "rgba(124, 58, 237," + (0.35 * (1 - d / 130)) + ")";
          ctx.stroke();
        }
      }
    }
    for (const c of chars) {
      c.y -= c.v;
      if (c.y < -20) { c.y = h + 20; c.x = Math.random() * w; }
      ctx.font = c.size + "px monospace";
      ctx.fillStyle = "rgba(167, 139, 250, 0.35)";
      ctx.fillText(c.s, c.x, c.y);
    }
    requestAnimationFrame(draw);
  }
  draw();
})();
"""

components.html(
    "<script>const d = window.parent.document;"
    "if (!d.getElementById('tech-bg-script')) {"
    "const s = d.createElement('script'); s.id = 'tech-bg-script';"
    "s.textContent = " + json.dumps(particle_js) + ";"
    "d.body.appendChild(s);}</script>",
    height=0,
)

# ---------- your matcher logic ----------
known_skills = []
file = open("skills.txt")
for line in file:
    known_skills.append(line.strip().lower())
file.close()

def find_skills(text, known_skills):
    for mark in [",", ":", ".", ";", "/"]:
        text = text.replace(mark, " ")
    words = text.split()
    padded = " " + " ".join(words) + " "
    found = []
    for skill in known_skills:
        if " " + skill + " " in padded:
            found.append(skill)
    return found

# ---------- the page ----------
st.title("🎯 Resume Job Matcher")

resume_file = st.file_uploader("Upload your resume (.txt or .pdf)", type=["txt", "pdf"])
if resume_file is not None:
    if resume_file.name.endswith(".pdf"):
        reader = PdfReader(resume_file)
        resume_text = ""
        for page in reader.pages:
            resume_text = resume_text + (page.extract_text() or "")
    else:
        resume_text = resume_file.read().decode("utf-8")
else:
    resume_text = st.text_area("Or paste your resume here")

job_text = st.text_area("Paste the job description here")

if st.button("Check match"):
    my_skills = find_skills(resume_text.lower(), known_skills)
    job_skills = find_skills(job_text.lower(), known_skills)

    if len(job_skills) == 0:
        st.write("No known skills found in the job description.")
    else:
        have = []
        missing = []
        for skill in job_skills:
            if skill in my_skills:
                have.append(skill)
            else:
                missing.append(skill)
        score = len(have) / len(job_skills) * 100
        st.success("✅ Skills I have: " + ", ".join(have))
        st.warning("📚 Skills I need to learn: " + ", ".join(missing))
        st.metric("Match score", str(round(score, 1)) + " %")
        st.progress(int(score))
        if score == 100:
            st.balloons()