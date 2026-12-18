"""Writes the 10 demo books (story.json) for Omar. Run from the project root."""

import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from storybook.closings import get_closing  # noqa: E402

TODAY = f"{dt.date.today():%Y-%m-%d}"
DED = "إِلَى عُمَرَ الحَبِيبِ، مِنْ مَامَا وَبَابَا."
S = "spidey"

BOOKS = [
    # ---------------------------------------------------------------- 1 honesty
    dict(slug="01-honesty", theme="honesty", with_=["mama", "baba", S, "laura"],
         title="عُمَرُ يَقُولُ الحَقِيقَةَ", moral="الصِّدْقُ يُرِيحُ القَلْبَ.",
         cover="Omar standing proudly at the creche door in the morning sun, holding Spidey the dinosaur plush up high, big honest smile, colourful paint pots visible inside behind him. Calm top third.",
         pages=[
             ("فِي الصَّبَاحِ، ذَهَبَ عُمَرُ إِلَى الرَّوْضَةِ مَعَ مَامَا وَبَابَا وَدِينَاصُورِهِ سْبَايْدِي.", "Wide shot: Omar walking between Mama and Baba holding their hands, Spidey the dinosaur plush under his arm, the creche building with a colourful door ahead, morning light.", ["omar", "mama", "baba", S]),
             ("فِي الرَّوْضَةِ قَالَتِ المُعَلِّمَةُ لُورَا: اليَوْمَ نَرْسُمُ بِالأَلْوَانِ!", "Laura in the bright classroom holding up a big box of coloured paint pots, children sitting on a rug, Omar in front with wide excited eyes, Spidey on his lap.", ["omar", "laura", S]),
             ("رَكَضَ عُمَرُ فَرِحًا... فَوَقَعَتْ عُلْبَةُ الأَلْوَانِ! طَاخ!", "Omar running happily past a small table, his elbow knocking the paint box; the box tips in mid-air, paint pots flying, dynamic medium shot.", ["omar", S]),
             ("انْسَكَبَتِ الأَلْوَانُ عَلَى الأَرْضِ. نَظَرَ عُمَرُ حَوْلَهُ. لَمْ يَرَهُ أَحَدٌ.", "Close-up: Omar frozen, looking left and right with worried eyes, colourful paint puddles on the floor around his feet, other kids busy in the background.", ["omar"]),
             ("خَبَّأَ عُمَرُ العُلْبَةَ تَحْتَ الطَّاوِلَةِ، وَجَلَسَ بِهُدُوءٍ.", "Omar sitting very still on a small chair hugging Spidey, cheeks a little red, the paint box visibly tucked under a tablecloth-covered table next to him.", ["omar", S]),
             ("سَأَلَتْ لُورَا: مَنْ سَكَبَ الأَلْوَانَ؟ قَالَ عُمَرُ بِصَوْتٍ صَغِيرٍ: سْبَايْدِي!", "Laura kneeling by the paint puddles asking kindly, Omar pointing at the Spidey dinosaur plush on his lap and looking away, medium shot.", ["omar", "laura", S]),
             ("لَكِنَّ قَلْبَ عُمَرَ صَارَ ثَقِيلًا، ثَقِيلًا جِدًّا. لَمْ يَسْتَطِعِ اللَّعِبَ.", "Omar sitting alone in the play corner, toys untouched, shoulders down, sad face, a soft grey cloud above his head, other kids playing happily far behind.", ["omar", S]),
             ("اقْتَرَبَ عُمَرُ مِنْ لُورَا وَقَالَ: أَنَا سَكَبْتُهَا. أَنَا آسِفٌ.", "Close-up: Omar standing in front of Laura, looking up bravely with teary eyes, holding Spidey against his chest; Laura bending towards him gently.", ["omar", "laura", S]),
             ("ابْتَسَمَتْ لُورَا وَقَالَتْ: شُكْرًا لِأَنَّكَ قُلْتَ الحَقِيقَةَ! هَيَّا نُنَظِّفُ مَعًا.", "Laura and Omar wiping the colourful paint off the floor together with sponges, both smiling, Spidey propped on the table watching, warm light.", ["omar", "laura", S]),
             ("فِي المَسَاءِ حَكَى عُمَرُ لِمَامَا وَبَابَا. قَالَا: نَحْنُ فَخُورَانِ بِكَ يَا عُمَرُ!", "Evening at home: Omar on the sofa between Mama and Baba telling the story with his hands, both parents hugging him proudly, Spidey on his knees, cosy lamp light.", ["omar", "mama", "baba", S]),
         ]),
    # ---------------------------------------------------------------- 2 sharing
    dict(slug="02-sharing", theme="sharing", with_=[S, "sarah", "phibi"],
         title="عُمَرُ يُشَارِكُ", moral="المُشَارَكَةُ تَجْعَلُ اللَّعِبَ أَجْمَلَ.",
         cover="Omar and Phibi sitting on a rug at the creche, both laughing, building one big colourful block tower together, Spidey the dinosaur plush between them. Calm top third.",
         pages=[
             ("فِي الرَّوْضَةِ، وَجَدَ عُمَرُ صُنْدُوقَ المُكَعَّبَاتِ الكَبِيرَ.", "Omar kneeling by a big wooden box full of colourful blocks, eyes shining, Spidey under his arm, sunny classroom.", ["omar", S]),
             ("أَخَذَ عُمَرُ كُلَّ المُكَعَّبَاتِ وَقَالَ: هَذِهِ لِي!", "Omar hugging a huge pile of blocks with both arms, a determined pout, blocks spilling around him.", ["omar", S]),
             ("جَاءَتْ فِيبِي وَقَالَتْ: هَلْ أَلْعَبُ مَعَكَ؟ قَالَ عُمَرُ: لَا!", "Phibi standing shyly with her hands behind her back asking, Omar turning away from her covering the blocks.", ["omar", "phibi"]),
             ("جَلَسَتْ فِيبِي وَحْدَهَا فِي الزَّاوِيَةِ. كَانَتْ حَزِينَةً.", "Phibi sitting alone in a corner on a small cushion, hugging her knees, a sad face, soft light from the window.", ["phibi"]),
             ("نَظَرَ عُمَرُ إِلَى فِيبِي، ثُمَّ نَظَرَ إِلَى سْبَايْدِي. شَعَرَ بِشَيْءٍ فِي قَلْبِهِ.", "Close-up: Omar looking over at Phibi with a thoughtful face, holding Spidey close, blocks around him forgotten.", ["omar", S]),
             ("قَالَتِ المُعَلِّمَةُ سَارَة: اللَّعِبُ مَعًا أَجْمَلُ بِكَثِيرٍ يَا عُمَرُ.", "Sarah kneeling beside Omar, smiling warmly, gesturing softly towards Phibi, Omar listening.", ["omar", "sarah"]),
             ("حَمَلَ عُمَرُ المُكَعَّبَاتِ الحَمْرَاءَ وَقَالَ: فِيبِي، هَذِهِ لَكِ!", "Omar walking towards Phibi offering an armful of red blocks with a shy smile; Phibi's face lighting up.", ["omar", "phibi"]),
             ("بَنَى عُمَرُ وَفِيبِي بُرْجًا عَالِيًا، عَالِيًا جِدًّا!", "Omar and Phibi stacking blocks together on a very tall tower, both stretching up, Spidey sitting at the base, wide shot.", ["omar", "phibi", S]),
             ("ضَحِكَا مَعًا. البُرْجُ أَجْمَلُ بِكَثِيرٍ مَعَ صَدِيقَةٍ!", "Omar and Phibi laughing with hands in the air next to the finished colourful tower, blocks everywhere, joyful.", ["omar", "phibi", S]),
             ("قَالَ عُمَرُ: غَدًا نَلْعَبُ مَعًا مَرَّةً أُخْرَى! الحَمْدُ لِلّٰهِ.", "Omar and Phibi waving goodbye to each other at the creche door at pickup time, Omar holding Spidey, warm afternoon light.", ["omar", "phibi", S]),
         ]),
    # ---------------------------------------------------------------- 3 friendship
    dict(slug="03-friendship", theme="friendship", with_=[S, "johanna", "romeo"],
         title="ابْتِسَامَةُ عُمَرَ", moral="الابْتِسَامَةُ تَصْنَعُ صَدِيقًا.",
         cover="Omar and Romeo side by side at the creche, arms around each other's shoulders, both grinning, Spidey the dinosaur plush held between them. Calm top third.",
         pages=[
             ("اليَوْمَ وَلَدٌ جَدِيدٌ فِي الرَّوْضَةِ. اسْمُهُ رُومِيُو.", "Romeo standing at the classroom door holding Johanna's hand, looking down shyly, children looking at him curiously.", ["romeo", "johanna"]),
             ("وَقَفَ رُومِيُو قُرْبَ البَابِ. لَمْ يَتَكَلَّمْ. لَمْ يَلْعَبْ.", "Romeo alone by the door hugging a small backpack, big worried eyes, the busy classroom behind.", ["romeo"]),
             ("نَظَرَ عُمَرُ إِلَى رُومِيُو. كَانَ رُومِيُو يَبْدُو خَائِفًا.", "Omar sitting on the rug with Spidey, looking over at Romeo with a kind curious face.", ["omar", S]),
             ("قَالَتِ المُعَلِّمَةُ يُوهَانَا: الابْتِسَامَةُ هَدِيَّةٌ صَغِيرَةٌ تَجْعَلُ القَلْبَ سَعِيدًا.", "Johanna kneeling next to Omar whispering kindly with a smile, pointing gently towards Romeo.", ["omar", "johanna"]),
             ("مَشَى عُمَرُ إِلَى رُومِيُو وَابْتَسَمَ ابْتِسَامَةً كَبِيرَةً.", "Omar walking towards Romeo with a huge warm smile, Spidey under his arm, Romeo peeking up.", ["omar", "romeo", S]),
             ("قَالَ عُمَرُ: مَرْحَبًا! أَنَا عُمَرُ، وَهَذَا سْبَايْدِي.", "Close-up: Omar holding out Spidey the dinosaur towards Romeo like an introduction, Romeo's first tiny smile.", ["omar", "romeo", S]),
             ("ابْتَسَمَ رُومِيُو. ابْتِسَامَةٌ صَغِيرَةٌ... ثُمَّ كَبِيرَةٌ!", "Romeo's face in close-up breaking into a big happy smile, freckles, eyes shining.", ["romeo"]),
             ("لَعِبَ عُمَرُ وَرُومِيُو بِالسَّيَّارَاتِ. بِرّْم بِرّْم!", "Omar and Romeo lying on the floor pushing toy cars along a play-mat road, Spidey riding on a truck, laughing.", ["omar", "romeo", S]),
             ("فِي وَقْتِ الغَدَاءِ، جَلَسَا مَعًا. صَارَا صَدِيقَيْنِ.", "Omar and Romeo sitting side by side at a small lunch table sharing fruit, Johanna pouring water, cosy.", ["omar", "romeo", "johanna"]),
             ("قَالَ عُمَرُ: ابْتِسَامَةٌ وَاحِدَةٌ... وَصَدِيقٌ جَدِيدٌ! الحَمْدُ لِلّٰهِ.", "Omar and Romeo waving goodbye at the creche gate at pickup time, Omar holding Spidey, golden afternoon light.", ["omar", "romeo", S]),
         ]),
    # ---------------------------------------------------------------- 4 patience
    dict(slug="04-patience", theme="patience", with_=[S, "laura", "romeo", "phibi"],
         title="عُمَرُ يَنْتَظِرُ دَوْرَهُ", moral="الِانْتِظَارُ صَعْبٌ، لَكِنَّ دَوْرِي يَأْتِي.",
         cover="Omar at the top of a bright red slide in the creche garden, arms up with joy, Spidey the dinosaur plush on his lap, sunny day. Calm top third.",
         pages=[
             ("فِي حَدِيقَةِ الرَّوْضَةِ زَحْلُوقَةٌ حَمْرَاءُ كَبِيرَةٌ.", "Wide shot of the creche garden with a big red slide, green grass, flowers, kids playing, sunny morning.", []),
             ("رَكَضَ عُمَرُ إِلَيْهَا... لَكِنْ، كَانَ هُنَاكَ صَفٌّ طَوِيلٌ!", "Omar arriving at the slide and stopping, surprised, in front of a line of children waiting: Romeo and Phibi among them.", ["omar", "romeo", "phibi", S]),
             ("قَالَ عُمَرُ: أُرِيدُ الآنَ! الآنَ! وَدَفَعَ قَلِيلًا.", "Omar frowning with clenched fists, trying to squeeze past Romeo in the line, Romeo looking upset.", ["omar", "romeo", S]),
             ("قَالَتِ المُعَلِّمَةُ لُورَا: كُلُّ وَاحِدٍ لَهُ دَوْرٌ يَا عُمَرُ. انْتَظِرْ قَلِيلًا.", "Laura kneeling next to Omar at the bottom of the slide, talking gently, hand on his shoulder.", ["omar", "laura", S]),
             ("جَلَسَ عُمَرُ مَعَ سْبَايْدِي وَأَخَذَ نَفَسًا عَمِيقًا. وَاحِدٌ... اثْنَانِ... ثَلَاثَةٌ.", "Omar sitting on the grass hugging Spidey, eyes closed, taking a deep breath, calm, the slide in the background.", ["omar", S]),
             ("نَزَلَتْ فِيبِي. وِيييي! ثُمَّ نَزَلَ رُومِيُو. وِيييي!", "Phibi sliding down the red slide with arms up, Romeo waiting at the top, Omar watching and starting to smile.", ["omar", "romeo", "phibi"]),
             ("عَدَّ عُمَرُ الأَطْفَالَ: وَاحِدٌ، اثْنَانِ... اقْتَرَبَ دَوْرُهُ!", "Omar standing in the line now, counting on his fingers, excited but patient, Spidey under his arm.", ["omar", S]),
             ("قَالَتْ لُورَا: دَوْرُكَ يَا عُمَرُ! صَعِدَ عُمَرُ بِسُرْعَةٍ.", "Omar climbing the ladder of the slide with a huge grin, Laura cheering beside it.", ["omar", "laura", S]),
             ("وِيييييي! نَزَلَ عُمَرُ وَسْبَايْدِي مَعًا. كَانَ الأَمْرُ يَسْتَحِقُّ الِانْتِظَارَ!", "Omar whooshing down the slide with Spidey on his lap, hair flying, pure joy, friends clapping below.", ["omar", "romeo", "phibi", S]),
             ("قَالَ عُمَرُ: الِانْتِظَارُ صَعْبٌ... لَكِنَّ دَوْرِي جَاءَ! الحَمْدُ لِلّٰهِ.", "Omar at the bottom of the slide hugging Spidey, laughing, Romeo and Phibi beside him, sunny garden.", ["omar", "romeo", "phibi", S]),
         ]),
    # ---------------------------------------------------------------- 5 thankful
    dict(slug="05-thankful", theme="thankful", with_=["mama", "baba", S, "sarah"],
         title="شُكْرًا يَا رَبِّ", moral="أَقُولُ شُكْرًا عَلَى كُلِّ شَيْءٍ جَمِيلٍ.",
         cover="Omar in a yellow raincoat jumping in a puddle outside the creche, big laugh, Spidey the dinosaur plush under his arm, rain drops and a rainbow. Calm top third.",
         pages=[
             ("فِي الصَّبَاحِ كَانَتِ السَّمَاءُ رَمَادِيَّةً وَالمَطَرُ يَنْزِلُ. تَذَمَّرَ عُمَرُ: لَا أُحِبُّ المَطَرَ!", "Omar at the window at home in pyjamas, grumpy face, rain on the glass, Spidey beside him.", ["omar", S]),
             ("قَالَتْ مَامَا: هَيَّا نَبْحَثُ عَنْ أَشْيَاءَ جَمِيلَةٍ اليَوْمَ. وَاحِدَةً... وَاحِدَةً.", "Mama kneeling to put a yellow raincoat on Omar, smiling, Baba holding an umbrella at the door.", ["omar", "mama", "baba"]),
             ("فِي الطَّرِيقِ، رَأَى عُمَرُ بِرْكَةَ مَاءٍ. طَاخ! طَاخ! ضَحِكَ عُمَرُ.", "Omar in yellow raincoat and boots jumping in a puddle, water splashing, Mama and Baba laughing under the umbrella.", ["omar", "mama", "baba", S]),
             ("فِي الرَّوْضَةِ، أَعْطَتْهُ المُعَلِّمَةُ سَارَة كُوبًا مِنَ الحَلِيبِ الدَّافِئِ. مممم!", "Sarah handing Omar a steaming cup of warm milk at a small table, Omar's hands around it, cosy classroom, rain outside the window.", ["omar", "sarah", S]),
             ("لَعِبَ عُمَرُ مَعَ أَصْدِقَائِهِ بِالمُكَعَّبَاتِ. كَانَ ذَلِكَ جَمِيلًا.", "Omar and several children playing with blocks on the rug, Spidey next to him, happy faces.", ["omar", S]),
             ("ثُمَّ... تَوَقَّفَ المَطَرُ! وَظَهَرَ قَوْسُ قُزَحَ فِي السَّمَاءِ!", "Omar and kids pressed against the classroom window pointing at a big rainbow over the garden, Sarah behind them.", ["omar", "sarah"]),
             ("عَدَّ عُمَرُ عَلَى أَصَابِعِهِ: البِرْكَةُ، الحَلِيبُ، الأَصْدِقَاءُ، قَوْسُ قُزَحَ... أَشْيَاءُ جَمِيلَةٌ كَثِيرَةٌ!", "Close-up: Omar counting on his fingers with a big smile, Spidey under his arm, rainbow light on his face.", ["omar", S]),
             ("فِي المَسَاءِ، حَضَنَ عُمَرُ مَامَا وَبَابَا وَقَالَ: شُكْرًا!", "Omar hugging Mama and Baba together in a warm group hug at home, Spidey squished in the middle.", ["omar", "mama", "baba", S]),
             ("وَقَبْلَ النَّوْمِ، رَفَعَ عُمَرُ يَدَيْهِ وَقَالَ: شُكْرًا يَا رَبِّ عَلَى هَذَا اليَوْمِ.", "Omar sitting in bed with small hands raised in dua, eyes closed and smiling, Spidey beside the pillow, soft night lamp.", ["omar", S]),
             ("نَامَ عُمَرُ وَقَلْبُهُ مَلِيءٌ بِالفَرَحِ. الحَمْدُ لِلّٰهِ.", "Omar asleep peacefully hugging Spidey, moonlight through the window, a tiny rainbow drawing pinned on the wall.", ["omar", S]),
         ]),
    # ---------------------------------------------------------------- 6 cleanliness
    dict(slug="06-cleanliness", theme="cleanliness", with_=[S, "laura", "romeo"],
         title="أَيْدِي عُمَرَ النَّظِيفَةُ", moral="النَّظَافَةُ مِنَ الإِيمَانِ.",
         cover="Omar at a small sink at the creche showing his two soapy bubbly hands to the viewer with a proud grin, Spidey the dinosaur plush on the shelf beside him. Calm top third.",
         pages=[
             ("لَعِبَ عُمَرُ وَرُومِيُو فِي حَدِيقَةِ الرَّوْضَةِ بِالتُّرَابِ وَالطِّينِ.", "Omar and Romeo digging in a garden mud patch with small spades, mud on their hands and knees, Spidey sitting on a rock, sunny.", ["omar", "romeo", S]),
             ("رَنَّ الجَرَسُ. وَقْتُ الغَدَاءِ! رَكَضَ عُمَرُ إِلَى الطَّاوِلَةِ.", "Omar running towards the lunch table inside, muddy hands outstretched, plates of food on the table.", ["omar", S]),
             ("قَالَتِ المُعَلِّمَةُ لُورَا: انْتَظِرْ يَا عُمَرُ! انْظُرْ إِلَى يَدَيْكَ.", "Laura gently stopping Omar with a smile and pointing at his muddy hands; Omar looking at his palms, surprised.", ["omar", "laura"]),
             ("نَظَرَ عُمَرُ. يَدَاهُ بُنِّيَّتَانِ! قَالَ: أُووه!", "Close-up: Omar's two muddy brown hands held up in front of his surprised face.", ["omar"]),
             ("قَالَتْ لُورَا: المَاءُ وَالصَّابُونُ يَطْرُدَانِ الجَرَاثِيمَ الصَّغِيرَةَ.", "Laura at the small sink turning the tap on, Omar on a step stool watching the water, Romeo waiting behind.", ["omar", "laura", "romeo"]),
             ("فَرَكَ عُمَرُ يَدَيْهِ: فُقَاعَاتٌ! فُقَاعَاتٌ فِي كُلِّ مَكَانٍ!", "Omar rubbing his soapy hands, lots of bubbles floating around, laughing, Romeo blowing a bubble.", ["omar", "romeo"]),
             ("غَسَلَ عُمَرُ بَيْنَ الأَصَابِعِ وَتَحْتَ الأَظَافِرِ. وَاحِدٌ، اثْنَانِ، ثَلَاثَةٌ... عَشَرَةٌ!", "Close-up of Omar's hands under running water, counting on his fingers, Laura's hands helping.", ["omar", "laura"]),
             ("جَفَّفَ عُمَرُ يَدَيْهِ. نَظِيفَتَانِ وَلَامِعَتَانِ!", "Omar drying his hands with a small towel, showing clean hands proudly, Spidey on the shelf.", ["omar", S]),
             ("جَلَسَ عُمَرُ وَرُومِيُو وَأَكَلَا بِأَيْدٍ نَظِيفَةٍ. مممم، لَذِيذٌ!", "Omar and Romeo at the lunch table eating happily with clean hands, Laura serving, Spidey on a chair.", ["omar", "romeo", "laura", S]),
             ("قَالَ عُمَرُ: يَدَايَ نَظِيفَتَانِ! الحَمْدُ لِلّٰهِ.", "Omar waving two clean hands at the viewer with a big smile, bright classroom behind.", ["omar", S]),
         ]),
    # ---------------------------------------------------------------- 7 forgiveness
    dict(slug="07-forgiveness", theme="forgiveness", with_=[S, "johanna", "phibi"],
         title="عُمَرُ يُسَامِحُ", moral="أُسَامِحُ، فَيَرْتَاحُ قَلْبِي.",
         cover="Omar and Phibi hugging in the creche classroom, both smiling, a colourful block castle beside them, Spidey the dinosaur plush at their feet. Calm top third.",
         pages=[
             ("بَنَى عُمَرُ قَلْعَةً كَبِيرَةً مِنَ المُكَعَّبَاتِ. كَانَتْ أَجْمَلَ قَلْعَةٍ!", "Omar admiring a big colourful block castle on the rug, proud smile, Spidey sitting on a block like a guard.", ["omar", S]),
             ("جَاءَتْ فِيبِي تَرْكُضُ... وَلَمْ تَرَ القَلْعَةَ. بُووم!", "Phibi running across the rug, her foot hitting the castle, blocks flying, Omar's mouth open in shock.", ["omar", "phibi", S]),
             ("وَقَعَتِ القَلْعَةُ كُلُّهَا. صَرَخَ عُمَرُ: فِيبِي!!", "Omar standing over the scattered blocks, red angry face, fists clenched, Phibi startled.", ["omar", "phibi"]),
             ("كَانَ عُمَرُ غَاضِبًا جِدًّا. شَعَرَ بِالنَّارِ فِي بَطْنِهِ.", "Close-up: Omar with crossed arms and an angry frown, small cartoon steam puffs above his head, Spidey on the floor.", ["omar", S]),
             ("قَالَتْ فِيبِي: أَنَا آسِفَةٌ يَا عُمَرُ. لَمْ أَقْصِدْ. ثُمَّ بَكَتْ.", "Phibi standing with hands clasped, tears on her cheeks, saying sorry, Omar looking at her.", ["omar", "phibi"]),
             ("قَالَتِ المُعَلِّمَةُ يُوهَانَا: حِينَ نُسَامِحُ، تَذْهَبُ النَّارُ وَيَرْتَاحُ القَلْبُ.", "Johanna kneeling between Omar and Phibi, a hand on each child's shoulder, speaking gently.", ["omar", "phibi", "johanna"]),
             ("أَخَذَ عُمَرُ نَفَسًا عَمِيقًا. نَظَرَ إِلَى فِيبِي. كَانَتْ حَزِينَةً حَقًّا.", "Omar breathing deeply, his face softening, looking at sad Phibi, Spidey in his hands.", ["omar", "phibi", S]),
             ("قَالَ عُمَرُ: أُسَامِحُكِ يَا فِيبِي. هَيَّا نَبْنِي مَعًا.", "Omar offering Phibi a block with a small smile, Phibi wiping her tears and smiling back.", ["omar", "phibi"]),
             ("بَنَيَا قَلْعَةً جَدِيدَةً، أَكْبَرَ وَأَجْمَلَ! وَسْبَايْدِي هُوَ الحَارِسُ.", "Omar and Phibi building a bigger castle together, Spidey standing on top like a guard, both laughing.", ["omar", "phibi", S]),
             ("ذَهَبَتِ النَّارُ مِنْ بَطْنِ عُمَرَ، وَجَاءَ الفَرَحُ. الحَمْدُ لِلّٰهِ.", "Omar and Phibi hugging next to the new castle, Johanna smiling in the background, warm light.", ["omar", "phibi", "johanna", S]),
         ]),
    # ---------------------------------------------------------------- 8 helping
    dict(slug="08-helping", theme="helping", with_=[S, "sarah", "romeo", "phibi"],
         title="عُمَرُ المُسَاعِدُ", moral="حَتَّى الصَّغِيرُ يَسْتَطِيعُ المُسَاعَدَةَ.",
         cover="Omar carrying a small basket of toys with a proud smile at the creche, Spidey the dinosaur plush peeking out of the basket, friends behind him. Calm top third.",
         pages=[
             ("قَالَتِ المُعَلِّمَةُ سَارَة: اليَوْمَ نَحْتَاجُ إِلَى مُسَاعِدِينَ. مَنْ يُسَاعِدُ؟", "Sarah standing in the classroom with a basket, asking the children, Omar's hand shooting up high, Spidey under his other arm.", ["omar", "sarah", S]),
             ("قَالَ عُمَرُ: أَنَا! أَنَا! لَكِنْ... أَنَا صَغِيرٌ. مَاذَا أَفْعَلُ؟", "Close-up: Omar with his hand up but a doubtful face, looking at his small hands.", ["omar"]),
             ("رَأَى عُمَرُ رُومِيُو يُحَاوِلُ لُبْسَ مِعْطَفِهِ. كَانَ الكُمُّ مَقْلُوبًا!", "Romeo struggling with a coat, one sleeve inside out, frustrated, near the coat hooks.", ["romeo"]),
             ("سَاعَدَهُ عُمَرُ. هُوبْ! دَخَلَتِ الذِّرَاعُ! قَالَ رُومِيُو: شُكْرًا!", "Omar holding Romeo's coat sleeve open while Romeo slides his arm in, both grinning.", ["omar", "romeo"]),
             ("رَأَى عُمَرُ فِيبِي تَبْكِي. وَقَعَ كُوبُهَا وَانْسَكَبَ المَاءُ.", "Phibi crying beside a spilled cup of water on the floor, Omar noticing from across the room.", ["omar", "phibi"]),
             ("أَحْضَرَ عُمَرُ مِنْشَفَةً وَمَسَحَ المَاءَ. وَأَعْطَى فِيبِي سْبَايْدِي لِتَحْضُنَهُ.", "Omar wiping the floor with a towel while Phibi hugs Spidey the dinosaur, her tears drying.", ["omar", "phibi", S]),
             ("ثُمَّ سَاعَدَ عُمَرُ سَارَة فِي جَمْعِ الأَلْعَابِ. مُكَعَّبٌ هُنَا، سَيَّارَةٌ هُنَاكَ.", "Omar dropping toys into a basket Sarah is holding, toys all around, both smiling.", ["omar", "sarah"]),
             ("قَالَتْ سَارَة: عُمَرُ مُسَاعِدٌ كَبِيرٌ! صَفَّقَ الجَمِيعُ.", "Sarah clapping with Romeo and Phibi, Omar in the middle blushing proudly, holding Spidey.", ["omar", "sarah", "romeo", "phibi", S]),
             ("شَعَرَ عُمَرُ بِالدِّفْءِ فِي قَلْبِهِ. المُسَاعَدَةُ تَجْعَلُنِي سَعِيدًا!", "Close-up: Omar with a glowing happy smile, a little heart shape in the air, Spidey hugged.", ["omar", S]),
             ("قَالَ عُمَرُ: أَنَا صَغِيرٌ، لَكِنِّي أَسْتَطِيعُ المُسَاعَدَةَ! الحَمْدُ لِلّٰهِ.", "Omar standing tall with a tidy classroom behind him, thumbs up, friends waving.", ["omar", "romeo", "phibi", S]),
         ]),
    # ---------------------------------------------------------------- 9 gentleness
    dict(slug="09-gentleness", theme="gentleness", with_=[S, "johanna", "romeo"],
         title="عُمَرُ وَالأَرْنَبُ", moral="الرِّفْقُ يَجْعَلُ الجَمِيعَ سُعَدَاءَ.",
         cover="Omar sitting cross-legged in the creche garden with a soft white rabbit calmly on his lap, stroking it gently with one finger, Spidey the dinosaur plush beside him. Calm top third.",
         pages=[
             ("فِي الرَّوْضَةِ أَرْنَبٌ أَبْيَضُ صَغِيرٌ اسْمُهُ قُطْنَة.", "A small white rabbit with pink ears in a cosy hutch in the creche garden, carrots and hay, sunny.", []),
             ("رَكَضَ عُمَرُ إِلَيْهِ وَصَرَخَ: أَرْنَبٌ! وَمَدَّ يَدَيْهِ بِسُرْعَةٍ.", "Omar rushing towards the rabbit with arms stretched out, loud excited face, Spidey flying under his arm.", ["omar", S]),
             ("خَافَ الأَرْنَبُ وَاخْتَبَأَ فِي الزَّاوِيَةِ. كَانَ يَرْتَجِفُ.", "The rabbit huddled trembling in a corner of the hutch, Omar's surprised face looking in.", ["omar"]),
             ("قَالَتِ المُعَلِّمَةُ يُوهَانَا: الأَرْنَبُ صَغِيرٌ وَيَخَافُ. نَقْتَرِبُ بِرِفْقٍ.", "Johanna crouching next to Omar by the hutch, finger on her lips, speaking softly.", ["omar", "johanna"]),
             ("جَلَسَ عُمَرُ عَلَى العُشْبِ بِهُدُوءٍ. لَمْ يَتَحَرَّكْ. حَتَّى سْبَايْدِي جَلَسَ بِهُدُوءٍ.", "Omar sitting very still on the grass with Spidey placed next to him, the rabbit peeking out of the hutch.", ["omar", S]),
             ("خَرَجَ الأَرْنَبُ خُطْوَةً... خُطْوَةً... وَشَمَّ يَدَ عُمَرَ.", "The rabbit hopping slowly towards Omar's open hand resting on the grass, Omar holding his breath with wide eyes.", ["omar"]),
             ("مَسَحَ عُمَرُ عَلَى ظَهْرِهِ بِإِصْبَعٍ وَاحِدٍ. نَاعِمٌ... نَاعِمٌ جِدًّا!", "Close-up: Omar stroking the rabbit's back gently with one finger, the rabbit relaxed, soft smile.", ["omar"]),
             ("جَاءَ رُومِيُو وَجَلَسَ بِهُدُوءٍ أَيْضًا. لَمَسَ الأَرْنَبَ بِرِفْقٍ.", "Romeo sitting next to Omar, both gently petting the calm rabbit, Johanna watching happily.", ["omar", "romeo", "johanna"]),
             ("أَكَلَ الأَرْنَبُ جَزَرَةً مِنْ يَدِ عُمَرَ. كَرْمَش كَرْمَش!", "The rabbit munching a carrot held by Omar, Omar giggling, Romeo laughing.", ["omar", "romeo"]),
             ("قَالَ عُمَرُ: بِرِفْقٍ، صَارَ الأَرْنَبُ صَدِيقِي! الحَمْدُ لِلّٰهِ.", "Omar with the rabbit on his lap, Spidey beside him, Romeo and Johanna around, sunny garden, everyone smiling.", ["omar", "romeo", "johanna", S]),
         ]),
    # ---------------------------------------------------------------- 10 eating
    dict(slug="10-eating", theme="eating", with_=[S, "laura", "phibi"],
         title="بِسْمِ اللهِ، هَيَّا نَأْكُلُ", moral="بِسْمِ اللهِ، بِيَمِينِي، مِمَّا يَلِينِي.",
         cover="Omar at a small lunch table at the creche holding a spoon in his right hand with a big smile, a colourful plate of rice and vegetables in front of him, Spidey the dinosaur plush on the chair beside him. Calm top third.",
         pages=[
             ("رَنَّ جَرَسُ الغَدَاءِ. قَالَ عُمَرُ: أَنَا جَائِعٌ جِدًّا!", "Omar running to the lunch table holding his tummy with a hungry face, Spidey under his arm, Phibi already seated.", ["omar", "phibi", S]),
             ("عَلَى الطَّاوِلَةِ أَرُزٌّ وَدَجَاجٌ وَجَزَرٌ. مممم!", "Close-up of a colourful lunch plate: rice, chicken, carrot sticks and peas, small cups of water, Omar's eager eyes behind.", ["omar"]),
             ("مَدَّ عُمَرُ يَدَيْهِ الاثْنَتَيْنِ وَأَخَذَ مِنْ صَحْنِ فِيبِي! تَنَاثَرَ الأَرُزُّ.", "Omar grabbing food with both hands across the table from Phibi's plate, rice flying, Phibi surprised.", ["omar", "phibi"]),
             ("قَالَتِ المُعَلِّمَةُ لُورَا: مَهْلًا يَا عُمَرُ! لِلْأَكْلِ ثَلَاثُ خُطُوَاتٍ صَغِيرَةٍ.", "Laura sitting at the small table holding up three fingers, smiling, Omar listening with rice on his cheek.", ["omar", "laura"]),
             ("أَوَّلًا: نَقُولُ بِسْمِ اللهِ.", "Omar with hands together, eyes closed, saying bismillah before his plate, Laura nodding, Phibi copying.", ["omar", "laura", "phibi"]),
             ("ثَانِيًا: نَأْكُلُ بِاليَدِ اليُمْنَى. هَذِهِ يَدِي اليُمْنَى!", "Close-up: Omar holding a spoon in his right hand and lifting it proudly, left hand on the table.", ["omar"]),
             ("ثَالِثًا: نَأْكُلُ مِمَّا أَمَامَنَا. صَحْنِي أَنَا!", "Omar eating neatly from his own plate directly in front of him, Phibi eating from hers, both smiling.", ["omar", "phibi"]),
             ("أَكَلَ عُمَرُ بِهُدُوءٍ. مممم، الأَرُزُّ لَذِيذٌ! وَالجَزَرُ كَرْمَش كَرْمَش!", "Omar happily crunching a carrot stick, clean face, Spidey on the chair beside, cosy lunch room.", ["omar", S]),
             ("انْتَهَى عُمَرُ وَقَالَ: الحَمْدُ لِلّٰهِ! صَحْنِي نَظِيفٌ!", "Omar showing his empty clean plate proudly to Laura, Laura clapping, Phibi giving a thumbs up.", ["omar", "laura", "phibi"]),
             ("قَالَتْ لُورَا: بِسْمِ اللهِ، بِاليَمِينِ، مِمَّا يَلِينِي. أَحْسَنْتَ يَا عُمَرُ!", "Omar hugging Spidey after lunch with a satisfied smile, Laura beside him, afternoon light through the window.", ["omar", "laura", S]),
         ]),
]


def main(out_root):
    out_root = Path(out_root)
    for b in BOOKS:
        story = {
            "title": b["title"],
            "dedication": DED,
            "cover_scene": b["cover"],
            "moral": b["moral"],
            "pages": [
                {"n": i + 1, "text": t, "scene": s, "characters": c}
                for i, (t, s, c) in enumerate(b["pages"])
            ],
            "closing": get_closing(b["theme"]),
            "meta": {
                "kid": "omar", "with": b["with_"], "theme": b["theme"], "place": "the creche",
                "style": "watercolor", "date": TODAY, "models": ["hand-written", "image-generator (Nano Banana)"],
            },
        }
        d = out_root / b["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "story.json").write_text(json.dumps(story, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(d / "story.json", "-", story["title"], f"({len(story['pages'])} pages)")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "books")
