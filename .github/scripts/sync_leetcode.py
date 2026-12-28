import os
import re
import json
import time
import requests
import sys
from datetime import datetime, timezone
from typing import List, Dict, Tuple

if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

LEETCODE_SESSION = os.environ.get("LEETCODE_SESSION")
LEETCODE_CSRF_TOKEN = os.environ.get("LEETCODE_CSRF_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
SOLUTIONS_DIR = "solutions"
PR_BODY_FILE = "PR_BODY.md"
MAX_PR_BODY_CHARS = 60000  # GitHub rejects pull request bodies above 65,536

# Remembers how far the last sync got, and which solutions still need an AI review
STATE_FILE = ".github/sync_state.json"
PAGE_SIZE = 20
MAX_PAGES = 1000
REQUEST_PAUSE = 1.0

# Reviews are optional: they run after everything is saved, and stop at these limits
MAX_REVIEWS = int(os.environ.get("MAX_REVIEWS") or 25)
REVIEW_TIME_LIMIT = 10 * 60
REVIEW_TIMEOUT = 20

LEETCODE_GRAPHQL_URL = "https://leetcode.com/graphql"
HEADERS = {
    "content-type": "application/json",
    "origin": "https://leetcode.com",
    "referer": "https://leetcode.com/submissions/",
    "cookie": f"LEETCODE_SESSION={LEETCODE_SESSION or ''}; csrftoken={LEETCODE_CSRF_TOKEN or ''};",
    "x-csrftoken": LEETCODE_CSRF_TOKEN or "",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

LANG_EXTENSIONS = {
    "python": "py", "python3": "py", "cpp": "cpp", "c": "c",
    "java": "java", "javascript": "js", "typescript": "ts",
    "golang": "go", "rust": "rs", "csharp": "cs", "ruby": "rb",
    "swift": "swift", "kotlin": "kt", "scala": "scala", "php": "php"
}

# Carousel initialized with the fastest, highest-availability tiers first
MODEL_CAROUSEL = [
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash-lite",
    "gemini-3.8-flash",
    "gemini-3.7-flash",
    "gemini-3.6-flash",
    "gemini-3.5-flash",
    "gemini-3-flash-preview"
]

class SyncError(Exception):
    """A problem that stops the sync, with a message the user can act on."""

LOGIN_HELP = (
    "LeetCode didn't accept the login. Your session has probably expired: log in to leetcode.com, "
    "copy the LEETCODE_SESSION and csrftoken cookies, and update the LEETCODE_SESSION and "
    "LEETCODE_CSRF_TOKEN secrets in this repository (Settings > Secrets and variables > Actions)."
)

def query_leetcode(query: str, variables: dict, attempts: int = 5) -> dict:
    """Sends one query and returns its data. Waits and retries when LeetCode is busy or limits us."""
    problem = ""
    for attempt in range(attempts):
        if attempt:
            wait = 5 * 2 ** (attempt - 1)
            print(f"LeetCode: {problem}. Retrying in {wait}s...", file=sys.stderr)
            time.sleep(wait)
        try:
            res = requests.post(
                LEETCODE_GRAPHQL_URL, json={"query": query, "variables": variables}, headers=HEADERS, timeout=20
            )
            if res.status_code == 401:
                raise SyncError(LOGIN_HELP)
            if res.status_code == 200:
                body = res.json()
                if not body.get("errors"):
                    return body.get("data") or {}
                problem = str(body["errors"][0].get("message", "unknown error"))[:200]
            else:
                problem = f"HTTP {res.status_code}"
        except (requests.exceptions.RequestException, ValueError) as err:
            problem = type(err).__name__
    hint = f" {LOGIN_HELP}" if problem == "HTTP 403" else ""
    raise SyncError(f"LeetCode request failed after {attempts} attempts ({problem}).{hint}")

def check_login():
    data = query_leetcode("query globalData { userStatus { isSignedIn } }", {})
    if not (data.get("userStatus") or {}).get("isSignedIn"):
        raise SyncError(LOGIN_HELP)

def get_accepted_submissions_since(since: int) -> list:
    """Goes back page by page, newest first, until it reaches submissions older than `since`."""
    query = """
    query submissionList($offset: Int!, $limit: Int!) {
      submissionList(offset: $offset, limit: $limit) {
        submissions {
          id
          titleSlug
          statusDisplay
          lang
          timestamp
        }
      }
    }
    """
    accepted, seen_ids = [], set()
    for page in range(MAX_PAGES):
        data = query_leetcode(query, {"offset": page * PAGE_SIZE, "limit": PAGE_SIZE})
        submissions = (data.get("submissionList") or {}).get("submissions")
        if submissions is None:
            raise SyncError(f"LeetCode returned no submission list for page {page + 1}.")

        # A submission made during the sync moves the pages, so the same one can appear twice
        new = [s for s in submissions if s["id"] not in seen_ids]
        if not new:
            return accepted
        seen_ids.update(s["id"] for s in new)
        accepted.extend(
            s for s in new if s.get("statusDisplay") == "Accepted" and int(s["timestamp"]) >= since
        )
        oldest = min(int(s["timestamp"]) for s in new)
        print(f"Page {page + 1}: back to {format_date(oldest)}, {len(accepted)} accepted so far.")
        if oldest < since:
            return accepted
        time.sleep(REQUEST_PAUSE)
    raise SyncError(f"Stopped after {MAX_PAGES} pages without reaching the last sync.")

def get_submission_code(submission_id: str) -> dict:
    query = """
    query submissionDetails($submissionId: Int!) {
      submissionDetails(submissionId: $submissionId) {
        code
        question {
          questionFrontendId
          title
          titleSlug
          difficulty
          content
          topicTags { name }
        }
      }
    }
    """
    data = query_leetcode(query, {"submissionId": int(submission_id)})
    return data.get("submissionDetails") or {}

def format_date(timestamp: int) -> str:
    return datetime.fromtimestamp(timestamp, timezone.utc).strftime("%Y-%m-%d")

def load_state() -> dict:
    state = {}
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            state = json.load(f)
    return {"last_synced": state.get("last_synced", 0), "pending_reviews": state.get("pending_reviews", [])}

def save_state(state: dict):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)
        f.write("\n")

def get_start(state: dict) -> int:
    """The SYNC_FROM date if one was given, otherwise the last sync."""
    sync_from = (os.environ.get("SYNC_FROM") or "").strip()
    if not sync_from:
        return state["last_synced"]
    try:
        return int(datetime.strptime(sync_from, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp())
    except ValueError:
        raise SyncError(f"'{sync_from}' isn't a valid date. Write it like 2026-09-01.")

def generate_ai_analysis(problem_title: str, difficulty: str, lang: str, code: str) -> Tuple[str, str]:
    """
    Evaluates algorithmic complexity with dynamic carousel memory.
    - Working models are promoted to index 0 so subsequent problems use them immediately.
    - Failing models (503, 429, timeout) are demoted to the back to avoid repeating failed attempts.
    """
    global MODEL_CAROUSEL

    if not GEMINI_API_KEY:
        return "", "Unavailable"

    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": GEMINI_API_KEY
    }

    prompt = f"""
    Analyze this accepted LeetCode solution for "{problem_title}" ({difficulty}) in {lang}:

    ```{lang}
    {code}
    ```

    Start with exactly these three lines, in plain text without Markdown, LaTeX or explanations:
    PATTERN: <the core technique in at most 5 words>
    TIME: <only the Big-O, for example O(n log n)>
    SPACE: <only the auxiliary space Big-O, for example O(1)>

    Then leave an empty line and continue in Markdown with these concise sections:
    - **Time Complexity**: Formal Big-O with step-by-step breakdown.
    - **Space Complexity**: Formal Big-O (auxiliary memory vs return space).
    - **Algorithmic Invariant**: Core technique (Two Pointers, DP, Monotonic Stack, etc.).
    - **Edge Cases Handled**: Key boundaries verified by this logic.
    - **Optimization / Alternatives**: Possible micro-optimizations or alternate algorithmic approaches.
    """
    
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.2,
            "maxOutputTokens": 1024
        }
    }

    # Snapshot the current order so we can iterate safely while dynamically updating MODEL_CAROUSEL
    candidate_models = list(MODEL_CAROUSEL)

    for model in candidate_models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        try:
            res = requests.post(url, json=payload, headers=headers, timeout=REVIEW_TIMEOUT)
            
            if res.status_code == 200:
                data = res.json()
                candidates = data.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    if parts and "text" in parts[0]:
                        # SUCCESS: Promote this working model to the very front of the carousel
                        if model in MODEL_CAROUSEL:
                            MODEL_CAROUSEL.remove(model)
                            MODEL_CAROUSEL.insert(0, model)
                        return parts[0]["text"].strip(), model

            # On failure: demote this model to the end of the carousel so next problems don't retry it first
            if model in MODEL_CAROUSEL:
                MODEL_CAROUSEL.remove(model)
                MODEL_CAROUSEL.append(model)

            if res.status_code in (429, 503):
                reason = "Rate limit (429)" if res.status_code == 429 else "High demand (503)"
                print(f"[{model}] {reason}. Demoting and trying next...", file=sys.stderr)
                continue

            try:
                err_msg = res.json().get('error', {}).get('message', res.text)
            except Exception:
                err_msg = res.text
            print(f"[{model}] HTTP {res.status_code}: {err_msg[:100]}. Demoting...", file=sys.stderr)

        except requests.exceptions.Timeout:
            if model in MODEL_CAROUSEL:
                MODEL_CAROUSEL.remove(model)
                MODEL_CAROUSEL.append(model)
            print(f"[{model}] timeout (>{REVIEW_TIMEOUT}s). Demoting and trying next...", file=sys.stderr)
        except Exception as err:
            if model in MODEL_CAROUSEL:
                MODEL_CAROUSEL.remove(model)
                MODEL_CAROUSEL.append(model)
            print(f"[{model}] {type(err).__name__}. Demoting and trying next...", file=sys.stderr)

    return "", "Unavailable"

