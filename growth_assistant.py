def audience_ideas(topic):
    return [
        f"Identify public Facebook Groups and Pages discussing {topic}; follow each group's own promotion rules.",
        f"Create useful posts answering common questions from people interested in {topic}.",
        "Use Page Insights to compare audience age, location and active times where Meta makes those metrics available.",
        "Collaborate with relevant creators or community pages; agree on the promotion transparently.",
        "Use a small, measurable Meta Ads test to reach people likely to care about the topic."
    ]

def follow_campaign(topic):
    return [
        f"Campaign objective: introduce your Page as a useful source for people interested in {topic}.",
        "Post a short welcome Reel explaining what followers will learn.",
        "Add a clear, honest call to action: 'Follow the Page for practical updates'.",
        "Pin a high-value introductory post and keep Page details complete.",
        "Share the post only in relevant communities where promotion is allowed.",
        "Track reach, follows, profile visits and cost per result; stop creatives that perform poorly."
    ]

def reply_suggestions(comment):
    base = comment.strip()
    return [
        f"ধন্যবাদ আপনার মন্তব্যের জন্য। {base[:90]} — বিষয়টি আমরা গুরুত্বসহকারে দেখছি।",
        "আপনার মতামতের জন্য ধন্যবাদ। আরও বিস্তারিত জানালে সাহায্য করতে পারব।",
        "প্রশ্নটি করার জন্য ধন্যবাদ। এ বিষয়ে আমরা শিগগিরই আরও তথ্য শেয়ার করব।"
    ]

def daily_checklist():
    return [
        "আজকের পোস্টের reach, reactions, shares ও meaningful comments দেখুন।",
        "প্রাসঙ্গিক কমেন্টের ব্যক্তিগত ও সহায়ক উত্তর দিন।",
        "একটি Reel বা value-first পোস্টের খসড়া তৈরি করুন।",
        "পেজের About, contact ও action button সঠিক আছে কি না দেখুন।",
        "গত ৭ দিনের ফলাফলের সঙ্গে আজকের ফলাফল তুলনা করুন।",
        "প্রয়োজনে ছোট বাজেটের targeted Meta Ads পরীক্ষা করুন।"
    ]
