# LinkedIn Apply — for anyone (no coding needed)

This tool applies to LinkedIn **Easy Apply** jobs for you.

## What you need

- A computer (Mac or Windows with Python)
- A LinkedIn account
- Your CV as a **PDF**

## First time (5 minutes)

### 1. Put your CV here

Copy your PDF into the `cv` folder.

Example: `cv/My-Resume.pdf`

### 2. Fill your answers once

Open `APPLY-DATA.md` and replace the example values with:

- your phone number  
- years of experience for Python / SQL / etc.

(If the file does not exist, copy `APPLY-DATA.example.md` and rename it to `APPLY-DATA.md`.)

### 3. Start

Open a terminal in this folder and run:

```bash
./start.sh
```

(First run installs tools automatically — wait a few minutes.)

## Every time you apply

1. On LinkedIn, search for jobs (filter **Easy Apply** if you want).
2. Copy the search results link from the browser.
3. Run:

```bash
./start.sh
```

4. Answer:
   - which CV  
   - paste the link  
   - how many jobs (example: `10`)
5. A Chrome window opens.
6. If LinkedIn asks you to log in → log in once, then press Enter in the terminal.
7. Wait. The tool applies by itself.

Done. Results are saved in `APPLICATIONS.md`.

## Tips

- Prefer search links with the Easy Apply filter (`f_AL=true`).
- Do not close the browser while it is working.
- If LinkedIn shows a captcha / puzzle → solve it in the browser, then continue.
- Your personal files stay on your computer (not uploaded to GitHub by default).

## Problems

| Problem | Fix |
|---|---|
| `No CV PDF` | Put a `.pdf` file in `cv/` |
| Login page | Sign in in the browser, press Enter in the terminal |
| Nothing applies | Check the search URL has jobs + Easy Apply |
| Python missing | Install Python 3 from python.org |
