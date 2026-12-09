# HK FB GROWTH PRO V2

Termux-এর জন্য Facebook Page marketing ও organic growth assistant।

## V2-তে নতুন
- Smart Audience Ideas
- Follow Campaign Builder
- Comment/Reply Suggestions
- Daily Growth Checklist
- আগের Meta Page connect, page snapshot, text post publish, local scheduler ও CSV export

## নিরাপত্তা ও সীমাবদ্ধতা
এই সফটওয়্যার fake followers, auto-follow/unfollow, auto-like, scraping, spam বা mass messaging করে না। এগুলো Facebook-এর নিয়ম ও অ্যাকাউন্টের নিরাপত্তার জন্য ঝুঁকিপূর্ণ।
Reply tool কেবল উত্তর সাজেশন দেয়; ব্যবহারকারী যাচাই করে নিজে পোস্ট করবেন।
Audience tool কেবল কনটেন্ট/মার্কেটিং পরিকল্পনা দেয়; এটি ব্যক্তিগত তথ্য সংগ্রহ বা Facebook ব্যবহারকারী scrape করে না।
Profile follower data ম্যানুয়ালি লিখতে হয়; Page API-র অনুমতি ও Meta-র বর্তমান API version অনুযায়ী Page data পাওয়া যাবে।

## Termux install
```bash
pkg update && pkg upgrade -y
pkg install python unzip -y
```
ZIP extract করে:
```bash
cd HK-FB-GROWTH-PRO-V2
pip install -r requirements.txt
cp .env.example .env
nano .env
python main.py
```

## Meta setup
Meta Developers: https://developers.facebook.com/
Graph API Explorer: https://developers.facebook.com/tools/explorer/

নিজের Page-এ প্রয়োজনীয় task access ও অনুমতি থাকা লাগবে। সাধারণত `pages_show_list`, `pages_read_engagement`, `pages_manage_posts` এবং প্রয়োজন হলে `read_insights` ব্যবহার হয়। Meta-র বর্তমান permission review/access policy অনুসরণ করুন।
Token `.env`-এ রাখুন, কারও সঙ্গে শেয়ার করবেন না।