def update_analysis_file(analysis_path: str, lang: str, new_analysis: str, model_used: str = ""):
    """
    Updates or appends a specific language section inside ANALYSIS.md safely
    without regex string substitution bugs.
    """
    section_header = f"## {lang.capitalize()} Analysis"
    meta_tag = f"> *Reviewed with `{model_used}`*\n\n" if model_used and model_used != "Unavailable" else ""
    new_section_body = f"{meta_tag}{new_analysis.strip()}"

    doc_header = "# Complexity & Algorithmic Analysis\n\n"
    sections: Dict[str, str] = {}

    if os.path.exists(analysis_path):
        with open(analysis_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Split existing markdown into sections by '## ' headers
        raw_parts = re.split(r'(?m)^(?=## )', content)
        for part in raw_parts:
            part = part.strip()
            if not part:
                continue
            if part.startswith("# "):
                lines = part.split("\n", 1)
                doc_header = lines[0].strip() + "\n\n"
            elif part.startswith("## "):
                lines = part.split("\n", 1)
                h_name = lines[0].strip()
                body = lines[1].strip() if len(lines) > 1 else ""
                sections[h_name] = body

    sections[section_header] = new_section_body

    # Reconstruct document cleanly
    output = [doc_header.rstrip()]
    for h_name, body in sections.items():
        output.append(f"\n\n{h_name}\n\n{body}")

    with open(analysis_path, "w", encoding="utf-8") as f:
        f.write("\n".join(output).strip() + "\n")

def split_review(text: str) -> Tuple[Dict[str, str], str]:
    """Separates the PATTERN / TIME / SPACE lines from the rest of the review."""
    facts, rest = {}, []
    for line in text.split("\n"):
        match = re.match(r"^[\s*`>-]*(PATTERN|TIME|SPACE)[*`]*\s*:\s*(.+)$", line)
        if match and match.group(1).lower() not in facts:
            facts[match.group(1).lower()] = match.group(2).strip()
        else:
            rest.append(line)
    return facts, "\n".join(rest).strip()

def table_cell(text: str, limit: int = 60) -> str:
    """Makes text safe for one table cell, and never cuts it in the middle of a word."""
    text = re.sub(r"\\mathcal\{(\w)\}", r"\1", text or "").replace("\\log", "log").replace("\\cdot", "*")
    text = " ".join(re.sub(r"[$`*]{2,}|[$`]", "", text).split())
    if len(text) > limit:
        text = text[:limit].rsplit(" ", 1)[0].rstrip(" ,.;:(") + "…"
    return text.replace("|", "\\|")

def show_date(timestamp: int, year: bool = True) -> str:
    day = datetime.fromtimestamp(timestamp, timezone.utc)
    return f"{day.day} {day:%b %Y}" if year else f"{day.day} {day:%b}"

def plural(count: int, word: str) -> str:
    return f"{count} {word}" if count == 1 else f"{count} {word}s"

def make_pr_title(synced_items: List[dict], reviewed_later: List[str]) -> str:
    if not synced_items:
        if reviewed_later:
            return f"LeetCode sync: {plural(len(reviewed_later), 'AI review')} added"
        return "LeetCode sync: nothing new"
    first = min(i["timestamp"] for i in synced_items)
    last = max(i["timestamp"] for i in synced_items)
    if show_date(first) == show_date(last):
        dates = show_date(last)
    else:
        same_year = show_date(first)[-4:] == show_date(last)[-4:]
        dates = f"{show_date(first, year=not same_year)} to {show_date(last)}"
    return f"LeetCode sync: {plural(len(synced_items), 'solution')} ({dates})"

def problem_link(item: dict) -> str:
    return f"[{int(item['id'])}. {table_cell(item['title'], 100)}](https://leetcode.com/problems/{item['slug']}/)"

def write_pr_body(synced_items: List[dict], unchanged: List[dict], reviewed_later: List[str], pending: int, failed: List[str], output_path: str = PR_BODY_FILE):
    """Writes the pull request description: what's new, what was already saved, and what still needs work."""
    found = len(synced_items) + len(unchanged) + len(failed)
    content = [
        "## LeetCode sync\n",
        f"**{plural(found, 'solution')} found:** {len(synced_items)} saved in this pull request, "
        f"{len(unchanged)} already saved, {len(failed)} failed.\n",
    ]
    if failed:
        content.append("### ⚠️ Couldn't be downloaded\n")
        content.append("The next sync tries these again: " + ", ".join(f"`{slug}`" for slug in failed[:50]) + "\n")

    if synced_items:
        content += [
            "### New in this pull request\n",
            "| Question | Change | Difficulty | Language | Solved | Pattern | Time | Space |",
            "| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |",
        ]
        for item in synced_items:
            missing = "see review" if item["analysis"] else "pending"
            pattern, time_c, space_c = (table_cell(item[k]) or missing for k in ("pattern", "time", "space"))
            content.append(
                f"| {problem_link(item)} | {item['change']} | {item['difficulty']} | {item['lang']} "
                f"| {show_date(item['timestamp'])} | {pattern} | {time_c} | {space_c} |"
            )
        content.append(
            "\n*`new`: first solution for this question. `new language`: you had solved it in another language. "
            "`updated`: replaces your older code.*\n"
        )

    if reviewed_later or pending:
        content.append("### AI reviews\n")
        if reviewed_later:
            content.append(f"- **Added for solutions from earlier syncs:** {', '.join(f'`{f}`' for f in reviewed_later)}")
        if pending:
            content.append(f"- **Still waiting:** {pending}. The solutions are saved, and later syncs try the review again.")
        content.append("")

    if unchanged:
        content.append(f"<details>\n<summary><b>Already saved ({len(unchanged)})</b></summary>\n")
        content += [f"- {problem_link(item)} ({item['lang']})" for item in unchanged]
        content.append("\n</details>\n")

    # GitHub limits the length, so the full reviews are added only while there's room
    size = sum(len(line) + 1 for line in content)
    reviews = [i for i in synced_items if i["analysis"]]
    if reviews:
        content.append("### Full reviews\n")
    for item in reviews:
        folder = f"{SOLUTIONS_DIR}/{item['folder']}"
        detail = (
            f"<details>\n<summary><b>{int(item['id'])}. {item['title']} ({item['lang']})</b></summary>\n\n"
            f"{item['analysis']}\n\n"
            f"*Saved in `{folder}`, reviewed by `{item['model']}`.*\n</details>\n"
        )
        if size + len(detail) > MAX_PR_BODY_CHARS:
            content.append("*There's no room for more here. Every review is in its solution's `ANALYSIS.md`.*\n")
            break
        content.append(detail)
        size += len(detail) + 1

    body = "\n".join(content) + "\n"
    if len(body) > MAX_PR_BODY_CHARS + 1000:
        body = body[:MAX_PR_BODY_CHARS].rsplit("\n", 1)[0] + "\n\n*Shortened. See the changed files for the full list.*\n"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(body)

def set_output(name: str, value: str):
    """Passes a value to the next workflow steps."""
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"{name}={value}\n")

