# Software Testing & Development Learning Website

The Flask app is in `Learning_app.py`. It serves a searchable learning library with a category dropdown and topic detail pages. The supplied reference images' topics are included under Python, Java, PHP, Software Testing, .NET Framework, B.Tech/MCA, Trending Technology, Web Technology, Database, Cloud Computing, Big Data Technologies, and Important Tutorials.

## Run on Windows

From this directory:

```powershell
..\.venv\Scripts\python.exe -m pip install -r requirements.txt
..\.venv\Scripts\python.exe Learning_app.py
```

Open `http://127.0.0.1:5000` in a browser.

## Run browser automation

Keep the website running in one terminal. In a second terminal, from this directory, install the test dependencies and run the Robot Framework suite:

```powershell
..\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
..\.venv\Scripts\robot.exe tests\Learning_Hub_Automation.robot
```

The browser tests cover the homepage, topic search, category filters, and topic detail pages.

## Deploy with Render and use your domain

The repository-root `render.yaml` configures Render to build this folder and add `learningtestdevacademy.com` to the web service. To deploy:

1. Push the repository to GitHub and connect it to Render.
2. Create a Blueprint from the repository root, where `render.yaml` is located. Review the service plan and any costs before confirming.
3. After the service deploys, open its **Custom Domains** settings in Render and copy the DNS records Render provides.
4. Sign in to the company where you registered the domain, add those records, then verify the domain in Render. Do not share account passwords or DNS credentials.

If you are unsure which company manages the domain, search your email for its registration or renewal receipt, or use an ICANN domain lookup. Once DNS is verified, Render provisions TLS and redirects HTTP traffic to HTTPS, so use `https://learningtestdevacademy.com`.
