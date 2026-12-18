"""Story themes, inspired by what sells in toddler picture books worldwide.

Each theme gives the model a clear emotional arc. `inspired_by` is only a note
for you; the story never copies those books.
"""

THEMES = {
    "first_day": {
        "title_ar": "أَوَّلُ يَوْمٍ فِي الرَّوْضَةِ",
        "summary": "Separation anxiety on the first day at the creche; a grown-up always comes back.",
        "arc": "Worried goodbye -> small discoveries and a kind teacher -> proud reunion at pickup time.",
        "moral_ar": "مَامَا وَبَابَا يَعُودَانِ دَائِمًا.",
        "inspired_by": "Llama Llama Misses Mama, Owl Babies, The Kissing Hand",
    },
    "sharing": {
        "title_ar": "هَيَّا نَتَشَارَكُ",
        "summary": "Learning to share a favourite toy and discovering that playing together is more fun.",
        "arc": "Mine! -> a friend is sad -> trying to share -> a better game for two.",
        "moral_ar": "اللَّعِبُ مَعًا أَجْمَلُ.",
        "inspired_by": "Should I Share My Ice Cream? (Elephant & Piggie), Bluey",
    },
    "feelings": {
        "title_ar": "أَلْوَانُ مَشَاعِرِي",
        "summary": "Naming big feelings (happy, sad, angry, scared, calm) and finding what helps.",
        "arc": "A mixed-up day -> naming each feeling -> a simple trick (breathing, hug) -> calm.",
        "moral_ar": "كُلُّ المَشَاعِرِ مَقْبُولَةٌ، وَأَنَا أَعْرِفُ كَيْفَ أَهْدَأُ.",
        "inspired_by": "The Color Monster, The Rabbit Listened",
    },
    "brave": {
        "title_ar": "أَنَا شُجَاعٌ",
        "summary": "Trying something new (the big slide, a new food, saying hello) even when it feels scary.",
        "arc": "Hesitation -> encouragement -> a tiny first step -> joy and pride.",
        "moral_ar": "الشَّجَاعَةُ هِيَ أَنْ أُحَاوِلَ.",
        "inspired_by": "Giraffes Can't Dance, Jabari Jumps",
    },
    "bedtime": {
        "title_ar": "وَقْتُ النَّوْمِ",
        "summary": "A cosy bedtime routine: tidy up, bath, pyjamas, teeth, story, kiss goodnight.",
        "arc": "Not sleepy! -> each step of the routine with a small joke -> yawns -> sleeping peacefully.",
        "moral_ar": "رُوتِينُ النَّوْمِ يَجْعَلُنِي سَعِيدًا وَمُرْتَاحًا.",
        "inspired_by": "Goodnight Moon, Llama Llama Red Pajama",
    },
    "teeth": {
        "title_ar": "أَسْنَانِي اللَّامِعَةُ",
        "summary": "Brushing teeth morning and night, with a toy that helps.",
        "arc": "Refusing the brush -> the toy shows how -> brushing song -> shiny smile.",
        "moral_ar": "أُنَظِّفُ أَسْنَانِي كُلَّ يَوْمٍ.",
        "inspired_by": "Brush Your Teeth Please, Peppa Pig",
    },
    "potty": {
        "title_ar": "النَّوْنِيَّةُ الصَّغِيرَةُ",
        "summary": "Gentle potty-training story: noticing the feeling, trying, cheering for every attempt.",
        "arc": "Nappy is for babies? -> trying the potty -> an accident is OK -> success and celebration.",
        "moral_ar": "أُحَاوِلُ، وَأَنَا أَكْبُرُ كُلَّ يَوْمٍ.",
        "inspired_by": "Potty (Leslie Patricelli), Everyone Poops",
    },
    "new_sibling": {
        "title_ar": "أَخٌ صَغِيرٌ جَدِيدٌ",
        "summary": "A new baby arrives; the big kid feels left out, then finds a special role.",
        "arc": "Excitement -> jealousy -> helping with the baby -> proud big brother/sister.",
        "moral_ar": "قَلْبُ مَامَا وَبَابَا يَتَّسِعُ لَنَا جَمِيعًا.",
        "inspired_by": "There's a House Inside My Mummy, Za-Za's Baby Brother",
    },
    "tidy_up": {
        "title_ar": "نُرَتِّبُ مَعًا",
        "summary": "Turning tidy-up time into a game with helpers and a song.",
        "arc": "A big mess -> can't find the toy -> tidy-up game -> toy found, room happy.",
        "moral_ar": "لِكُلِّ شَيْءٍ مَكَانٌ.",
        "inspired_by": "Bluey, Daniel Tiger's Neighborhood",
    },
    "healthy_food": {
        "title_ar": "طَعَامِي اللَّذِيذُ",
        "summary": "Trying fruits and vegetables with curiosity; food gives energy to play.",
        "arc": "Only biscuits! -> tummy ache -> tasting colourful food -> strong and ready to play.",
        "moral_ar": "الطَّعَامُ الصِّحِّيُّ يَجْعَلُنِي قَوِيًّا.",
        "inspired_by": "The Very Hungry Caterpillar, I Will Never Not Ever Eat a Tomato",
    },
    "honesty": {
        "title_ar": "أَقُولُ الحَقِيقَةَ",
        "summary": "Being truthful: owning up to a small accident instead of blaming someone (or the toy).",
        "arc": "Accident -> hiding it / a small fib -> heavy heart -> telling the truth -> relief, forgiveness and fixing it together.",
        "moral_ar": "الصِّدْقُ يُرِيحُ القَلْبَ.",
        "inspired_by": "The Boy Who Cried Wolf (gentle retelling), Ruthie and the (Not So) Teeny Tiny Lie, Bluey: Fairies",
    },
    "cleanliness": {
        "title_ar": "أَيْدِي نَظِيفَةٌ",
        "summary": "Washing hands and keeping the place clean, because cleanliness is part of faith.",
        "arc": "Dirty hands after play -> why we wash -> bubbles game -> clean and ready to eat.",
        "moral_ar": "النَّظَافَةُ مِنَ الإِيمَانِ.",
        "inspired_by": "Wash Your Hands! (Tony Ross), Daniel Tiger",
    },
    "forgiveness": {
        "title_ar": "أَنَا أُسَامِحُ",
        "summary": "A friend breaks something by accident; being angry, then choosing to forgive.",
        "arc": "Accident -> anger -> the friend says sorry -> forgiving and playing again.",
        "moral_ar": "أُسَامِحُ، فَيَرْتَاحُ قَلْبِي.",
        "inspired_by": "The Rabbit Listened, Enemy Pie",
    },
    "gentleness": {
        "title_ar": "بِرِفْقٍ يَا عُمَرُ",
        "summary": "Being gentle with animals and small creatures.",
        "arc": "Excited grabbing -> the animal is scared -> learning soft hands -> trust and joy.",
        "moral_ar": "الرِّفْقُ يَجْعَلُ الجَمِيعَ سُعَدَاءَ.",
        "inspired_by": "Tails Are Not for Pulling, Peppa Pig: Pets",
    },
    "eating": {
        "title_ar": "بِسْمِ اللهِ، هَيَّا نَأْكُلُ",
        "summary": "Lunch manners: say bismillah, eat with the right hand, eat what is in front of you.",
        "arc": "Hungry and messy -> the teacher shows the three steps -> trying them -> a happy clean lunch.",
        "moral_ar": "بِسْمِ اللهِ، بِيَمِينِي، مِمَّا يَلِينِي.",
        "inspired_by": "Hadith of Umar ibn Abi Salamah, Peppa Pig: Lunch",
    },
    "sorry": {
        "title_ar": "آسِفٌ يَا صَدِيقِي",
        "summary": "Breaking something by accident, owning up and saying sorry.",
        "arc": "Oops -> hiding it -> a heavy feeling -> saying sorry -> fixing it together.",
        "moral_ar": "كَلِمَةُ آسِفٍ تُصْلِحُ القُلُوبَ.",
        "inspired_by": "The Rabbit Listened, Sorry (Really Sorry)",
    },
    "patience": {
        "title_ar": "أَنْتَظِرُ دَوْرِي",
        "summary": "Waiting for a turn on the swing or for dinner without melting down.",
        "arc": "I want it now! -> counting and breathing -> my turn comes -> it was worth it.",
        "moral_ar": "الِانْتِظَارُ صَعْبٌ، لَكِنَّ دَوْرِي سَيَأْتِي.",
        "inspired_by": "Waiting Is Not Easy! (Elephant & Piggie)",
    },
    "thankful": {
        "title_ar": "شُكْرًا",
        "summary": "Noticing small good things in the day and saying thank you (and alhamdulillah).",
        "arc": "A grumpy morning -> spotting good things one by one -> a thankful heart at bedtime.",
        "moral_ar": "أَقُولُ شُكْرًا عَلَى كُلِّ شَيْءٍ جَمِيلٍ.",
        "inspired_by": "The Thankful Book, Bear Says Thanks",
    },
    "friendship": {
        "title_ar": "صَدِيقِي الجَدِيدُ",
        "summary": "Making a first friend at the creche by being kind and saying hello.",
        "arc": "Playing alone -> a shy new kid -> a kind gesture -> two friends.",
        "moral_ar": "كَلِمَةُ مَرْحَبًا تَصْنَعُ صَدِيقًا.",
        "inspired_by": "How to Be a Friend, Elmer",
    },
    "helping": {
        "title_ar": "أَنَا مُسَاعِدٌ كَبِيرٌ",
        "summary": "Helping at home or at the creche: carrying, pouring, comforting a crying friend.",
        "arc": "Too small to help? -> small tasks done well -> everyone says thank you -> pride.",
        "moral_ar": "حَتَّى الصَّغِيرُ يَسْتَطِيعُ المُسَاعَدَةَ.",
        "inspired_by": "Daniel Tiger, Little Blue Truck",
    },
}


def theme_list():
    width = max(len(k) for k in THEMES)
    return "\n".join(f"  {k.ljust(width)}  {v['title_ar']}  -  {v['summary']}" for k, v in THEMES.items())


def get_theme(key):
    if key in THEMES:
        return dict(THEMES[key], id=key)
    # A free-text theme typed by the parent.
    return {
        "id": "custom",
        "title_ar": "",
        "summary": key,
        "arc": "Problem -> trying -> gentle resolution with the family.",
        "moral_ar": "",
        "inspired_by": "",
    }