def save_solution(sub: dict) -> dict:
    """Saves the code and the question. The item's "change" says what was new, or "unchanged"."""
    slug, lang = sub["titleSlug"], sub["lang"]
    ext = LANG_EXTENSIONS.get(lang, "txt")

    details = get_submission_code(sub["id"])
    q_info = details.get("question") or {}
    if not details.get("code") or not q_info.get("questionFrontendId"):
        raise SyncError("LeetCode returned no code for this submission")

    frontend_id = q_info["questionFrontendId"].zfill(4)
    folder_name = f"{frontend_id}-{slug}"
    target_dir = os.path.join(SOLUTIONS_DIR, folder_name)
    os.makedirs(target_dir, exist_ok=True)
    had_code = any(name.rsplit(".", 1)[-1] in LANG_EXTENSIONS.values() for name in os.listdir(target_dir))

    # The question (only if missing)
    readme_file = os.path.join(target_dir, "README.md")
    if not os.path.exists(readme_file):
        tags = ", ".join(t["name"] for t in q_info.get("topicTags") or [])
        clean_content = re.sub(r'<[^>]+>', '', q_info.get("content") or "")
        with open(readme_file, "w", encoding="utf-8") as f:
            f.write(
                f"# [{q_info.get('title')}] - {q_info.get('difficulty')}\n\n"
                f"**Tags:** {tags}\n\n"
                f"[LeetCode Problem Link](https://leetcode.com/problems/{slug}/)\n\n"
                f"---\n\n{clean_content}\n"
            )

    # The solution
    primary_file = os.path.join(target_dir, f"{folder_name}.{ext}")
    alt_file = os.path.join(target_dir, f"solution.{ext}")
    solution_file = alt_file if os.path.exists(alt_file) and not os.path.exists(primary_file) else primary_file
    item = {
        "id": frontend_id,
        "title": q_info.get("title") or slug,
        "slug": slug,
        "difficulty": q_info.get("difficulty") or "Unknown",
        "lang": lang,
        "timestamp": int(sub["timestamp"]),
        "folder": folder_name,
        "file": os.path.basename(solution_file),
        "model": "Unavailable",
        "analysis": "",
        "pattern": "",
        "time": "",
        "space": "",
    }

    if os.path.exists(solution_file):
        with open(solution_file, "r", encoding="utf-8", errors="ignore") as f:
            if f.read().strip() == details["code"].strip():
                print(f"Skipping {folder_name} ({lang}): Code unchanged.")
                return {**item, "change": "unchanged"}
        change = "updated"
    else:
        change = "new language" if had_code else "new"

    with open(solution_file, "w", encoding="utf-8") as f:
        f.write(details["code"])
    print(f"Saved {folder_name} [{lang}] ({change}).")
    return {**item, "change": change}

