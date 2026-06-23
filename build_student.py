import base64, os

BASE = os.path.dirname(os.path.abspath(__file__))
TH = os.path.join(BASE, "..", "RISE_TF_Onboarding", "thumbs")  # reuse rendered thumbnails

posters = [
    ("alzheimers-ca1-pruning",
     "Synaptic Pruning &amp; Neuronal Death in Alzheimer&rsquo;s: Memory Recall in a CA1 Hippocampal Model",
     "Bellaria, Cho, Liu, Rocha, Sun", "Alzheimer&rsquo;s &middot; CA1"),
    ("schizophrenia-c4-pruning-ping",
     "C4 Protein Levels, Synaptic Pruning &amp; Gamma Oscillations as a Biomarker for Schizophrenia",
     "Goldklang, Song, Wan, Wise, Xu", "Schizophrenia &middot; PING"),
    ("ptsd-fear-extinction-des",
     "Simulating Direct Electrical Stimulation to Restore Fear-Extinction Balance in PTSD",
     "Ji, Rai, Roche, Stein", "PTSD &middot; SNN + Mean-Field"),
    ("autism-mirror-neuron",
     "Atypical Hemispheric Weighting &amp; Mirror Neuron System Dynamics in Autism Spectrum Disorder",
     "Bock, Pena, Kovalev-Sheinberg, Zilla", "Autism &middot; Wilson-Cowan"),
    ("emotion-recognition-circuit",
     "Biologically Representative ML-Based Emotion Recognition Circuit for Social Impairment Disorders",
     "Sandholm, Tardif, Cai, Hamerling, Douieb", "Autism/ScZ &middot; ML circuit"),
    ("bdnf-probdnf-signaling",
     "Multiscale Framework Modeling BDNF&ndash;proBDNF Bifurcation Dynamics in CNS Neurotrophin Signaling",
     "Choi, Liu, Moorjani, Murthy, Ramani", "Neurotrophin &middot; Systems Bio"),
    ("mptp-dopaminergic-mitochondria",
     "Simulating Mitochondrial Failure in a Dopaminergic Neuron with Increasing MPP+ Neurotoxin",
     "Duh, Ganji, Ho, Moini, Wang", "Parkinson&rsquo;s &middot; Dopamine"),
    ("opioid-vta-nac-reward",
     "Opioid-Induced Alterations in VTA&ndash;NAc Circuits: A Hybrid Biophysical-RL Reward Model",
     "Avineni, Lee, Yadav, Yang", "Reward &middot; VTA-NAc"),
    ("huntingtons-gut-microbiome",
     "Neural Consequences of Gut Microbiome Dysbiosis in Huntington&rsquo;s Disease",
     "LeSon, Liu, Mishra, Shen", "Huntington&rsquo;s &middot; Gut-Brain"),
    ("ms-demyelination-reflex-arc",
     "MS-Induced Demyelination with NMDA- and GABA&#8342;-Mediated Dysregulation in the Reflex Arc",
     "Arakelian, Kowalczyk, Oring, Madhira", "Multiple Sclerosis &middot; Reflex Arc"),
    ("neuroinflammatory-hippocampus",
     "Single-Cell Transcriptomics: Shared Neuroinflammatory Pathways in Aging &amp; Radiation Injury",
     "Hu, Ji, Kuai, Xuan, Zhang", "Neuroinflammation &middot; scRNA"),
]

def b64(slug):
    with open(os.path.join(TH, slug + ".jpg"), "rb") as f:
        return base64.b64encode(f.read()).decode()

cards = []
for slug, title, authors, tag in posters:
    cards.append(f'''      <a class="poster" href="posters/{slug}.pdf" target="_blank" rel="noopener">
        <div class="poster-img"><img loading="lazy" src="data:image/jpeg;base64,{b64(slug)}" alt="{title}"></div>
        <div class="poster-body">
          <span class="tag">{tag}</span>
          <h3>{title}</h3>
          <p class="authors">{authors}</p>
          <span class="view">View full poster (PDF) &rarr;</span>
        </div>
      </a>''')
