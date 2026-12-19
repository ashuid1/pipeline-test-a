from flask import Flask, render_template_string
from datetime import datetime, timezone

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CloudOps | CI/CD Demo</title>
    <style>
        :root {
            --bg: #0b1220;
            --panel: rgba(20, 32, 54, .78);
            --text: #eef4ff;
            --muted: #a8b7d1;
            --blue: #62a8ff;
            --cyan: #55e0d0;
            --line: rgba(160, 190, 230, .16);
        }
        * { box-sizing: border-box; }
        body {
            margin: 0;
            min-height: 100vh;
            font-family: Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif;
            color: var(--text);
            background:
                radial-gradient(circle at 15% 10%, rgba(50, 119, 220, .28), transparent 32%),
                radial-gradient(circle at 85% 80%, rgba(33, 190, 176, .16), transparent 30%),
                var(--bg);
        }
        .wrap { width: min(1100px, 92%); margin: 0 auto; padding: 28px 0 52px; }
        nav { display: flex; justify-content: space-between; align-items: center; gap: 16px; }
        .brand { display: flex; align-items: center; gap: 10px; font-weight: 800; letter-spacing: .3px; }
        .logo {
            width: 38px; height: 38px; border-radius: 12px; display: grid; place-items: center;
            color: #061321; font-weight: 900; background: linear-gradient(135deg, var(--cyan), var(--blue));
        }
        .status {
            border: 1px solid rgba(85, 224, 208, .35); color: #8af2e4;
            background: rgba(45, 190, 170, .09); border-radius: 999px; padding: 8px 13px;
            font-size: 12px; font-weight: 700;
        }
        .hero { padding: 76px 0 44px; max-width: 760px; }
        .eyebrow { color: var(--cyan); text-transform: uppercase; letter-spacing: 2px; font-size: 12px; font-weight: 800; }
        h1 { margin: 14px 0 18px; font-size: clamp(38px, 7vw, 68px); line-height: 1.04; letter-spacing: -2.5px; }
        h1 span { background: linear-gradient(90deg, #72b4ff, #65ead8); -webkit-background-clip: text; background-clip: text; color: transparent; }
        .intro { color: var(--muted); font-size: 17px; line-height: 1.75; max-width: 650px; }
        .actions { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 28px; }
        .btn { display: inline-block; text-decoration: none; padding: 12px 18px; border-radius: 12px; font-weight: 750; font-size: 14px; }
        .primary { color: #071321; background: linear-gradient(135deg, var(--cyan), #83baff); }
        .secondary { color: var(--text); border: 1px solid var(--line); background: rgba(255,255,255,.035); }
        .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-top: 18px; }
        .card {
            padding: 23px; border-radius: 18px; border: 1px solid var(--line);
            background: var(--panel); box-shadow: 0 18px 45px rgba(0,0,0,.16);
        }
        .icon {
            width: 42px; height: 42px; display: grid; place-items: center; border-radius: 13px;
            background: rgba(98,168,255,.12); color: #8bc1ff; font-size: 20px;
        }
        h2 { margin: 17px 0 8px; font-size: 18px; }
        .card p { margin: 0; color: var(--muted); font-size: 14px; line-height: 1.65; }
        .bottom {
            margin-top: 18px; display: flex; justify-content: space-between; align-items: center; gap: 16px;
            padding: 18px 21px; border: 1px solid var(--line); border-radius: 16px;
            background: rgba(255,255,255,.025); color: var(--muted); font-size: 13px;
        }
        .live { color: #8af2e4; font-weight: 750; }
        footer { text-align: center; color: #71829e; font-size: 12px; margin-top: 34px; }
        @media (max-width: 720px) {
            .hero { padding-top: 56px; }
            .grid { grid-template-columns: 1fr; }
            .bottom { align-items: flex-start; flex-direction: column; }
        }
    </style>
</head>
<body>
    <main class="wrap">
        <nav>
            <div class="brand"><div class="logo">C</div> CLOUDOPS</div>
            <div class="status">● APPLICATION ONLINE</div>
        </nav>

        <section class="hero">
            <div class="eyebrow">AWS • Jenkins • Docker • Ansible</div>
            <h1>Build. Deploy.<br><span>Keep moving forward.</span></h1>
            <p class="intro">
                Welcome to the CloudOps deployment demo. This application is delivered through
                an automated CI/CD pipeline, from source code to a running container.
            </p>
            <div class="actions">
                <a class="btn primary" href="/health">Check application health ↗</a>
                <a class="btn secondary" href="#workflow">Explore the workflow</a>
            </div>
        </section>

        <section class="grid" id="workflow">
            <article class="card">
                <div class="icon">⌘</div>
                <h2>Continuous Integration</h2>
                <p>Jenkins retrieves the latest source code and builds the application consistently.</p>
            </article>
            <article class="card">
                <div class="icon">▣</div>
                <h2>Containerized Delivery</h2>
                <p>Docker packages the application into a versioned image for repeatable deployment.</p>
            </article>
            <article class="card">
                <div class="icon">↗</div>
                <h2>Automated Deployment</h2>
                <p>Ansible deploys the image and checks that the application responds successfully.</p>
            </article>
        </section>

        <section class="bottom">
            <div><strong>Deployment status</strong><br><span class="live">● Running normally</span></div>
            <div>Service: Flask&nbsp; | &nbsp;Port: 5000&nbsp; | &nbsp;UTC: {{ current_time }}</div>
        </section>

        <footer>CloudOps CI/CD Demo · Built for learning AWS and Jenkins</footer>
    </main>
</body>
</html>
"""

@app.route("/")
def home():
    current_time = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    return render_template_string(PAGE, current_time=current_time)

@app.route("/health")
def health():
    return "Application is healthy", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