def fetch_and_save(state: dict) -> Tuple[List[dict], List[dict], List[str]]:
    """Step 1: saves every question and solution since the last sync. No AI here."""
    since = get_start(state)
    print(f"Syncing everything accepted since {format_date(since)}.")
    check_login()
    accepted = get_accepted_submissions_since(since)

    # Newest first, so this keeps only the latest solution per question and language
    latest = {}
    for sub in sorted(accepted, key=lambda s: int(s["timestamp"]), reverse=True):
        latest.setdefault((sub["titleSlug"], LANG_EXTENSIONS.get(sub["lang"], "txt")), sub)
    print(f"Found {len(latest)} different solution(s).")

    synced_items, unchanged, failed, failed_times = [], [], [], []
    for sub in latest.values():
        try:
            item = save_solution(sub)
            (unchanged if item["change"] == "unchanged" else synced_items).append(item)
        except SyncError as err:
            print(f"::warning::Couldn't save {sub['titleSlug']}: {err}")
            failed.append(sub["titleSlug"])
            failed_times.append(int(sub["timestamp"]))
        time.sleep(REQUEST_PAUSE)

    if latest and len(failed) == len(latest):
        raise SyncError("None of the solutions could be downloaded.")

    # Never move past a solution we couldn't save, so the next sync picks it up again
    newest = max((int(s["timestamp"]) for s in accepted), default=0)
    state["last_synced"] = max(state["last_synced"], newest)
    if failed_times:
        state["last_synced"] = min(state["last_synced"], min(failed_times))

    queued = {(p["folder"], p["file"]): p for p in state["pending_reviews"]}
    for item in synced_items:
        queued[(item["folder"], item["file"])] = {
            k: item[k] for k in ("folder", "file", "lang", "title", "difficulty")
        }
    state["pending_reviews"] = list(queued.values())
    return synced_items, unchanged, failed

