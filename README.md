<!-- Header -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F2027,50:0F766E,100:2DD4BF&height=210&section=header&text=Zarif%20Bin%20Hasnat&fontSize=52&fontColor=FFFFFF&fontAlignY=36&desc=Final-year%20CSE%20%C2%B7%20Islamic%20University%20of%20Technology%20(IUT)&descSize=17&descAlignY=58&animation=fadeIn" alt="Zarif Bin Hasnat" width="100%"/>
</p>

<p align="center">
  <a href="https://github.com/zarifbinhasnat">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=900&color=2DD4BF&center=true&vCenter=true&width=640&lines=Building+software+for+the+city+I+live+in;Civic+tech+for+Dhaka%3A+registries%2C+plates%2C+signed+QR;Local-first+AI%3A+Bangla+OCR%2C+RAG%2C+on-device+models;Computer+vision+for+roads+and+rivers;Oracle+%C2%B7+.NET+%C2%B7+Angular+%C2%B7+FastAPI+%C2%B7+PyTorch" alt="Typing intro"/>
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
Most of what I build starts from a problem I can see on Dhaka's streets: unregistered e-rickshaws, number plates no
camera can read, laws people can't look up, rivers eating their banks. I like taking those all the way from a
paper form or a messy dataset to something that runs in production.

```python
class Zarif:
    university   = "Islamic University of Technology (IUT), CSE"
    semester     = "7th (final year)"
    building_now = "A city-wide e-rickshaw registry: applications, bills, signed QR plates"
    researching  = ["Riverbank erosion prediction", "Bangla plate datasets", "Real vs AI image spectra"]
    believes_in  = ["local-first AI", "privacy by default", "Bangla as a first-class language"]
    off_screen   = ["origami", "bonsai", "fishkeeping", "gardening", "competitive programming"]
```

---

## Featured work

<table>
<tr>
<td width="50%" valign="top">

### DNCC E-Rickshaw Registry
<sub><b>Private</b> · Oracle · .NET 10 · Angular · Ed25519</sub>

The registration system for battery rickshaws in Dhaka North: zone offices take paper applications, the system checks
them, bills go out by SMS, and paid rickshaws get a printed plate with an **Ed25519-signed QR**. Anyone can scan a
plate and see whether it is genuine and its live status. Hardened for the open internet (CSP with Trusted Types, CSRF,
rate limits, encrypted personal data), with Bangla plate typography shaped through HarfBuzz.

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

### River Erosion (HydroMorph)
<sub><b>Private, thesis</b> · SAM 3 · Google Earth Engine · ConvLSTM / U-Net</sub>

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
| Rickshaw Management System *(private)* | The first version of the plate registry, built during my internship with Dhaka Metropolitan Police: signed-QR plates, division portal, print batches. | FastAPI, PostgreSQL |
| [freqgen](https://github.com/zarifbinhasnat/freqgen) | Research: telling real images from AI-generated ones in the frequency domain. | Python, NumPy, FFT, Jupyter |
| [PMVC-WNM](https://github.com/zarifbinhasnat/pmvc_wnm) | Phonetic multi-view co-training with noise modelling for Banglish emotion classification. | scikit-learn, pandas |
| [A better model for Dhaka City](https://github.com/zarifbinhasnat/a-better-model-for-dhaka-city) | Vehicle and plate detection pilot on Dhaka traffic video, with detector model-selection research (YOLO vs RF-DETR). | PyTorch, YOLO |
| [Weavora](https://github.com/zarifbinhasnat/Weavora) | AI academic platform: course-specific RAG tutor, AI grading from marking schemes, real-time chat. (CSE 4510) | React, TypeScript, Tailwind, Firebase, Gemini |
| [Bluecon](https://github.com/zarifbinhasnat/BlueCom) | Aquaculture farm and export management: traceability from farm to shipment, pricing, biosecurity alerts. (CSE 4508) | PostgreSQL, Express, React |
| [ML Mentor](https://github.com/zarifbinhasnat/ml-mentor-progress) | A 112-concept machine-learning journey, one lesson a day, from the first neuron to inference stacks. | Python, PyTorch |
| [Sprint](https://github.com/zarifbinhasnat/SprintPromise) | 90-day daily program: Python, DSA and FastAPI in one session. | Python, FastAPI |
| [CodeForces and other platforms](https://github.com/zarifbinhasnat/CodeForces-and-other-platforms) | Competitive programming solutions. | C++ |

</details>

---

## Tech stack

<p align="center"><b>Languages</b><br><br>
  <img src="https://skillicons.dev/icons?i=c,cpp,py,cs,swift,ts,js,html,css,bash&perline=10" alt="Languages"/>
</p>

<p align="center"><b>Backend and databases</b><br><br>
  <img src="https://skillicons.dev/icons?i=dotnet,fastapi,nodejs,express,postgres,mysql,redis&perline=10" alt="Backend"/>
  <br>
  <img src="https://img.shields.io/badge/Oracle-F80000?style=for-the-badge&logoColor=white" alt="Oracle"/>
  <img src="https://img.shields.io/badge/EF%20Core-512BD4?style=for-the-badge&logo=dotnet&logoColor=white" alt="EF Core"/>
  <img src="https://img.shields.io/badge/PostGIS-336791?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostGIS"/>
</p>

<p align="center"><b>Frontend and mobile</b><br><br>
  <img src="https://skillicons.dev/icons?i=angular,react,tailwind,vite,firebase&perline=10" alt="Frontend"/>
  <br>
  <img src="https://img.shields.io/badge/React%20Native-20232A?style=for-the-badge&logo=react&logoColor=61DAFB" alt="React Native"/>
  <img src="https://img.shields.io/badge/Expo-000020?style=for-the-badge&logo=expo&logoColor=white" alt="Expo"/>
  <img src="https://img.shields.io/badge/Swift%20for%20macOS-F05138?style=for-the-badge&logo=swift&logoColor=white" alt="Swift"/>
</p>

<p align="center"><b>AI, ML and computer vision</b><br><br>
  <img src="https://skillicons.dev/icons?i=pytorch,sklearn&perline=10" alt="ML"/>
  <br>
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" alt="NumPy"/>
  <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas"/>
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV"/>
  <img src="https://img.shields.io/badge/Ultralytics%20YOLO-111F68?style=for-the-badge&logoColor=white" alt="Ultralytics YOLO"/>
  <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama"/>
  <img src="https://img.shields.io/badge/Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini"/>
  <img src="https://img.shields.io/badge/Tesseract%20OCR-3C6EB4?style=for-the-badge&logoColor=white" alt="Tesseract"/>
  <img src="https://img.shields.io/badge/Earth%20Engine-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google Earth Engine"/>
  <img src="https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Jupyter"/>
  <img src="https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" alt="Kaggle"/>
</p>

<p align="center"><b>Tools and infrastructure</b><br><br>
  <img src="https://skillicons.dev/icons?i=git,github,docker,nginx,linux,latex,arduino&perline=10" alt="Tools"/>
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
