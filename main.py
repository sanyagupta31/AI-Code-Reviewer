import time
from utils.github_client import get_open_pull_requests, get_pr_diff, post_pr_comment
from utils.ai_reviewer import analyze_code
def run_bot():
    print("starting GitHub PR review bot...")
    open_prs=get_open_pull_requests()
    if not open_prs:
        print("No open pull requests found.")
        return
    print(f"Found {len(open_prs)} open pull requests.")
    for pr in open_prs:
        pr_number=pr['number']
        pr_title=pr['title']
        print(f"Reviewing PR #{pr_number}: {pr_title}")
        diff=get_pr_diff(pr_number)
        if not diff or diff.strip() == "":
            print(f"⏩ Skipping PR #{pr_number}: No code changes found.")
            continue
        print(f"Fetching diff from {diff}...")
        ai_review=analyze_code(diff)
        formatted_comment=f"### AI Code Review for PR #{pr_number}\n\n{ai_review}"
        post_pr_comment(pr_number, formatted_comment)
        time.sleep(2)
if __name__=="__main__":
    run_bot()
        