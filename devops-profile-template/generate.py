cat << 'EOF' > generate.py
#!/usr/bin/env python3
import sys

def main():
    print("="*55)
    print("✨ DevOps & Platform Profile README Generator ✨")
    print("="*55)
    
    name = input("👉 Enter your full name: ").strip()
    github_user = input("👉 Enter your GitHub username: ").strip()
    title = input("👉 Enter your role (e.g. DevOps Engineer | Platform Ops): ").strip()
    years_exp = input("👉 Years of experience: ").strip()
    linkedin = input("👉 LinkedIn profile URL/Username: ").strip()
    
    print("\n🎨 Available themes: tokyonight, radical, dracula, merko, cyberpunk")
    theme = input("👉 Select theme [default: tokyonight]: ").strip() or "tokyonight"

    print("\n🛠️ Select tools (comma-separated, default: K8s stack):")
    tools = input("👉 Tools: ").strip() or "kubernetes,docker,linux,bash,terraform,ansible,postgres,grafana,prometheus,nginx,git,githubactions"

    readme_content = f"""<div align="center">
  <h1>Hi there, I'm {name} 👋</h1>
  <p><strong>{title}</strong></p>
  <p>{years_exp}+ years of experience in Infrastructure, Automation, and Observability.</p>

  <a href="https://linkedin.com/in/{linkedin}" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
</div>

<br />

### 🛠️ Tech Stack & Tooling
<div align="center">
  <img src="https://skillicons.dev/icons?i={tools}" />
</div>

---

### 📊 GitHub Activity & Metrics
<div align="center">
  <img src="https://github-readme-stats.vercel.app/api?username={github_user}&show_icons=true&theme={theme}&hide_border=true&count_private=true&include_all_commits=true" width="48%" />
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username={github_user}&layout=compact&theme={theme}&hide_border=true" width="48%" />
</div>

<div align="center">
  <img src="https://github-readme-streak-stats.herokuapp.com/?user={github_user}&theme={theme}&hide_border=true" width="97%" />
</div>
"""

    with open("dist-README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)

    print("\n🎉 Done! Generated: 'dist-README.md'")
    print("👉 Copy its content to your special repository (username/username)!")

if __name__ == "__main__":
    main()
EOF

