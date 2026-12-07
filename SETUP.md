# GitHub setup

## Publish the portfolio website

1. Sign in as `HectorHernandez-Lopez` and create a **public** repository named **hectorhernandez-lopez.github.io**. The repository owner must be your personal account.
2. Upload the **contents** of this package at the repository root. `index.html`, `assets/`, `projects/`, and `resume/` must be at the top level, not inside an extra enclosing folder. Include `.nojekyll` if uploading with Git.
3. Open **Settings > Pages**. Under **Build and deployment**, choose **Deploy from a branch**, then **main** and **/(root)**, and save.
4. Wait for the Pages deployment to finish, then visit https://hectorhernandez-lopez.github.io/. Confirm that project pages and the PDF download load.

If using Git locally after creating the empty repository:

```sh
git init
git add .
git commit -m "Build cybersecurity and infrastructure portfolio"
git branch -M main
git remote add origin https://github.com/HectorHernandez-Lopez/hectorhernandez-lopez.github.io.git
git push -u origin main
```

## Add the GitHub profile README

1. Create a public repository named **HectorHernandez-Lopez** in the `HectorHernandez-Lopez` account.
2. Use **profile/README.md** from this package as the **root README.md** of that separate repository.
3. Commit it. GitHub displays that README on your profile. Its portfolio and resume links become available after the website is deployed.

## Suggested repository details

**Description:** Cybersecurity, networking, infrastructure, and hardware portfolio. ECU student, Networking Lab Assistant, and hands-on builder.

**Website:** https://hectorhernandez-lopez.github.io/

**Topics:** cybersecurity, networking, portfolio, homelab, proxmox, kali-linux, ccna, ollama

**Suggested GitHub bio:** ECU cybersecurity student and Networking Lab Assistant. Building systems, studying CCNA, and sharing what I learn. Cyberdeck, homelab, and local AI projects.

Pin the portfolio repository first. Add dedicated project repositories when the original source or lab documentation is ready to share.

## Resume

The included PDF is a newly typeset portfolio resume assembled from the saved November 2026 resume details, the later graduate-coursework and founder-role additions, and verified conversation context. It is not a byte-for-byte copy of a previous PDF. Its editable content is in `resume/resume.md`.

## Content updates worth adding

- Your actual Project Nomad photographs and component inventory.
- A sanitized homelab topology and a demonstrated restore test.
- Original CTF write-ups and Packet Tracer configurations.
- Runnable source and meaningful validation for the AI log analyzer once implemented.
- Direct links to published CCNA posts and videos as that series develops.

GitHub references: [Creating a Pages site](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site) and [Managing your profile README](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme).
