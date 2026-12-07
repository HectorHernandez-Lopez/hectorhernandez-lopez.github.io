![Hector Hernandez-Lopez: cybersecurity, networks, infrastructure](assets/banner.svg)

# Hector Hernandez-Lopez — Portfolio

[Website](https://hectorhernandez-lopez.github.io/) · [Resume](resume/Hector_Hernandez-Lopez_Resume.pdf) · [LinkedIn](https://www.linkedin.com/in/hector-hernandez-lopez-b77a02251/) · [YouTube](https://www.youtube.com/@HectorHHernandez-Lopez) · [TikTok](https://www.tiktok.com/@hectorhhernandezlopez)

I'm an ECU Information & Cybersecurity Technology student, dual-enrolled in graduate cybersecurity coursework, and an ECU Networking Lab Assistant. I build hands-on systems and document what I learn through infrastructure, hardware, security, and networking projects.

## Project index

| Project | Focus | Status |
| --- | --- | --- |
| [Project Nomad](projects/project-nomad.md) | A portable Kali Linux cyberdeck | Built & presented |
| [Proxmox infrastructure lab](projects/proxmox-homelab.md) | Virtualization, networking, and self-hosted services | Ongoing lab |
| [Securing 200+ mobile devices](projects/enterprise-mdm.md) | Enterprise MDM and Secure Gateway deployment | Internship project |
| [CTF competition field notes](projects/ctf-field-notes.md) | From investigation to documented solutions | 2026 competitions |
| [Local AI on personal hardware](projects/local-ai.md) | Exploring cybersecurity workflows with Ollama | Experiments |
| [CCNA networking lab notebook](projects/ccna-networking.md) | Routing, switching, and learning in public | CCNA in preparation |
| [IBM Z mainframe foundations](projects/ibm-z.md) | Enterprise Server Technology coursework | Academic labs |
| [AI security log analyzer](projects/ai-log-analyzer.md) | A Python project in development | In development |
| [Making security understandable](projects/technical-writing.md) | MFA technical communication | Academic project |

## Highlights

- Secured 200+ corporate mobile devices through internship MDM and policy work.
- First-place bracket finish at StormCTF / InfoSeCon 2026; fifth of ten teams at the ECU / NC National Guard CTF.
- Built Project Nomad and presented it at ECU's October 2026 technology showcase.
- CCNA preparation and Python/Java coursework; introductory IBM Z / z/OS labs.

## Website

This is a responsive static website with no runtime dependencies, no third-party trackers, and no build step. Open `index.html` directly, or serve the directory:

```sh
python -m http.server 8080
```

Run the included checks with `python scripts/check_site.py`. See [SETUP.md](SETUP.md) for GitHub Pages and profile README setup.

## Editing

- Edit `index.html` for the main page and `assets/style.css` for visual styles.
- Edit project case studies in `projects/` (each has HTML and Markdown versions); keep `content/projects.json` synchronized as the content inventory.
- Replace `resume/Hector_Hernandez-Lopez_Resume.pdf` to update the downloadable resume.
- `resume/resume.md` is an editable content copy of the portfolio resume.
- `profile/README.md` is intended for the separate `HectorHernandez-Lopez/HectorHernandez-Lopez` profile repository.

Descriptions distinguish personal builds, professional contributions, coursework, and work in development. Project pages are summaries; code, original lab files, photographs, and original CTF write-ups are not represented as included when they are unavailable.

Portfolio content and original assets belong to Hector Hernandez-Lopez. No open-source license is granted by this package.
