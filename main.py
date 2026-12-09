import os, json
from dotenv import load_dotenv
from modules.database import init_db, save_snapshot, add_profile_snapshot, list_snapshots, export_csv
from modules.meta_api import MetaAPI
from modules.content import caption_ideas, hashtag_ideas, campaign_plan
from modules.scheduler import add_job, run_due_jobs
from modules.growth_assistant import audience_ideas, reply_suggestions, follow_campaign, daily_checklist

load_dotenv()
init_db()

def get_api(token=None):
    token = token or os.getenv("META_USER_ACCESS_TOKEN", "").strip()
    if not token:
        print("META_USER_ACCESS_TOKEN is missing. Edit .env first.")
        return None
    return MetaAPI(token, os.getenv("META_GRAPH_VERSION", "v27.0"))

def selected_page():
    try:
        with open("config.json", encoding="utf-8") as f: cfg = json.load(f)
        with open(".page_token", encoding="utf-8") as f: token = f.read().strip()
        return cfg, token
    except FileNotFoundError:
        print("No Page connected. Choose option 1 first.")
        return None, None

def header():
    os.system("clear")
    print("\033[1;36m")
    print("  ██╗  ██╗██╗  ██╗    ███████╗██████╗ ")
    print("  ██║ ██╔╝██║ ██╔╝    ██╔════╝██╔══██╗")
    print("  █████╔╝ █████╔╝     █████╗  ██████╔╝")
    print("  ██╔═██╗ ██╔═██╗     ██╔══╝  ██╔══██╗")
    print("  ██║  ██╗██║  ██╗    ███████╗██████╔╝")
    print("  ╚═╝  ╚═╝╚═╝  ╚═╝    ╚══════╝╚═════╝ ")
    print("\033[0m")
    print("             HK FB GROWTH PRO V2")
    print("      Organic Growth & Marketing Assistant")
    print("-" * 60)

def connect_page():
    api = get_api()
    if not api: return
    try:
        pages = api.my_pages()
        if not pages:
            print("No accessible Pages returned. Check permissions and Page task access.")
            return
        print("\nAccessible Pages:")
        for i, p in enumerate(pages, 1):
            print(f"{i}. {p.get('name')} | ID: {p.get('id')} | Tasks: {','.join(p.get('tasks', []))}")
        page = pages[int(input("\nSelect page number: ").strip())-1]
        with open("config.json", "w", encoding="utf-8") as f:
            json.dump({"page_id": page["id"], "page_name": page.get("name","")}, f, indent=2)
        with open(".page_token", "w", encoding="utf-8") as f: f.write(page["access_token"])
        os.chmod(".page_token", 0o600)
        print("Connected locally:", page.get("name"))
    except (ValueError, IndexError): print("Invalid selection.")
    except Exception as e: print("Meta API error:", e)

def page_overview():
    cfg, token = selected_page()
    if not cfg: return
    try:
        data = get_api(token).page_overview(cfg["page_id"])
        print(json.dumps(data, indent=2, ensure_ascii=False))
        save_snapshot("page", cfg["page_id"], data.get("followers_count"), data.get("fan_count"), data.get("name"))
        print("Snapshot saved.")
    except Exception as e: print("Could not read Page:", e)

def publish_post():
    cfg, token = selected_page()
    if not cfg: return
    message = input("Post text: ").strip()
    if not message: print("Empty post."); return
    if input("Publish to connected Page now? (yes/no): ").lower() != "yes":
        print("Cancelled."); return
    try: print("Published:", get_api(token).publish(cfg["page_id"], message))
    except Exception as e: print("Publish failed:", e)

def schedule_post():
    cfg, _ = selected_page()
    if not cfg: return
    message = input("Post text: ").strip()
    when = input("Local time YYYY-MM-DD HH:MM: ").strip()
    try:
        from datetime import datetime
        datetime.strptime(when, "%Y-%m-%d %H:%M")
        add_job(cfg["page_id"], message, when)
        print("Scheduled locally. Keep Termux running and process due jobs.")
    except ValueError: print("Invalid date/time.")

def profile_snapshot():
    print("Profile stats are entered manually; general personal-profile follower data is not available through standard Page API.")
    name = input("Profile label: ").strip() or "Professional Profile"
    followers = int(input("Current followers: ").strip())
    reach = input("Reach (optional): ").strip()
    add_profile_snapshot(name, followers, int(reach) if reach else None)
    print("Saved.")

def content_menu():
    topic = input("Topic / niche: ").strip()
    print("\n1 Captions  2 Hashtags  3 Seven-day content plan")
    c = input("Choose: ").strip()
    if c == "1":
        for item in caption_ideas(topic): print("\n•", item)
    elif c == "2": print(" ".join(hashtag_ideas(topic)))
    elif c == "3":
        for i, item in enumerate(campaign_plan(topic), 1): print(f"Day {i}: {item}")

def growth_bot_menu():
    print("\n1 Smart audience ideas")
    print("2 Follow campaign builder")
    print("3 Comment/reply suggestions")
    print("4 Daily growth checklist")
    c = input("Choose: ").strip()
    if c == "1":
        topic = input("Your Page niche/topic: ").strip()
        for x in audience_ideas(topic): print("\n•", x)
    elif c == "2":
        topic = input("Campaign topic: ").strip()
        for x in follow_campaign(topic): print("\n•", x)
    elif c == "3":
        comment = input("Paste a comment: ").strip()
        for i, x in enumerate(reply_suggestions(comment), 1): print(f"{i}. {x}")
        print("\nReview and post manually; no automated mass replies.")
    elif c == "4":
        for x in daily_checklist(): print("☐", x)

def reports():
    print("\nPage snapshots:")
    for x in list_snapshots("page"): print(x)
    print("\nProfile snapshots:")
    for x in list_snapshots("profile"): print(x)
    export_csv()
    print("CSV saved: exports/growth_report.csv")

def main():
    while True:
        header()
        menu = [
            "1. Connect / select Facebook Page",
            "2. Page overview + follower snapshot",
            "3. Publish a Page text post",
            "4. Schedule a Page text post",
            "5. Add Professional Profile manual snapshot",
            "6. Process due scheduled posts",
            "7. AI-style content & hashtag ideas",
            "8. Growth Bot Assistant",
            "9. Growth report + CSV export",
            "0. Exit"
        ]
        print("\n".join(menu))
        c = input("\nSelect: ").strip()
        if c == "1": connect_page()
        elif c == "2": page_overview()
        elif c == "3": publish_post()
        elif c == "4": schedule_post()
        elif c == "5": profile_snapshot()
        elif c == "6":
            cfg, token = selected_page()
            if cfg: run_due_jobs(lambda pid,msg: get_api(token).publish(pid,msg))
        elif c == "7": content_menu()
        elif c == "8": growth_bot_menu()
        elif c == "9": reports()
        elif c == "0": break
        else: print("Invalid option.")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