cards_html = "\n".join(cards)

HTML = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BU RISE Computational Neuroscience &mdash; Student Setup Guide</title>
<style>
  :root{{
    --ink:#11203b; --ink-soft:#42536e; --muted:#6b7a93;
    --brand:#cc0000; --brand-dk:#990000; --accent:#2f6df0; --green:#147a3d;
    --bg:#f6f7fb; --card:#ffffff; --line:#e4e8f0; --code-bg:#0f1729; --code-ink:#e6edff;
  }}
  *{{box-sizing:border-box;}}
  html{{scroll-behavior:smooth;}}
  body{{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
    color:var(--ink);background:var(--bg);line-height:1.6;}}
  a{{color:var(--accent);text-decoration:none;}}
  a:hover{{text-decoration:underline;}}
  .wrap{{max-width:1040px;margin:0 auto;padding:0 24px;}}

  nav{{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.92);backdrop-filter:blur(8px);
    border-bottom:1px solid var(--line);}}
  nav .wrap{{display:flex;align-items:center;gap:22px;height:58px;}}
  nav .brand{{font-weight:800;color:var(--brand);letter-spacing:.2px;margin-right:auto;}}
  nav a{{color:var(--ink-soft);font-size:14px;font-weight:600;}}
  nav a:hover{{color:var(--brand);text-decoration:none;}}
  @media(max-width:760px){{nav a.hide-sm{{display:none;}}}}

  header.hero{{background:linear-gradient(135deg,#7a0000,#cc0000 55%,#e3565b);color:#fff;padding:64px 0 56px;}}
  .hero .kicker{{text-transform:uppercase;letter-spacing:3px;font-size:13px;font-weight:700;opacity:.85;}}
  .hero h1{{font-size:40px;line-height:1.15;margin:14px 0 12px;font-weight:800;max-width:820px;}}
  .hero p{{font-size:18px;max-width:700px;opacity:.96;margin:0 0 26px;}}
  .hero .btns{{display:flex;gap:12px;flex-wrap:wrap;}}
  .btn{{display:inline-block;padding:11px 20px;border-radius:10px;font-weight:700;font-size:15px;}}
  .btn.solid{{background:#fff;color:var(--brand-dk);}}
  .btn.ghost{{border:1.5px solid rgba(255,255,255,.7);color:#fff;}}
  .btn:hover{{text-decoration:none;transform:translateY(-1px);}}

  section{{padding:54px 0;border-bottom:1px solid var(--line);}}
  section h2{{font-size:28px;font-weight:800;margin:0 0 6px;}}
  section .lead{{color:var(--muted);font-size:16px;margin:0 0 28px;max-width:760px;}}
  .eyebrow{{color:var(--brand);font-weight:700;font-size:13px;letter-spacing:2px;text-transform:uppercase;}}

  /* numbered step blocks */
  .stepblock{{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:26px 28px;
    margin-bottom:20px;box-shadow:0 1px 2px rgba(16,32,59,.04);}}
  .stepblock .head{{display:flex;align-items:center;gap:14px;margin-bottom:10px;}}
  .stepblock .n{{flex:none;width:38px;height:38px;border-radius:10px;background:var(--brand);color:#fff;
    font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center;}}
  .stepblock h3{{margin:0;font-size:21px;}}
  .stepblock p{{margin:8px 0;color:var(--ink-soft);font-size:15px;}}
  .stepblock ul{{margin:10px 0;padding-left:20px;color:var(--ink-soft);font-size:15px;}}
  .stepblock li{{margin:6px 0;}}
  .stepblock .sub{{color:var(--muted);font-size:13px;font-weight:700;letter-spacing:.3px;text-transform:uppercase;margin-top:18px;}}

  .cta{{display:inline-block;margin:6px 0 2px;padding:10px 18px;border-radius:10px;background:var(--brand);
    color:#fff;font-weight:700;font-size:15px;}}
  .cta:hover{{text-decoration:none;background:var(--brand-dk);}}
  .cta.blue{{background:var(--accent);}} .cta.blue:hover{{background:#1f55c8;}}

  pre{{background:var(--code-bg);color:var(--code-ink);border-radius:12px;padding:16px 18px;overflow:auto;
    font-family:"SF Mono",Menlo,Consolas,monospace;font-size:13.5px;line-height:1.7;margin:12px 0;}}
  pre .c{{color:#7f93c0;}} pre .k{{color:#7ee2b8;}} pre .s{{color:#ffd479;}}
  code.inl{{background:#eef1f8;color:#21314f;padding:2px 7px;border-radius:6px;font-size:13px;
    font-family:"SF Mono",Menlo,Consolas,monospace;}}

  .note{{background:#fff8e6;border:1px solid #f0dca0;border-radius:12px;padding:15px 18px;font-size:14.5px;color:#5c4a13;margin:14px 0;}}
  .tip{{background:#eaf3ff;border:1px solid #b9d4ff;border-radius:12px;padding:15px 18px;font-size:14.5px;color:#143a73;margin:14px 0;}}
  .why{{background:#f3fbf6;border:1px solid #c2e8d2;border-radius:12px;padding:15px 18px;font-size:14.5px;color:#16513a;margin:14px 0;}}

  .gallery{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px;margin-top:10px;}}
  .poster{{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;
    display:flex;flex-direction:column;transition:transform .15s,box-shadow .15s;color:inherit;}}
  .poster:hover{{transform:translateY(-3px);box-shadow:0 10px 28px rgba(16,32,59,.12);text-decoration:none;}}
  .poster-img{{background:#1c2740;aspect-ratio:4/3;overflow:hidden;display:flex;align-items:center;justify-content:center;}}
  .poster-img img{{width:100%;height:100%;object-fit:cover;object-position:top;}}
  .poster-body{{padding:16px 16px 18px;display:flex;flex-direction:column;gap:6px;flex:1;}}
  .poster .tag{{font-size:11.5px;font-weight:700;color:var(--brand);letter-spacing:.4px;text-transform:uppercase;}}
  .poster h3{{margin:0;font-size:15px;line-height:1.35;color:var(--ink);}}
  .poster .authors{{margin:0;font-size:13px;color:var(--muted);}}
  .poster .view{{margin-top:auto;font-size:13px;font-weight:700;color:var(--accent);padding-top:8px;}}

  footer{{padding:40px 0 60px;color:var(--muted);font-size:14px;text-align:center;}}
</style>
</head>
<body>

<nav><div class="wrap">
  <span class="brand">BU&nbsp;RISE &middot; Comp Neuro</span>
  <a href="#anaconda">1. Anaconda</a>
  <a href="#github">2. GitHub</a>
  <a href="#cs50">3. cs50</a>
  <a href="#neuron" class="hide-sm">NEURON</a>
  <a href="#projects">Projects</a>
</div></nav>

<header class="hero"><div class="wrap">
  <div class="kicker">Computational Neuroscience &middot; Student Setup Guide</div>
  <h1>Welcome to the lab &mdash; let&rsquo;s get your computer ready.</h1>
  <p>We&rsquo;re so glad you&rsquo;re here! This page walks you through the three things to set up before we
     start coding: <strong>Anaconda</strong>, a <strong>GitHub account</strong>, and the <strong>cs50 course</strong>.
     Take it one step at a time &mdash; you&rsquo;ll be ready in about 20&ndash;30 minutes.</p>
  <div class="btns">
    <a class="btn solid" href="#anaconda">Start with Step 1 &rarr;</a>
    <a class="btn ghost" href="#cs50">Join the course</a>
  </div>
</div></header>

<main class="wrap">

<!-- STEP 1: ANACONDA -->
<section id="anaconda">
  <div class="eyebrow">Step 1</div>
  <h2>Install Anaconda</h2>
  <p class="lead">Anaconda is a free, beginner-friendly toolkit for Python that installs the language plus a
     visual way to manage everything in one place.</p>

  <div class="stepblock">
    <div class="head"><span class="n">1</span><h3>Why we use Anaconda</h3></div>
    <p>As a lab, we all need to be running the <strong>same versions of the same packages</strong>. When everyone&rsquo;s
       setup matches, code that works on one computer works on everyone&rsquo;s &mdash; and when something breaks, we can
       actually help you fix it.</p>
    <div class="why">
      Anaconda gives us two things: <strong>(1) standardization</strong> &mdash; we can all share the exact same
      package versions &mdash; and <strong>(2) a friendly way to manage packages together</strong>, including a
      point-and-click app (Anaconda Navigator) if you&rsquo;d rather not use the command line.
    </div>
    <p class="sub">Download &amp; install</p>
    <p>Grab the installer for your operating system and run it with the default options:</p>
    <p><a class="cta" href="https://www.anaconda.com/download" target="_blank" rel="noopener">Download Anaconda &rarr;</a></p>
  </div>

  <div class="stepblock">
    <div class="head"><span class="n">2</span><h3>Create an environment for this class</h3></div>
    <p>An &ldquo;environment&rdquo; is a self-contained box of packages just for our class, so it never collides with
       anything else on your computer. Open the <strong>Anaconda Prompt</strong> (Windows) or
       <strong>Terminal</strong> (Mac) and run:</p>
    <pre><span class="c"># create a class environment with Python and our starter packages</span>
<span class="k">conda</span> create -n riseneuro python=3.11 numpy scipy matplotlib jupyter
<span class="c"># turn it on (do this every time you work on class code)</span>
<span class="k">conda</span> activate riseneuro</pre>
    <p>We&rsquo;ll share the exact package list as we add more tools, so you can keep your environment in sync with the lab.</p>

    <div class="note">
      <strong>Already have your own Python setup?</strong> That&rsquo;s totally fine &mdash; if you&rsquo;re comfortable
      without Anaconda, feel free to use what you know. Just please <strong>create a dedicated environment for this
      class</strong>. Some of what we do has dependencies that may differ from what you&rsquo;re used to, and a separate
      environment keeps those differences from breaking your other projects.
    </div>
  </div>
</section>

<!-- STEP 2: GITHUB -->
<section id="github">
  <div class="eyebrow">Step 2</div>
  <h2>Create a GitHub account</h2>
  <p class="lead">GitHub is how you&rsquo;ll log into the cs50 course and where a lot of coding tools live. It&rsquo;s free.</p>

  <div class="stepblock">
    <div class="head"><span class="n">1</span><h3>Sign up</h3></div>
    <ul>
      <li>Go to GitHub and create a free account. Use an email you check regularly and pick a username you&rsquo;re happy sharing.</li>
      <li>Verify your email when GitHub asks &mdash; you&rsquo;ll need a verified account to join the course in Step 3.</li>
    </ul>
    <p><a class="cta blue" href="https://github.com/signup" target="_blank" rel="noopener">Create a GitHub account &rarr;</a></p>
    <div class="tip">
      Keep your GitHub username and password somewhere safe &mdash; you&rsquo;ll use this same login for the cs50 coding
      environment, so you&rsquo;ll be reaching for it a lot.
    </div>
  </div>
</section>

<!-- STEP 3: CS50 -->
<section id="cs50">
  <div class="eyebrow">Step 3</div>
  <h2>Join the cs50 course</h2>
  <p class="lead">cs50 is where you&rsquo;ll learn Python through guided lessons with videos, and where your work gets
     auto-graded so you get instant feedback.</p>

  <div class="stepblock">
    <div class="head"><span class="n">1</span><h3>Join our class</h3></div>
    <p>Click the invite link below and sign in with the GitHub account you just made. This adds you to our course:</p>
    <p><a class="cta" href="https://submit.cs50.io/invites/0553c95fb2ce4d0984806fe6acc5275c" target="_blank" rel="noopener">Join the RISE cs50 course &rarr;</a></p>
  </div>

  <div class="stepblock">
    <div class="head"><span class="n">2</span><h3>Where to learn &amp; where to code</h3></div>
    <ul>
      <li><strong>Lessons &amp; videos:</strong> <a href="https://cs50.harvard.edu/python/2022/" target="_blank" rel="noopener">cs50.harvard.edu/python/2022</a></li>
      <li><strong>Code in your browser:</strong> <a href="http://code.cs50.io/" target="_blank" rel="noopener">code.cs50.io</a> &mdash; please use <strong>Chrome or Microsoft Edge</strong> (the in-browser editor needs one of these).</li>
      <li><strong>Help docs:</strong> <a href="https://cs50.readthedocs.io/" target="_blank" rel="noopener">cs50.readthedocs.io</a></li>
    </ul>
  </div>

  <div class="stepblock">
    <div class="head"><span class="n">3</span><h3>How to do &amp; submit an exercise</h3></div>
    <p>Each exercise has a <strong>slug</strong> &mdash; the path to that exercise in the course
       (for example: <code class="inl">cs50/problems/2022/python/playback</code>). The basic rhythm is the same every time:</p>
    <pre><span class="c"># 1. Open the editor and create the file (name it after the exercise)</span>
<span class="k">code</span> hello.py

<span class="c"># 2. Run it to make sure it works</span>
<span class="k">python</span> hello.py

<span class="c"># 3. Check it against the autograder using the slug</span>
<span class="k">check50</span> cs50/problems/2022/python/hello

<span class="c"># 4. When all checks pass, submit it</span>
<span class="k">submit50</span> cs50/problems/2022/python/hello</pre>
    <p>If <code class="inl">check50</code> shows green checks, you&rsquo;re good to <code class="inl">submit50</code>. Don&rsquo;t worry if it takes a couple tries &mdash; that&rsquo;s normal.</p>
  </div>
</section>

<!-- NEURON -->
<section id="neuron">
  <div class="eyebrow">Looking ahead</div>
  <h2>NEURON (we&rsquo;ll install this together later)</h2>
  <p class="lead">Later in the program we&rsquo;ll move from simple neuron models to richer, more realistic ones using a
     Python package called <strong>NEURON</strong>.</p>
  <div class="stepblock">
    <p><strong>You don&rsquo;t need to install NEURON right now.</strong> We&rsquo;ll set it up together as a group when we
       get to bigger models, so everyone ends up with a matching, working install. For now, you&rsquo;re welcome to skim
       the docs to get a feel for what it does:</p>
    <ul>
      <li>What is NEURON? &mdash; <a href="https://www.neuron.yale.edu/neuron/what_is_neuron" target="_blank" rel="noopener">neuron.yale.edu</a></li>
      <li>Documentation &mdash; <a href="https://nrn.readthedocs.io/" target="_blank" rel="noopener">nrn.readthedocs.io</a></li>
    </ul>
  </div>
</section>

<!-- PROJECTS -->
<section id="projects">
  <div class="eyebrow">Where this leads</div>
  <h2>Projects from last year&rsquo;s cohort</h2>
  <p class="lead">By the end of the program, you&rsquo;ll build and present a computational model of a real
     neurological or psychiatric system &mdash; just like these students did. Click any poster to take a look.</p>
  <div class="gallery">
{cards_html}
  </div>
</section>

</main>

<footer><div class="wrap">
  BU RISE Computational Neuroscience &middot; Student Setup Guide &middot; Welcome aboard!
</div></footer>

</body>
</html>'''

with open(os.path.join(BASE, "index.html"), "w") as f:
    f.write(HTML)
print("wrote student index.html", round(len(HTML)/1024,1), "KB")
