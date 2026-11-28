<div align="center">

  <!-- Header Banner -->
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:2e3440,100:3b4252&height=220&section=header&text=Mahi%20Vyas&fontSize=52&fontColor=7dd3fc&animation=twinkling&desc=Full-Stack%20Developer%20%26%20AI%20Engineer&descSize=20&descAlignY=68&descColor=eceff4" width="100%" alt="Mahi Vyas Header" />

  <!-- Typing SVG Animation -->
  <a href="https://github.com/mahivyas001">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=2800&pause=1000&color=7DD3FC&center=true&vCenter=true&width=620&height=45&lines=Building+Intelligent+AI+Systems;Full-Stack+%26+Mobile+Development;Backend+Engineering+with+FastAPI;Exploring+AI+Security+%26+Code+Analysis" alt="Typing SVG" />
  </a>

  <br />

  <!-- Career Status Badge -->
  <a href="mailto:vyasmahi009@gmail.com">
    <img src="https://img.shields.io/badge/Status-Open%20to%20Internship%20Opportunities-7dd3fc?style=for-the-badge&logoColor=2e3440&labelColor=2e3440" alt="Open to Internship Opportunities" />
  </a>

  <br /><br />

  <!-- Profile Badges -->
  <img src="https://komarev.com/ghpvc/?username=mahivyas001&label=Profile%20Views&color=7dd3fc&style=flat-square" alt="Profile Views" />
  &nbsp;
  <a href="https://github.com/mahivyas001?tab=followers">
    <img src="https://img.shields.io/github/followers/mahivyas001?label=Followers&style=flat-square&color=7dd3fc&logo=github&logoColor=eceff4&labelColor=2e3440" alt="GitHub Followers" />
  </a>

</div>

---

## 👨‍💻 Who I Am

```typescript
interface DeveloperProfile {
  name: string;
  title: string;
  email: string;
  openTo: string[];
  focusAreas: string[];
  featuredWork: string[];
  profiles: {
    github: string;
    linkedin: string;
    leetcode: string;
  };
}

const mahi: DeveloperProfile = {
  name: "Mahi Vyas",
  title: "Full-Stack Developer & AI Engineer",
  email: "vyasmahi009@gmail.com",
  openTo: [
    "Internships",
    "Full-Stack Development",
    "AI/ML Engineering",
    "Backend Development"
  ],
  focusAreas: [
    "Autonomous AI Agents",
    "AI Security & Code Analysis",
    "Mobile & Full-Stack Development",
    "Backend Systems"
  ],
  featuredWork: [
    "code-review-agent",
    "diffsmith",
    "FinCue"
  ],
  profiles: {
    github: "https://github.com/mahivyas001",
    linkedin: "https://linkedin.com/in/mahivyas001",
    leetcode: "https://leetcode.com/u/Mahi010"
  }
};
```

---

## 🚀 Featured Projects

### 1. [Autonomous AI Code Review & Bug-Fixing Agent](https://github.com/mahivyas001/code-review-agent)

An intelligent code review agent that automates pull request reviews by pairing ReAct-based LLM reasoning with deep AST parsing and containerized sandbox validation.

<div align="center">
  <a href="https://github.com/mahivyas001/code-review-agent">
    <img src="https://github-readme-stats.vercel.app/api/pin/?username=mahivyas001&repo=code-review-agent&theme=nord&border_color=7dd3fc&title_color=7dd3fc&text_color=eceff4&bg_color=2e3440" alt="code-review-agent pin" />
  </a>
</div>

- **ReAct Agent Loop**: Synthesizes Gemini API reasoning with specialized tool executions (`get_ast_context`, `run_semgrep`, `execute_in_sandbox`).
- **Syntax-Aware AST Engine**: Uses Tree-sitter for function- and symbol-level code parsing beyond flat text diffs.
- **Static Vulnerability Scanning**: Integrates Semgrep to flag security risks and antipatterns across multiple languages.
- **Serverless Sandboxing**: Executes and validates proposed code fixes in isolated Modal containers prior to review submission.
- **GitHub PR Integration**: Implements FastAPI webhooks with HMAC-SHA256 signature verification to post inline feedback and fix proposals.