def review_pending(state: dict, synced_items: List[dict]) -> List[str]:
    """Step 2, optional: AI reviews for saved solutions, newest work first."""
    this_run = {(i["folder"], i["file"]): i for i in synced_items}
    queue = sorted(state["pending_reviews"], key=lambda p: (p["folder"], p["file"]) not in this_run)
    earlier, failures_in_a_row = [], 0
    started = time.monotonic()

    for entry in queue[:MAX_REVIEWS]:
        # If every model fails twice in a row, Gemini is down or the quota is used up
        if failures_in_a_row == 2 or time.monotonic() - started > REVIEW_TIME_LIMIT:
            print("Stopping the AI reviews here. The rest stay pending.")
            break
        folder = os.path.join(SOLUTIONS_DIR, entry["folder"])
        path = os.path.join(folder, entry["file"])
        if not os.path.exists(path):
            state["pending_reviews"].remove(entry)
            continue
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            code = f.read().strip()
        analysis, model = generate_ai_analysis(entry["title"], entry["difficulty"], entry["lang"], code)
        if not analysis:
            failures_in_a_row += 1
            continue
        failures_in_a_row = 0
        facts, analysis = split_review(analysis)
        update_analysis_file(os.path.join(folder, "ANALYSIS.md"), entry["lang"], analysis, model)
        state["pending_reviews"].remove(entry)
        item = this_run.get((entry["folder"], entry["file"]))
        if item:
            item.update(analysis=analysis, model=model, **facts)
        else:
            earlier.append(entry["folder"])
        time.sleep(REQUEST_PAUSE)
    return earlier

def main():
    try:
        state = load_state()
        synced_items, unchanged, failed = fetch_and_save(state)
    except SyncError as err:
        print(f"::error::{err}")
        with open(PR_BODY_FILE, "w", encoding="utf-8") as f:
            f.write(f"## ❌ LeetCode sync failed\n\n{err}\n\nNothing is lost: the next sync starts from the same place.\n")
        sys.exit(1)
    save_state(state)
    print(f"Saved {len(synced_items)} new solution(s).")

    # Everything is saved by now, so a problem with the AI must never fail the sync
    earlier = []
    if GEMINI_API_KEY:
        try:
            earlier = review_pending(state, synced_items)
        except Exception as err:
            print(f"::warning::AI reviews stopped: {type(err).__name__}: {err}")
    save_state(state)

    pending = len(state["pending_reviews"])
    write_pr_body(synced_items, unchanged, earlier, pending, failed)
    title = make_pr_title(synced_items, earlier)
    set_output("title", title)
    print(title)
    print(f"Done. {pending} solution(s) still waiting for an AI review.")

if __name__ == "__main__":
    main()
