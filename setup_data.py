import json

# --- DATA HIRAGANA ---
hiragana = {
    "あ": "a", "い": "i", "う": "u", "え": "e", "お": "o",
    "か": "ka", "き": "ki", "く": "ku", "け": "ke", "こ": "ko",
    "さ": "sa", "し": "shi", "す": "su", "せ": "se", "そ": "so",
    "た": "ta", "ち": "chi", "つ": "tsu", "て": "te", "と": "to",
    "な": "na", "に": "ni", "ぬ": "nu", "ね": "ne", "の": "no",
    "は": "ha", "ひ": "hi", "ふ": "fu", "へ": "he", "ほ": "ho",
    "ま": "ma", "み": "mi", "む": "mu", "め": "me", "も": "mo",
    "や": "ya", "ゆ": "yu", "よ": "yo",
    "ら": "ra", "り": "ri", "る": "ru", "れ": "re", "ろ": "ro",
    "わ": "wa", "を": "wo", "ん": "n"
}

# --- DATA KATAKANA ---
katakana = {
    "ア": "a", "イ": "i", "ウ": "u", "エ": "e", "オ": "o",
    "カ": "ka", "キ": "ki", "ク": "ku", "ケ": "ke", "コ": "ko",
    "サ": "sa", "シ": "shi", "ス": "su", "セ": "se", "ソ": "so",
    "タ": "ta", "チ": "chi", "ツ": "tsu", "テ": "te", "ト": "to",
    "ナ": "na", "ニ": "ni", "ヌ": "nu", "ネ": "ne", "ノ": "no",
    "ハ": "ha", "ヒ": "hi", "フ": "fu", "ヘ": "he", "ホ": "ho",
    "マ": "ma", "ミ": "mi", "ム": "mu", "メ": "me", "モ": "mo",
    "ヤ": "ya", "ユ": "yu", "ヨ": "yo",
    "ラ": "ra", "リ": "ri", "ル": "ru", "レ": "re", "ロ": "ro",
    "ワ": "wa", "ヲ": "wo", "ン": "n"
}

# --- DATA KANJI N5 ---
kanji_n5 = {
    "一": "ichi", "二": "ni", "三": "san", "四": "yon", "五": "go",
    "六": "roku", "七": "nana", "八": "hachi", "九": "kyuu", "十": "juu",
    "百": "hyaku", "千": "sen", "万": "man", "円": "en",
    "日": "hi", "月": "tsuki", "火": "hi", "水": "mizu", "木": "ki", "金": "kin", "土": "tsuchi",
    "人": "hito", "子": "ko", "女": "onna", "男": "otoko",
    "目": "me", "口": "kuchi", "耳": "mimi", "手": "te", "足": "ashi",
    "山": "yama", "川": "kawa", "田": "ta", "空": "sora", "花": "hana", "雨": "ame",
    "本": "hon", "友": "tomo", "気": "ki", "名": "na",
    "大": "ookii", "小": "chiisai", "高": "takai", "安": "yasui", "新": "atarashii", "古": "furui",
    "行": "iku", "来": "kuru", "食": "taberu", "飲": "nomu", "見": "miru", "聞": "kiku", "読": "yomu", "書": "kaku"
}

def buat_file(nama_file, data):
    try:
        # ensure_ascii=False agar huruf Jepang tidak berubah jadi kode aneh (\u3042)
        with open(nama_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print(f"✅ Berhasil membuat file: {nama_file}")
    except Exception as e:
        print(f"❌ Gagal membuat {nama_file}: {e}")

if __name__ == "__main__":
    print("Sedang membuat file database...")
    buat_file("hiragana.json", hiragana)
    buat_file("katakana.json", katakana)
    buat_file("kanji_n5.json", kanji_n5)
    print("\nSELESAI! Sekarang jalankan program utama (main.py) Anda.")