| Layer | Technologies & Implementations |
| :--- | :--- |
| **Reasoning Core** | Google Gemini API (ReAct Loop) |
| **Code & AST Parsing** | Tree-sitter, Unidiff |
| **Static Security Analysis** | Semgrep Runner |
| **Sandbox Execution** | Modal.com Serverless Sandboxes |
| **API & Webhook Engine** | FastAPI, Pydantic, HMAC-SHA256 |
| **VCS Integration** | GitHub REST API & Webhooks |

🔗 **Source Code**: [`github.com/mahivyas001/code-review-agent`](https://github.com/mahivyas001/code-review-agent)

---

### 2. [diffsmith — AI Patch Security & Injection Audit CLI](https://github.com/mahivyas001/diffsmith)

A specialized security CLI engineered to audit AI-generated code patches and accompanying issue descriptions for operational risks and prompt-injection patterns.

<div align="center">
  <a href="https://github.com/mahivyas001/diffsmith">
    <img src="https://github-readme-stats.vercel.app/api/pin/?username=mahivyas001&repo=diffsmith&theme=nord&border_color=7dd3fc&title_color=7dd3fc&text_color=eceff4&bg_color=2e3440" alt="diffsmith pin" />
  </a>
</div>

- **Security Rule Scanner (SEC001–SEC008)**: Detects operational tripwires including outbound socket/network calls, piped shell execution (`curl | sh`), command executions (`eval`, `exec`), and credential reads.
- **Prompt-Injection Shield (INJ001–INJ006)**: Inspects issue descriptions and added patch strings for instruction override, role impersonation, and secret exfiltration directives.
- **Empirical Evaluation**: Calibrated against a corpus of **5,123 real patches from SWE-bench**, identifying 186 flagged patches (3.63%) with zero false HIGH-severity alarms on benign sets.
- **Statistical Rigor**: Reports Wilson 95% confidence intervals and enforces strict separation of frozen held-out test sets to prevent evaluation contamination.
- **Experimental Model Layers**: Contains exploratory evaluation of CodeBERT and DeBERTa prompt-injection classifiers.

| Layer | Technologies & Implementations |
| :--- | :--- |
| **Architecture** | Python CLI (`argparse`), AST Analysis, Regular Expressions |
| **Security Auditing** | Rules SEC001–SEC008 (Shell pipes, credential reads, build hooks) |
| **Prompt Injection** | Rules INJ001–INJ006 (Override, role jailbreaks, exfiltration) |
| **Evaluation Data** | 5,123 SWE-bench Real Patches, Wilson 95% Confidence Intervals |
| **Research Artifacts** | CodeBERT & DeBERTa v3 Calibration Studies |

🔗 **Source Code**: [`github.com/mahivyas001/diffsmith`](https://github.com/mahivyas001/diffsmith)

---

### 3. [FinCue — Mobile Financial Intelligence Platform](https://github.com/mahivyas001/FinCue)

A full-stack, cross-platform financial mobile application designed to monitor market data, analyze stocks, and deliver actionable technical signals to users. *(Note: AI-assisted information and analysis application; not an automated trading system).*

<div align="center">
  <a href="https://github.com/mahivyas001/FinCue">
    <img src="https://github-readme-stats.vercel.app/api/pin/?username=mahivyas001&repo=FinCue&theme=nord&border_color=7dd3fc&title_color=7dd3fc&text_color=eceff4&bg_color=2e3440" alt="FinCue pin" />
  </a>
</div>

- **Cross-Platform Mobile UI**: Built with React Native, Expo Router, and NativeWind (Tailwind CSS) for clean, high-performance interactions.
- **Financial Visualizations**: Incorporates interactive chart representations using Victory Native and Lucide UI icons.
- **State Architecture**: Uses Zustand for client-side state synchronization, offline persistence, and smooth screen navigation.
- **FastAPI Signal Backend**: Powers data processing through modular REST routers and asynchronous background logging (`signal_log.db`).
- **Relational Storage**: Backed by SQLite with asynchronous background task logging, designed with migration pathways for PostgreSQL via SQLAlchemy.

| Layer | Technologies & Implementations |
| :--- | :--- |
| **Mobile App** | React Native, Expo Router, TypeScript |
| **Styling & Icons** | NativeWind (Tailwind CSS), Lucide React Native |
| **State & Charts** | Zustand, Victory Native Charts, Reanimated |
| **Backend Services** | FastAPI, Pydantic, asyncio, httpx |
| **Database & Cache** | SQLite, SQLAlchemy, BackgroundTasks |

🔗 **Frontend Repository**: [`github.com/mahivyas001/FinCue`](https://github.com/mahivyas001/FinCue)  
🔗 **Backend Repository**: [`github.com/mahivyas001/fincue-backend`](https://github.com/mahivyas001/fincue-backend)

---

## 🛠️ Tech Stack

### Programming Languages
<p align="left">
  <a href="https://skillicons.dev">
    <img src="https://skillicons.dev/icons?i=py,java,c,cpp,ts,js,rust,html,css" alt="Languages" />
  </a>
  <br />
  <img src="https://img.shields.io/badge/SQL-336791?style=flat-square&logo=postgresql&logoColor=white" alt="SQL" />
  <img src="https://img.shields.io/badge/Oracle_SQL-F80000?style=flat-square&logo=oracle&logoColor=white" alt="Oracle SQL" />
</p>

### Frontend & Mobile Development
<p align="left">
  <a href="https://skillicons.dev">
    <img src="https://skillicons.dev/icons?i=react,ts,threejs,html,css" alt="Frontend" />
  </a>
  <br />
  <img src="https://img.shields.io/badge/React_Native-61DAFB?style=flat-square&logo=react&logoColor=black" alt="React Native" />
  <img src="https://img.shields.io/badge/Expo_Router-000020?style=flat-square&logo=expo&logoColor=white" alt="Expo Router" />
  <img src="https://img.shields.io/badge/NativeWind-38BDF8?style=flat-square&logo=tailwindcss&logoColor=white" alt="NativeWind" />
  <img src="https://img.shields.io/badge/Zustand-443e38?style=flat-square&logo=react&logoColor=white" alt="Zustand" />
  <img src="https://img.shields.io/badge/WebGL-990000?style=flat-square&logo=webgl&logoColor=white" alt="WebGL" />
</p>

### Backend & API Development
<p align="left">
  <a href="https://skillicons.dev">
    <img src="https://skillicons.dev/icons?i=fastapi" alt="FastAPI" />
  </a>
  <br />
  <img src="https://img.shields.io/badge/REST_APIs-Architecture-2e3440?style=flat-square&labelColor=3b4252&color=7dd3fc" alt="REST APIs" />
  <img src="https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white" alt="Pydantic" />
  <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy" />
  <img src="https://img.shields.io/badge/Python-asyncio-3776AB?style=flat-square&logo=python&logoColor=white" alt="asyncio" />
  <img src="https://img.shields.io/badge/httpx-Async_HTTP-2e3440?style=flat-square&labelColor=3b4252&color=7dd3fc" alt="httpx" />
  <img src="https://img.shields.io/badge/WebSockets-Real--Time-2e3440?style=flat-square&labelColor=3b4252&color=7dd3fc" alt="WebSockets" />
  <img src="https://img.shields.io/badge/Third--Party_APIs-Integration-2e3440?style=flat-square&labelColor=3b4252&color=7dd3fc" alt="Third Party APIs" />
</p>

### Databases & Infrastructure
<p align="left">
  <a href="https://skillicons.dev">
    <img src="https://skillicons.dev/icons?i=postgres,sqlite,docker" alt="Databases and Infrastructure" />
  </a>
  <br />
  <img src="https://img.shields.io/badge/Docker_Compose-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker Compose" />
</p>

### AI & Machine Learning
<p align="left">
  <a href="https://skillicons.dev">
    <img src="https://skillicons.dev/icons?i=sklearn,pandas,numpy,opencv" alt="AI & ML" />
  </a>
  <br />
  <img src="https://img.shields.io/badge/Hugging_Face-Transformers-FFD21E?style=flat-square&logo=huggingface&logoColor=black" alt="Hugging Face" />
  <img src="https://img.shields.io/badge/CodeBERT-Code_Intelligence-2e3440?style=flat-square&labelColor=3b4252&color=7dd3fc" alt="CodeBERT" />
  <img src="https://img.shields.io/badge/LangGraph-Agent_Workflows-2e3440?style=flat-square&labelColor=3b4252&color=7dd3fc" alt="LangGraph" />
  <img src="https://img.shields.io/badge/Google_Gemini-API-8E75C2?style=flat-square&logo=googlegemini&logoColor=white" alt="Gemini API" />
  <img src="https://img.shields.io/badge/Anthropic_Claude-API-D97757?style=flat-square&logo=anthropic&logoColor=white" alt="Claude API" />
  <img src="https://img.shields.io/badge/OpenAI_GPT--4-API-412991?style=flat-square&logo=openai&logoColor=white" alt="GPT-4" />
  <img src="https://img.shields.io/badge/MediaPipe-Vision-00897B?style=flat-square&logo=google&logoColor=white" alt="MediaPipe" />
</p>

### Developer Tools & Design
<p align="left">
  <a href="https://skillicons.dev">
    <img src="https://skillicons.dev/icons?i=git,postman,figma" alt="Developer Tools" />
  </a>
  <br />
  <img src="https://img.shields.io/badge/Tree--sitter-AST_Parsing-2e3440?style=flat-square&labelColor=3b4252&color=7dd3fc" alt="Tree-sitter" />
  <img src="https://img.shields.io/badge/Semgrep-Static_Analysis-00D084?style=flat-square&logoColor=black" alt="Semgrep" />
  <img src="https://img.shields.io/badge/GitHub_Apps_API-Webhooks-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub Apps API" />
  <img src="https://img.shields.io/badge/Canva-Design-00C4CC?style=flat-square&logo=canva&logoColor=white" alt="Canva" />
  <img src="https://img.shields.io/badge/Framer-Prototyping-0055FF?style=flat-square&logo=framer&logoColor=white" alt="Framer" />
</p>

---

## 📊 GitHub Statistics

<div align="center">

  <!-- Stats & Top Langs Side-by-Side -->
  <img src="https://github-readme-stats.vercel.app/api?username=mahivyas001&show_icons=true&theme=nord&border_color=7dd3fc&title_color=7dd3fc&text_color=eceff4&icon_color=7dd3fc&bg_color=2e3440" height="175" alt="GitHub Stats" />
  &nbsp;
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=mahivyas001&layout=compact&theme=nord&border_color=7dd3fc&title_color=7dd3fc&text_color=eceff4&bg_color=2e3440" height="175" alt="Top Languages" />

  <br /><br />

  <!-- GitHub Streak Stats -->
  <img src="https://streak-stats.demolab.com/?user=mahivyas001&theme=nord&border=7dd3fc&fire=7dd3fc&ring=7dd3fc&currStreakLabel=7dd3fc&background=2e3440&currStreakNum=eceff4&sideNums=eceff4&sideLabels=eceff4&dates=eceff4" width="85%" alt="GitHub Streak" />

  <br /><br />

  <!-- GitHub Profile Trophies -->
  <img src="https://github-profile-trophy.vercel.app/?username=mahivyas001&theme=nord&no-frame=true&no-bg=true&margin-w=4&row=1&column=7" width="100%" alt="GitHub Trophies" />

</div>

---

## 📈 Contribution Activity

<div align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=mahivyas001&theme=nord&bg_color=2e3440&color=7dd3fc&line=7dd3fc&point=88c0d0&area=true&hide_border=false&border=7dd3fc" width="100%" alt="Contribution Graph" />
</div>

---

## 👥 Leadership & Activities

- **College Event Host**: Organized and hosted two online university-level events, coordinating schedule logistics, communications, and student participation.
- **Steam Varsity (KIIT University)**: Served on the Organizing Committee (OC) and as program host for *Steam Varsity*, a technical event fostering technical collaboration, peer learning, and hands-on engagement across campus departments.

---

## 🌐 Connect With Me

<div align="center">

  <a href="https://github.com/mahivyas001" target="_blank">
    <img src="https://img.shields.io/badge/GitHub-mahivyas001-2e3440?style=for-the-badge&logo=github&logoColor=eceff4&labelColor=3b4252&color=7dd3fc" alt="GitHub" />
  </a>
  &nbsp;
  <a href="https://linkedin.com/in/mahivyas001" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-Mahi%20Vyas-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=2e3440" alt="LinkedIn" />
  </a>
  &nbsp;
  <a href="https://leetcode.com/u/Mahi010" target="_blank">
    <img src="https://img.shields.io/badge/LeetCode-Mahi010-FFA116?style=for-the-badge&logo=leetcode&logoColor=white&labelColor=2e3440" alt="LeetCode" />
  </a>
  &nbsp;
  <a href="mailto:vyasmahi009@gmail.com">
    <img src="https://img.shields.io/badge/Email-vyasmahi009@gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white&labelColor=2e3440" alt="Email" />
  </a>

</div>

---

<div align="center">
  <!-- Footer Banner -->
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:2e3440,100:3b4252&height=100&section=footer" width="100%" alt="Footer" />
</div>
