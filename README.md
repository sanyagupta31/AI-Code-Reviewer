# AI Code Reviewer

A small bot that fetches open GitHub pull requests, sends diffs to an AI reviewer, and posts back comments.

## Quickstart

- Copy required environment variables into a `.env` file at the project root or set them in your environment:
  - `GITHUB_TOKEN` - (optional for public repos, recommended) GitHub personal access token.
  - `GITHUB_OWNER` - GitHub repository owner or organization.
  - `GITHUB_REPO_NAME` - Repository name to scan for PRs.
  - `GROQ_API_KEY` - API key for the AI reviewer service.

- Install dependencies:

```bash
pip install -r requirements.txt
```

- Run the bot once:

```bash
python main.py
```

## Screenshot

Below is the AI code review screenshot captured during a run. The uploaded screenshot is in the `assets/` folder.

![AI Code Review Screenshot](assets/Screenshot%202026-07-13%20170608.png)

## Notes

- The bot expects diffs (raw unified diff text) from GitHub and sends that to the AI reviewer.
- If `GITHUB_OWNER` or `GITHUB_REPO_NAME` are not set the bot will skip API calls to avoid confusing 404s.

