def caption_ideas(topic):
    return [
        f"{topic}: আপনার অভিজ্ঞতা কী? কমেন্টে জানান।",
        f"{topic} নিয়ে সহজ ও কার্যকর কিছু তথ্য—পোস্টটি কাজে লাগলে শেয়ার করুন।",
        f"আজকের আলোচনা: {topic}. আপনার মতামত আমাদের কাছে গুরুত্বপূর্ণ।",
        f"{topic} বিষয়ে আরও জানতে পেজটি Follow করে সঙ্গে থাকুন।"
    ]

def hashtag_ideas(topic):
    clean = "".join(ch for ch in topic.title().replace(" ","") if ch.isalnum())
    base = ["#FacebookBangladesh", "#BanglaContent", "#Community", "#UsefulTips"]
    if clean: base.insert(0, "#"+clean)
    return base

def campaign_plan(topic):
    return [
        f"দিন ১: {topic} বিষয়ে audience problem/প্রশ্নভিত্তিক পোস্ট",
        f"দিন ২: {topic} নিয়ে ৩০-৬০ সেকেন্ডের Reel",
        f"দিন ৩: শিক্ষামূলক carousel বা step-by-step পোস্ট",
        f"দিন ৪: Story poll / audience question",
        f"দিন ৫: বাস্তব উদাহরণ বা case study",
        f"দিন ৬: FAQ পোস্ট এবং কমেন্টের উত্তর",
        f"দিন ৭: সেরা কনটেন্টের ফলাফল বিশ্লেষণ ও পরের সপ্তাহের পরিকল্পনা"
    ]
