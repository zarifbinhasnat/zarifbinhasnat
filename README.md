<!-- Header -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F2027,50:0F766E,100:2DD4BF&height=210&section=header&text=Zarif%20Bin%20Hasnat&fontSize=52&fontColor=FFFFFF&fontAlignY=36&desc=Final-year%20CSE%20%C2%B7%20Islamic%20University%20of%20Technology%20(IUT)&descSize=17&descAlignY=58&animation=fadeIn" alt="Zarif Bin Hasnat" width="100%"/>
</p>

<p align="center">
  <a href="https://github.com/zarifbinhasnat">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=900&color=2DD4BF&center=true&vCenter=true&width=640&lines=Building+software+for+the+city+I+live+in;Civic+tech+for+Dhaka%3A+traffic+apps%2C+plates%2C+signed+QR;Local-first+AI%3A+Bangla+OCR%2C+RAG%2C+on-device+models;Computer+vision+for+roads+and+rivers;Python+%C2%B7+JavaScript+%C2%B7+React+%C2%B7+React+Native+%C2%B7+PostgreSQL+%C2%B7+C%2B%2B" alt="Typing intro"/>
  </a>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=zarifbinhasnat&label=Profile%20views&color=0F766E&style=flat-square" alt="Profile views"/>
  <img src="https://img.shields.io/badge/IUT-CSE%20%C2%B7%207th%20semester-0F766E?style=flat-square" alt="IUT CSE 7th semester"/>
  <img src="https://img.shields.io/badge/Based%20in-Dhaka%2C%20Bangladesh-2DD4BF?style=flat-square" alt="Dhaka"/>
</p>

---

## About me

I'm a **final-year Computer Science and Engineering student (7th semester) at the Islamic University of Technology (IUT)**.
Most of what I build starts from a problem I can see on Dhaka's streets: unsafe roads, number plates no
camera can read, laws people can't look up, rivers eating their banks. I like taking those all the way from a
paper form or a messy dataset to something that runs in production.

```python
class Zarif:
    university   = "Islamic University of Technology (IUT), CSE"
    semester     = "7th (final year)"
    building_now = "Hello DMP + RoadSmart: citizen, officer and control-room apps for DMP"
    thesis       = "Predicting riverbank erosion in Bangladesh from satellite imagery"
    researching  = ["Bangla plate datasets", "Real vs AI image spectra", "Banglish NLP"]
    believes_in  = ["local-first AI", "privacy by default", "Bangla as a first-class language"]
    off_screen   = ["origami", "bonsai", "fishkeeping", "gardening", "competitive programming"]
```

---

## Featured work

<table>
<tr>
<td width="50%" valign="top">

### [Hello DMP + RoadSmart](https://github.com/AcerbicProjects/HelloDMP-RoadSmartIntegration)
<sub>React · TypeScript · Vite · Leaflet · Playwright</sub>

A working prototype of Dhaka Metropolitan Police's citizen app, extended with the **RoadSmart** road-safety proposal.
Three views in one app: **citizen**, **traffic officer** and **control room**, in Bangla and English. HMAC-signed QR
codes, SHA-256 photo fingerprints for evidence, offline support through a service worker, and 18 end-to-end flows plus
WCAG accessibility scans in the test suite.

</td>
<td width="50%" valign="top">

### DhakaPlate
<sub><b>Private, dataset paper in progress</b> · PyTorch · Ultralytics · custom annotator</sub>

