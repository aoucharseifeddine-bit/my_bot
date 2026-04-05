"""
📚 Video Content Library
Each video has: key, title (Arabic), youtube_url
The key format: {category}_{index}  e.g. english_0, programming_1
"""

VIDEOS = {
    "english": [
        {
            "key": "english_0",
            "title": "🔤 تعلم الإنجليزية - المستوى المبتدئ",
            "youtube_url": "https://www.youtube.com/watch?v=lhF7htGzRew&t=863s",
        },
        {
            "key": "english_1",
            "title": "🔤 أسرار النطق الإنجليزي الصحيح",
            "youtube_url": "https://www.youtube.com/watch?v=bf_QWk2ifNY",
        },
        {
            "key": "english_2",
            "title": "🔤 المحادثة اليومية بالإنجليزية",
            "youtube_url": "https://www.youtube.com/playlist?list=PLp22-4PivYmJl_sWnCTwL1yNFhq0AM7yk",
        },
        {
            "key": "english_3",
            "title": "🔤 القواعد الإنجليزية بسهولة",
            "youtube_url": "https://www.youtube.com/playlist?list=PL4z9gdpRQP4wBwC3HLjJ1Tqp_sEkcBgbo",
        },
        {
            "key": "english_4",
            "title": "🔤 المفردات الأكثر استخداماً",
            "youtube_url": "https://www.youtube.com/playlist?list=PLS_0EoFWynwA34KxGJLf_8w6KeFNNQp24",
        },
    ],
    "programming": [
        {
            "key": "programming_0",
            "title": "💻 مقدمة في البرمجة بايثون",
            "youtube_url": "https://www.youtube.com/playlist?list=PLDoPjvoNmBAyE_gei5d18qkfIe-Z8mocs",
        },
        {
            "key": "programming_1",
            "title": "💻 أساسيات HTML و CSS",
            "youtube_url": "https://www.youtube.com/playlist?list=PLknwEmKsW8OuN04Odt2sJqt4aAnkp-iYA",
        },
        {
            "key": "programming_2",
            "title": "💻 JavaScript للمبتدئين",
            "youtube_url": "https://www.youtube.com/playlist?list=PLknwEmKsW8OuTqUDaFRBiAViDZ5uI3VcE",
        },
        {
            "key": "programming_3",
            "title": "💻 بناء تطبيقات الويب",
            "youtube_url": "https://www.youtube.com/playlist?list=PLd2pEan0ZG_aSu8RczgaWPL3uTA9a7mfs",
        },
        {
            "key": "programming_4",
            "title": "💻 قواعد البيانات SQL",
            "youtube_url": "https://www.youtube.com/playlist?list=PLqPejUavRNTUTYamHD0n654J-w8vA1u-5",
        },
    ],
    "islam": [
        {
            "key": "islam_0",
            "title": "🕌 تعلم أحكام الصلاة",
            "youtube_url": "https://www.youtube.com/playlist?list=PLx3Fh1kiMbreGVWXGYhYmwvxyaktgCx29",
        },
        {
            "key": "islam_1",
            "title": "🕌 تفسير سورة الفاتحة",
            "youtube_url": "https://www.youtube.com/watch?v=oYOGxhaGJjU",
        },
        {
            "key": "islam_2",
            "title": "🕌 أذكار الصباح والمساء",
            "youtube_url": "https://www.youtube.com/shorts/uFDv7RddidU",
        },
        {
            "key": "islam_3",
            "title": "🕌 السيرة النبوية الشريفة",
            "youtube_url": "https://www.youtube.com/playlist?list=PLFkuO76ICjPkxCbn7PrDvMpio4oHlT2om",
        },
        {
            "key": "islam_4",
            "title": "🕌 فقه المعاملات الإسلامية",
            "youtube_url": "https://www.youtube.com/playlist?list=PLlX1sKIV4qu86Jb1n-ugkDGUCl6HIOep0",
        },
    ],
}

CATEGORY_NAMES = {
    "english":     "🔤 تعلم الإنجليزية",
    "programming": "💻 تعلم البرمجة",
    "islam":       "🕌 تعلم الإسلام",
}