A **Bangla licence-plate and vehicle-type dataset** from traffic enforcement-camera footage. AI labels first, people
verify: detectors draw every box and propose every plate reading, then reviewers accept or fix them in a browser
annotator I wrote. Faces and audio are stripped before release.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [Pandulipi](https://github.com/zarifbinhasnat/pandulipi)
<sub>Swift · macOS · Tesseract · Ollama vision models</sub>

Turns **scanned books into EPUBs, fully offline**, built for Bangla books first. Choose Tesseract or a local vision
model, compare both side by side on a random page, and get real chapters, a nested contents page and cleaned-up
paragraphs.

</td>
<td width="50%" valign="top">

### [Adhikar](https://github.com/zarifbinhasnat/adhikar)
<sub>React Native · Expo · Ollama (Qwen3 + BGE-M3) · RAG</sub>

**Know your rights, straight from the law.** Answers in Bangla, English or Banglish with a statute citation on every
line, a police-stop guide, and an evidence vault that seals recordings with SHA-256. All AI runs on a local machine.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### River Erosion (HydroMorph): my thesis
<sub><b>Private, undergraduate thesis</b> · SAM 3 · Google Earth Engine · ConvLSTM / U-Net</sub>

Predicting **riverbank erosion** on the Jamuna, Padma, Meghna, Teesta and Arial Khan from satellite imagery:
SAM 3 and NDWI for water masks, then a spatiotemporal model for where the bank goes next.

</td>
<td width="50%" valign="top">

### [StudyLens](https://github.com/zarifbinhasnat/studylens)
<sub>Swift · Python · Ollama · macOS widget</sub>

A tiny Mac app that sees **what** you are studying, labels it with an on-device model and shows a desktop widget with
focused time per subject. Screenshots never leave the machine.

</td>
</tr>
</table>

<details>
<summary><b>More projects</b> (click to expand)</summary>
<br>

| Project | What it is | Stack |
|---|---|---|
| [PPR-Bot](https://github.com/zarifbinhasnat/PPR-Bot) | Hand-built RAG chatbot over Bangladesh's Public Procurement Rules 2025. No LangChain: chunking, hybrid search, reranking and streaming all written from scratch. Gemini vision rescues a gazette full of legacy SutonnyMJ text. | Python, FastAPI, Gemini, SSE |
| Dispatch *(private)* | Booking and dispatch platform for a private-hire car service: quotes from zones and tariffs, live booking states, swappable map and flight providers. | FastAPI, PostGIS, Redis, React, React Native |
| Rickshaw Management System *(private)* | Registry for Dhaka's auto-rickshaws, built during my internship with Dhaka Metropolitan Police: signed-QR plates, division portal, print batches. | FastAPI, PostgreSQL |
| [freqgen](https://github.com/zarifbinhasnat/freqgen) | Research: telling real images from AI-generated ones in the frequency domain. | Python, NumPy, FFT, Jupyter |
| [PMVC-WNM](https://github.com/zarifbinhasnat/pmvc_wnm) | Phonetic multi-view co-training with noise modelling for Banglish emotion classification. | scikit-learn, pandas |
| [Weavora](https://github.com/zarifbinhasnat/Weavora) | AI academic platform: course-specific RAG tutor, AI grading from marking schemes, real-time chat. (CSE 4510) | React, TypeScript, Tailwind, Firebase, Gemini |
| [Bluecon](https://github.com/zarifbinhasnat/BlueCom) | Aquaculture farm and export management: traceability from farm to shipment, pricing, biosecurity alerts. (CSE 4508) | PostgreSQL, Express, React |
| [ML Mentor](https://github.com/zarifbinhasnat/ml-mentor-progress) | A 112-concept machine-learning journey, one lesson a day, from the first neuron to inference stacks. | Python, PyTorch |
| [Sprint](https://github.com/zarifbinhasnat/SprintPromise) | 90-day daily program: Python, DSA and FastAPI in one session. | Python, FastAPI |
| [CodeForces and other platforms](https://github.com/zarifbinhasnat/CodeForces-and-other-platforms) | Competitive programming solutions. | C++ |

</details>

---

## Tech stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,js,react,postgres,c,cpp&perline=10" alt="Python, JavaScript, React, PostgreSQL, C, C++"/>
  <br><br>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript"/>
  <img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React"/>
  <img src="https://img.shields.io/badge/React%20Native-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React Native"/>
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL"/>
  <img src="https://img.shields.io/badge/C-A8B9CC?style=for-the-badge&logo=c&logoColor=black" alt="C"/>
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white" alt="C++"/>
</p>

---

## GitHub in numbers

<p align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=zarifbinhasnat&show_icons=true&count_private=true&include_all_commits=true&hide_border=true&bg_color=0D1117&title_color=2DD4BF&icon_color=2DD4BF&text_color=C9D1D9" alt="GitHub stats"/>
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=zarifbinhasnat&layout=compact&langs_count=8&hide_border=true&bg_color=0D1117&title_color=2DD4BF&text_color=C9D1D9" alt="Top languages"/>
</p>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=zarifbinhasnat&hide_border=true&background=0D1117&ring=2DD4BF&fire=0F766E&currStreakLabel=2DD4BF&sideLabels=C9D1D9&currStreakNum=FFFFFF&sideNums=FFFFFF&dates=8B949E" alt="Contribution streak"/>
</p>

<p align="center">
  <img width="100%" src="https://github-readme-activity-graph.vercel.app/graph?username=zarifbinhasnat&bg_color=0D1117&color=C9D1D9&line=2DD4BF&point=FFFFFF&area=true&area_color=0F766E&hide_border=true" alt="Contribution graph"/>
</p>

<details>
<summary><b>Watch the snake eat my contributions</b></summary>
<br>
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zarifbinhasnat/zarifbinhasnat/output/github-snake-dark.svg"/>
    <img src="https://raw.githubusercontent.com/zarifbinhasnat/zarifbinhasnat/output/github-snake.svg" alt="Contribution snake"/>
  </picture>
</p>
</details>

---

<details>
<summary><b>What I'm exploring next</b></summary>
<br>

- Spatiotemporal models for satellite time series (ConvLSTM vs temporal transformers)
- Making small vision-language models good at Bangla script
- Tag and QR systems that can be verified offline
- Systems design for government services that have to work on slow networks and old phones

</details>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:2DD4BF,50:0F766E,100:0F2027&height=110&section=footer" width="100%" alt=""/>
</p>
