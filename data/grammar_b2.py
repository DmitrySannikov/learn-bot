"""B2-level grammar topics with explanations and exercise pools.

Each topic has:
  - title, level, order_num
  - explanation: dict with rule / when_to_use / common_mistakes / examples
  - exercises: list of dicts with question / options / correct (0-indexed) / hint
"""

TOPICS = [
    # ──────────────────────────────────────────────────────────────
    # 1. Third & Mixed Conditionals
    # ──────────────────────────────────────────────────────────────
    {
        "title": "Third & Mixed Conditionals",
        "level": "B2",
        "order_num": 1,
        "explanation": {
            "rule": (
                "The <b>third conditional</b> is formed with <i>If + past perfect, would have + "
                "past participle</i>. It describes hypothetical past situations — things that did "
                "NOT happen — and their imagined results.\n\n"
                "The <b>mixed conditional</b> combines tenses to show that a past event has a "
                "present consequence, or that a present state explains a past result:\n"
                "• <b>Type 1 (past → present):</b> <i>If + past perfect, would + infinitive</i> "
                "— a past action with a current result.\n"
                "• <b>Type 2 (present → past):</b> <i>If + past simple/were, would have + "
                "past participle</i> — a present/permanent condition explains something in the past."
            ),
            "when_to_use": (
                "Use the <b>third conditional</b> to imagine how the past could have been "
                "different and speculate about alternative outcomes: regrets, missed opportunities, "
                "or relief that something did not happen.\n\n"
                "Use a <b>mixed conditional</b> when the time frame of the condition differs from "
                "the time frame of the result. For example:\n"
                "• 'If I <i>had taken</i> that job offer, I <i>would be</i> living in Tokyo now.' "
                "(Past decision → present life situation)\n"
                "• 'If she <i>were</i> more organised, she <i>would have finished</i> on time.' "
                "(Present personality trait → past result)\n\n"
                "In formal contexts, you can invert the if-clause by omitting 'if' and placing "
                "'Had' before the subject: <i>Had I known, I would have acted differently.</i>"
            ),
            "common_mistakes": (
                "1. Using <b>'would have'</b> in the if-clause: "
                "✗ 'If I <i>would have</i> known…' → ✓ 'If I <i>had</i> known…'\n"
                "2. Using <b>simple past</b> instead of past perfect in the if-clause: "
                "✗ 'If she <i>left</i> earlier, she wouldn't have missed the train.' → "
                "✓ 'If she <i>had left</i> earlier…'\n"
                "3. Forgetting the <b>perfect infinitive</b> in the main clause: "
                "✗ 'I would arrive on time if I had left earlier.' → "
                "✓ 'I would <i>have arrived</i> on time…' (unless it's a mixed conditional)\n"
                "4. Mixing up mixed and third conditionals when the context clearly shows "
                "a present result."
            ),
            "examples": [
                "If they had caught an earlier train, they would have arrived on time.",
                "She wouldn't have failed the exam if she had revised properly.",
                "Had I known about the delay, I would have left an hour earlier. (formal inversion)",
                "If he hadn't invested in that start-up, he would be bankrupt now. (mixed: past→present)",
                "If I weren't so shy, I would have spoken to her at the party. (mixed: present→past)",
                "Would you have accepted the offer if they had approached you sooner?",
                "If she had moved to Paris ten years ago, she'd be fluent in French by now. (mixed)",
                "They could have won the championship if their striker hadn't been injured.",
            ],
        },
        "exercises": [
            {
                "question": "If I ___ my keys, I wouldn't have locked myself out.",
                "options": ["didn't lose", "hadn't lost", "wouldn't lose", "won't have lost"],
                "correct": 1,
                "hint": "Third conditional if-clause uses 'had + past participle'.",
            },
            {
                "question": "She would have got the promotion if she ___ harder.",
                "options": ["worked", "had worked", "works", "would have worked"],
                "correct": 1,
                "hint": "Never use 'would have' in the if-clause. Use 'had + past participle'.",
            },
            {
                "question": "If they ___ the match, they would have gone to the finals.",
                "options": ["won", "had won", "have won", "would win"],
                "correct": 1,
                "hint": "Third conditional if-clause requires past perfect.",
            },
            {
                "question": "We wouldn't be in debt now if we ___ that house. (past cause → present result)",
                "options": ["hadn't bought", "didn't buy", "wouldn't buy", "haven't bought"],
                "correct": 0,
                "hint": "Mixed conditional (past→present): past perfect in the if-clause, 'would + infinitive' in the main clause.",
            },
            {
                "question": "Which sentence is grammatically CORRECT?",
                "options": [
                    "If I would have seen him, I would have told him.",
                    "If I had seen him, I would have told him.",
                    "If I have seen him, I would have told him.",
                    "If I saw him, I would have told him.",
                ],
                "correct": 1,
                "hint": "Never use 'would' in the if-clause of a conditional.",
            },
            {
                "question": "If you ___ the instructions, the machine wouldn't have broken.",
                "options": ["followed", "had followed", "would follow", "have followed"],
                "correct": 1,
                "hint": "Third conditional if-clause: 'had + past participle'.",
            },
            {
                "question": "She might have ___ the project on time if she'd had more resources.",
                "options": ["complete", "completing", "completed", "to complete"],
                "correct": 2,
                "hint": "After any modal perfect (might have, could have, etc.) use the past participle.",
            },
            {
                "question": "What does this sentence mean? 'If he had studied medicine, he would be a doctor now.'",
                "options": [
                    "He studied medicine and is a doctor.",
                    "He didn't study medicine, so he is not a doctor now.",
                    "He will study medicine and become a doctor.",
                    "He is studying medicine and may become a doctor.",
                ],
                "correct": 1,
                "hint": "This is a mixed conditional (past→present): the past choice is different from reality, and the present result also differs.",
            },
            {
                "question": "Identify the error: 'If she would have told me, I could have helped.'",
                "options": [
                    "'would have told' should be 'had told'",
                    "'could have helped' should be 'could help'",
                    "The sentence is correct.",
                    "'If' should be 'Unless'",
                ],
                "correct": 0,
                "hint": "'Would have' cannot appear in the if-clause of a conditional.",
            },
            {
                "question": "___ they known about the problem, they would have acted immediately. (formal inversion)",
                "options": ["Was", "Were", "Had", "Would"],
                "correct": 2,
                "hint": "Inverted third conditional omits 'if': 'Had + subject + past participle'.",
            },
            {
                "question": "Choose the correct MIXED conditional: The speaker is naturally shy and didn't speak to anyone at the party.",
                "options": [
                    "If I hadn't been shy, I would have talked to someone.",
                    "If I weren't so shy, I would have talked to someone.",
                    "If I weren't shy, I would talk to someone.",
                    "If I hadn't been shy, I would talk to someone.",
                ],
                "correct": 1,
                "hint": "Mixed conditional type 2 (present→past): present permanent trait ('weren't') → past result ('would have talked').",
            },
            {
                "question": "If she had taken the other route, she ___ here by now.",
                "options": ["would be", "would have been", "was", "had been"],
                "correct": 0,
                "hint": "Mixed conditional (past action → present result): main clause uses 'would + infinitive'.",
            },
            {
                "question": "They wouldn't have ___ the event if the venue had been available.",
                "options": ["cancel", "cancelled", "have cancelled", "cancelling"],
                "correct": 1,
                "hint": "After 'wouldn't have' use the past participle.",
            },
            {
                "question": "What is the correct transformation of: 'I didn't save the file, so I lost my work.'",
                "options": [
                    "If I saved the file, I wouldn't lose my work.",
                    "If I had saved the file, I wouldn't have lost my work.",
                    "If I would save the file, I wouldn't have lost my work.",
                    "If I have saved the file, I wouldn't lose my work.",
                ],
                "correct": 1,
                "hint": "Unreal past situation + past result = third conditional.",
            },
            {
                "question": "If it ___ so late, we could have stayed longer.",
                "options": ["isn't", "wasn't", "hadn't been", "weren't"],
                "correct": 2,
                "hint": "Third conditional if-clause requires past perfect.",
            },
            {
                "question": "She could ___ the world record if she had trained properly.",
                "options": ["break", "have broken", "be breaking", "broke"],
                "correct": 1,
                "hint": "Third conditional main clause: 'could have + past participle'.",
            },
            {
                "question": "Identify the error: 'If they had left earlier, they would arrive on time.'",
                "options": [
                    "'had left' should be 'left'",
                    "'would arrive' should be 'would have arrived'",
                    "The sentence is correct.",
                    "'on time' should be 'in time'",
                ],
                "correct": 1,
                "hint": "Third conditional main clause needs 'would have + past participle', not 'would + infinitive'.",
            },
            {
                "question": "She ___ so upset if you had explained the situation calmly.",
                "options": ["wouldn't be", "wouldn't have been", "won't be", "hadn't been"],
                "correct": 1,
                "hint": "Third conditional main clause: 'would have + past participle'.",
            },
            {
                "question": "Choose the correct sentence for this situation: You forgot your umbrella and got wet.",
                "options": [
                    "If I took my umbrella, I wouldn't get wet.",
                    "If I had taken my umbrella, I wouldn't have got wet.",
                    "If I would take my umbrella, I wouldn't get wet.",
                    "If I had taken my umbrella, I wouldn't get wet now.",
                ],
                "correct": 1,
                "hint": "Unreal past situation + past result = third conditional.",
            },
            {
                "question": "Which sentence is a THIRD conditional (not mixed)?",
                "options": [
                    "If I had studied law, I would be a lawyer now.",
                    "If she weren't so stubborn, she would have apologised.",
                    "If they had invested wisely, they would have retired early.",
                    "If he had been born in Spain, he would speak Spanish.",
                ],
                "correct": 2,
                "hint": "A pure third conditional has past perfect in both clauses' time frames: past cause → past result.",
            },
            {
                "question": "___ I been more careful, I wouldn't have made that mistake. (formal inversion)",
                "options": ["Was", "Were", "Had", "Should"],
                "correct": 2,
                "hint": "Inverted third conditional: 'Had + subject + past participle' replaces 'If I had...'",
            },
            {
                "question": "What does 'If I had been born in France, I would speak French fluently now' express?",
                "options": [
                    "A future possibility",
                    "A present habitual action",
                    "A past fact with a present consequence",
                    "An imaginary present situation",
                ],
                "correct": 2,
                "hint": "Mixed conditional (past→present): the speaker was not born in France (past fact) and therefore does not speak French now (present consequence).",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────
    # 2. Modal Perfect
    # ──────────────────────────────────────────────────────────────
    {
        "title": "Modal Perfect",
        "level": "B2",
        "order_num": 2,
        "explanation": {
            "rule": (
                "Modal perfect is formed with: <b>modal verb + have + past participle</b>.\n\n"
                "Key forms:\n"
                "• <b>must have done</b> — strong deduction (certainty)\n"
                "• <b>can't / couldn't have done</b> — logical impossibility\n"
                "• <b>might / may / could have done</b> — past possibility (uncertain)\n"
                "• <b>should / ought to have done</b> — past obligation not fulfilled; criticism\n"
                "• <b>needn't have done</b> — the action was done but was unnecessary\n"
                "• <b>could have done</b> — unrealised past ability or opportunity\n"
                "• <b>would have done</b> — past willingness or third-conditional result"
            ),
            "when_to_use": (
                "<b>must have:</b> You are almost certain about a past event based on evidence. "
                "'She must have worked all night — the whole report is finished.'\n\n"
                "<b>can't/couldn't have:</b> You are almost certain something did NOT happen. "
                "'He can't have stolen it — he was with me the whole time.'\n\n"
                "<b>might/may/could have:</b> You are uncertain about a past event. "
                "'She might have taken the wrong bus.'\n\n"
                "<b>should have:</b> You are criticising or expressing regret about something that "
                "did not happen but should have. 'You should have called me — I was worried.'\n\n"
                "<b>shouldn't have:</b> Criticism or regret about something that happened but "
                "shouldn't have. 'You shouldn't have told her — it was a secret.'\n\n"
                "<b>needn't have:</b> Something was done but was not necessary. "
                "'You needn't have bought flowers — we already had some.'\n\n"
                "<b>could have:</b> An ability or opportunity existed in the past but was not "
                "used. 'I could have become a doctor, but I chose engineering.'"
            ),
            "common_mistakes": (
                "1. Confusing <b>'must have'</b> (deduction) with <b>'had to'</b> (past "
                "obligation):\n"
                "✗ 'I must have finished by 5 — the boss insisted.' → "
                "✓ 'I <i>had to</i> finish by 5.'\n\n"
                "2. Confusing <b>'needn't have done'</b> (did it, but unnecessarily) with "
                "<b>'didn't need to do'</b> (either didn't do it, or we don't know):\n"
                "• 'I needn't have rushed.' → I rushed but it wasn't necessary.\n"
                "• 'I didn't need to rush.' → ambiguous: maybe I rushed, maybe I didn't.\n\n"
                "3. Using <b>'can have'</b> for past deduction — this is rarely correct in "
                "positive statements. Use 'could have' or 'may have' instead.\n\n"
                "4. Incorrect word order in negative forms: "
                "✗ 'She should not have been told it.' is passive, not the same as "
                "'She shouldn't have told it.'"
            ),
            "examples": [
                "She must have worked all night — the entire report is finished.",
                "He can't have heard the alarm; he's still asleep.",
                "They might have taken a different route to avoid the traffic.",
                "You should have told me you were coming — I'd have prepared dinner.",
                "She needn't have rushed; the meeting was cancelled an hour ago.",
                "I could have become a professional musician, but I chose a different career.",
                "He may have misunderstood the instructions — let's explain again.",
                "They would have won the tournament if their best player hadn't been injured.",
            ],
        },
        "exercises": [
            {
                "question": "She ___ the exam — she studied for weeks and looked very confident.",
                "options": ["should pass", "must have passed", "could pass", "might be passing"],
                "correct": 1,
                "hint": "Strong logical deduction about a past event → 'must have + past participle'.",
            },
            {
                "question": "He ___ the window — he was with me all evening.",
                "options": [
                    "must have broken",
                    "can't have broken",
                    "should have broken",
                    "would have broken",
                ],
                "correct": 1,
                "hint": "Past impossibility based on evidence → 'can't have + past participle'.",
            },
            {
                "question": "I'm not sure where she is. She ___ gone to the library.",
                "options": ["must have", "can't have", "might have", "needn't have"],
                "correct": 2,
                "hint": "Uncertainty about a past event → 'might/may/could have'.",
            },
            {
                "question": "You ___ called me — I was worried sick! (expressing criticism)",
                "options": ["should have", "must have", "can't have", "needn't have"],
                "correct": 0,
                "hint": "'Should have + past participle' criticises something that didn't happen but should have.",
            },
            {
                "question": "She ___ bought so much food — there were only three guests. (action done, but unnecessary)",
                "options": ["shouldn't have", "needn't have", "mustn't have", "couldn't have"],
                "correct": 1,
                "hint": "'Needn't have + past participle' = the action was done but was not necessary.",
            },
            {
                "question": "What is the key difference? A: 'You needn't have cooked.' B: 'You didn't need to cook.'",
                "options": [
                    "No difference — both mean the same thing.",
                    "A means cooking was done but was unnecessary; B is ambiguous (may or may not have cooked).",
                    "A means you didn't cook; B means it was unnecessary.",
                    "A is past tense; B is present tense.",
                ],
                "correct": 1,
                "hint": "'Needn't have done' always implies the action WAS performed. 'Didn't need to do' leaves it open.",
            },
            {
                "question": "She ___ have been the one who called — I recognised her voice immediately.",
                "options": ["could", "must", "might", "needn't"],
                "correct": 1,
                "hint": "Certainty based on strong evidence → 'must have'.",
            },
            {
                "question": "I ___ been a pilot, but I failed the medical test. (unrealised opportunity)",
                "options": ["must have", "could have", "should have", "needn't have"],
                "correct": 1,
                "hint": "'Could have + past participle' expresses an unrealised past ability or opportunity.",
            },
            {
                "question": "Identify the error: 'He must have to work overtime yesterday — the boss demanded it.'",
                "options": [
                    "'must have to work' should be 'had to work'",
                    "'must have to work' should be 'must have worked'",
                    "The sentence is correct.",
                    "'demanded' should be 'had demanded'",
                ],
                "correct": 0,
                "hint": "Past obligation uses 'had to'. 'Must have + past participle' is for deduction, not obligation.",
            },
            {
                "question": "They ___ the wrong address — nobody answered the door.",
                "options": [
                    "must have had",
                    "should have had",
                    "needn't have had",
                    "can't have had",
                ],
                "correct": 0,
                "hint": "Evidence (nobody answered) makes the deduction certain → 'must have had'.",
            },
            {
                "question": "You ___ told her the secret — now everyone knows! (regret about something done)",
                "options": ["shouldn't have", "needn't have", "mustn't have", "can't have"],
                "correct": 0,
                "hint": "'Shouldn't have + past participle' criticises a past action that did happen.",
            },
            {
                "question": "I ___ stayed at home — I missed the greatest concert of the year! (regret)",
                "options": ["should have", "shouldn't have", "must have", "can't have"],
                "correct": 1,
                "hint": "'Shouldn't have + past participle' = I regret doing it (I did stay home).",
            },
            {
                "question": "What does 'She can't have received my message — she would have replied immediately' mean?",
                "options": [
                    "It is certain she received the message.",
                    "It is certain she did NOT receive the message.",
                    "It is possible she received the message.",
                    "It was necessary for her to receive the message.",
                ],
                "correct": 1,
                "hint": "'Can't have + past participle' = logical certainty that something did NOT happen.",
            },
            {
                "question": "The keys ___ fallen out of your pocket — I can see a hole in it.",
                "options": ["might have", "should have", "must have", "needn't have"],
                "correct": 2,
                "hint": "Physical evidence (the hole) makes the deduction near-certain → 'must have'.",
            },
            {
                "question": "She ___ been studying all night — her eyes are red and she looks exhausted.",
                "options": ["can't have", "needn't have", "must have", "couldn't have"],
                "correct": 2,
                "hint": "Visual evidence supports a strong deduction → 'must have'.",
            },
            {
                "question": "You ___ waited so long — you could have called and I'd have let you in straight away.",
                "options": ["should have", "needn't have", "must have", "can't have"],
                "correct": 1,
                "hint": "The waiting was done but was unnecessary (a better option was available) → 'needn't have'.",
            },
            {
                "question": "He ___ seen her at the party — he left before she arrived.",
                "options": ["must have", "should have", "couldn't have", "might have"],
                "correct": 2,
                "hint": "Past impossibility (he left before she arrived) → 'couldn't have' or 'can't have'.",
            },
            {
                "question": "I'm not sure who ate the cake — the children ___ eaten it, but it could have been the dog too.",
                "options": ["must have", "can't have", "might have", "needn't have"],
                "correct": 2,
                "hint": "Uncertainty with multiple possible explanations → 'might have + past participle'.",
            },
            {
                "question": "She speaks five languages perfectly — she ___ lived abroad for many years.",
                "options": ["can't have", "must have", "needn't have", "shouldn't have"],
                "correct": 1,
                "hint": "Strong evidence (speaking 5 languages perfectly) justifies a confident deduction → 'must have'.",
            },
            {
                "question": "Choose the grammatically CORRECT sentence.",
                "options": [
                    "You should have not told her.",
                    "You shouldn't have told her.",
                    "You should not have been told her.",
                    "You shouldn't told her.",
                ],
                "correct": 1,
                "hint": "Negative modal perfect: 'shouldn't have + past participle'. The negation contracts with the modal, before 'have'.",
            },
            {
                "question": "The concert ___ been cancelled — the tickets are still on sale.",
                "options": ["must have", "can't have", "should have", "could have"],
                "correct": 1,
                "hint": "Evidence (tickets still on sale) suggests it is impossible that it was cancelled → 'can't have'.",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────
    # 3. Inversion with Negative Adverbials
    # ──────────────────────────────────────────────────────────────
    {
        "title": "Inversion with Negative Adverbials",
        "level": "B2",
        "order_num": 3,
        "explanation": {
            "rule": (
                "Inversion means placing the auxiliary verb <b>before</b> the subject. In normal "
                "sentences: Subject + Auxiliary + Main Verb. With inversion: "
                "Adverbial + Auxiliary + Subject + Main Verb.\n\n"
                "<b>Common negative adverbials that trigger inversion:</b>\n"
                "Never, Rarely, Seldom, Hardly (…when), Scarcely (…when), "
                "No sooner (…than), Not only (…but also), Not until, "
                "Under no circumstances, Little (= not at all), Only + time phrase/clause.\n\n"
                "<b>Structure with 'do/does/did':</b> When there is no other auxiliary, "
                "insert 'do/does/did': 'Rarely <i>does</i> she complain.'\n"
                "<b>Structure with modal or perfect:</b> Place the modal/have before the subject: "
                "'Never <i>have I</i> seen such dedication.' / 'Under no circumstances <i>should you</i> sign.'"
            ),
            "when_to_use": (
                "Inversion with negative adverbials is primarily used in <b>formal written "
                "English</b>: academic writing, speeches, formal letters, and literary prose. "
                "It adds emphasis and a sophisticated tone.\n\n"
                "It is relatively rare in everyday spoken English, but understanding it is "
                "essential for reading formal texts and for producing high-level writing at B2+.\n\n"
                "Only negative or restrictive adverbials trigger this inversion. "
                "Positive adverbials like 'always', 'often', and 'usually' do <b>not</b> "
                "cause inversion."
            ),
            "common_mistakes": (
                "1. Forgetting to invert: "
                "✗ 'Rarely I have seen such dedication.' → "
                "✓ 'Rarely <i>have I</i> seen such dedication.'\n\n"
                "2. Mixing up 'No sooner…<b>than</b>' and 'Hardly/Scarcely…<b>when</b>':\n"
                "• 'No sooner had she arrived <i>than</i> it started raining.'\n"
                "• 'Hardly had she arrived <i>when</i> it started raining.'\n\n"
                "3. Using inversion after positive adverbs: "
                "✗ 'Always does she arrive on time.' → "
                "✓ 'She always arrives on time.'\n\n"
                "4. Wrong tense — 'Hardly/Scarcely/No sooner' take the <b>past perfect</b> "
                "(past narrative context): 'Hardly <i>had</i> she sat down <i>when</i> the phone rang.'"
            ),
            "examples": [
                "Never have I seen such a spectacular sunset.",
                "Rarely does she complain, despite the very difficult working conditions.",
                "Not only did he arrive late, but he also forgot all the documents.",
                "Hardly had she walked through the door when the phone rang.",
                "No sooner had the concert started than it began to rain heavily.",
                "Under no circumstances should you sign the contract without reading it carefully.",
                "Not until she spoke did I recognise her voice.",
                "Little did he know that his life was about to change forever.",
            ],
        },
        "exercises": [
            {
                "question": "Rarely ___ such poor customer service in my life.",
                "options": [
                    "I have experienced",
                    "have I experienced",
                    "I experienced",
                    "did I experience",
                ],
                "correct": 1,
                "hint": "After 'Rarely', invert subject and auxiliary: 'Rarely have I...' (present perfect context).",
            },
            {
                "question": "Not only ___ late, but he also forgot his wallet.",
                "options": ["he arrived", "did he arrive", "he did arrive", "arrived he"],
                "correct": 1,
                "hint": "After 'Not only', insert 'did' and invert: 'Not only did he arrive...'",
            },
            {
                "question": "Hardly ___ the train when it started raining.",
                "options": ["I had left", "had I left", "I left", "I have left"],
                "correct": 1,
                "hint": "'Hardly' triggers inversion with past perfect: 'Hardly had I left...'",
            },
            {
                "question": "No sooner ___ the news than she burst into tears.",
                "options": ["she had heard", "had she heard", "she heard", "did she hear"],
                "correct": 1,
                "hint": "'No sooner' requires past perfect with inversion: 'No sooner had she heard...'",
            },
            {
                "question": "Under no circumstances ___ the emergency exit during normal operation.",
                "options": ["you should use", "should you use", "you use", "use you"],
                "correct": 1,
                "hint": "'Under no circumstances' triggers modal inversion: 'should you use'.",
            },
            {
                "question": "Which sentence is INCORRECT?",
                "options": [
                    "Never have I eaten such delicious food.",
                    "Seldom does he make mistakes.",
                    "Always does she arrive on time.",
                    "Rarely had she felt so proud.",
                ],
                "correct": 2,
                "hint": "'Always' is a positive adverb — it does NOT trigger inversion.",
            },
            {
                "question": "Little ___ that the decision would cost him his career.",
                "options": ["he knew", "did he know", "he did know", "had he known"],
                "correct": 1,
                "hint": "'Little' (= not at all) at the start of a clause triggers inversion: 'Little did he know...'",
            },
            {
                "question": "Not until she spoke ___ her voice.",
                "options": [
                    "I recognised",
                    "did I recognise",
                    "I did recognise",
                    "have I recognised",
                ],
                "correct": 1,
                "hint": "'Not until + clause' is followed by inversion in the main clause: 'did I recognise'.",
            },
            {
                "question": "Rewrite formally: 'She had barely sat down when the alarm went off.' Choose the correct version.",
                "options": [
                    "Barely she had sat down when the alarm went off.",
                    "Barely had she sat down when the alarm went off.",
                    "Barely she sat down than the alarm went off.",
                    "Barely did she sit down when the alarm went off.",
                ],
                "correct": 1,
                "hint": "'Barely' (like Hardly/Scarcely) triggers past perfect inversion: 'Barely had she sat down when...'",
            },
            {
                "question": "'No sooner had the door opened ___ the cat ran out.' Which word completes this correctly?",
                "options": ["when", "that", "than", "then"],
                "correct": 2,
                "hint": "'No sooner...than' is the fixed paired conjunction. ('Hardly/Scarcely...when')",
            },
            {
                "question": "Which sentence uses inversion CORRECTLY?",
                "options": [
                    "Seldom I have enjoyed a meal so much.",
                    "Seldom have I enjoyed a meal so much.",
                    "Seldom I enjoyed a meal so much.",
                    "Seldom enjoyed I a meal so much.",
                ],
                "correct": 1,
                "hint": "Auxiliary 'have' must come before the subject 'I': 'Seldom have I enjoyed...'",
            },
            {
                "question": "Not only ___ three foreign languages, but she is also an accomplished musician.",
                "options": ["she speaks", "does she speak", "she does speak", "speaks she"],
                "correct": 1,
                "hint": "No other auxiliary present → insert 'does': 'Not only does she speak...'",
            },
            {
                "question": "Scarcely ___ when the second problem arose.",
                "options": [
                    "we solved the first problem",
                    "had we solved the first problem",
                    "we had solved the first problem",
                    "did we solve the first problem",
                ],
                "correct": 1,
                "hint": "'Scarcely' (like Hardly) triggers past perfect inversion: 'Scarcely had we solved...'",
            },
            {
                "question": "What is the meaning of 'Never before has technology advanced so rapidly'?",
                "options": [
                    "Technology has never advanced.",
                    "Technology advanced rapidly in the past but not now.",
                    "At no point in history has technology moved as fast as it does today.",
                    "Technology will not advance any further.",
                ],
                "correct": 2,
                "hint": "'Never before' + inversion emphasises that this is an unprecedented situation.",
            },
            {
                "question": "Only by ___ every day can you hope to make real progress.",
                "options": ["practise", "practising", "practised", "to practise"],
                "correct": 1,
                "hint": "'Only by + gerund (-ing form)' + inversion in the main clause.",
            },
            {
                "question": "Identify the TWO errors: 'Hardly did I arrive than the problems started.'",
                "options": [
                    "'did I arrive' should be 'had I arrived' and 'than' should be 'when'",
                    "Only 'than' should be 'when' — the rest is correct.",
                    "Only 'did I arrive' should be 'had I arrived' — the rest is correct.",
                    "The sentence is correct.",
                ],
                "correct": 0,
                "hint": "'Hardly' needs past perfect + inversion ('Hardly had I arrived') and the conjunction is 'when', not 'than'.",
            },
            {
                "question": "Which register is inversion with negative adverbials MOST appropriate for?",
                "options": [
                    "Casual text messages to a friend",
                    "Formal speeches and academic writing",
                    "Quick notes left on the fridge",
                    "Everyday spoken conversation",
                ],
                "correct": 1,
                "hint": "Negative adverbial inversion is a formal/literary device, typical of speeches, essays, and literary prose.",
            },
            {
                "question": "Not once ___ to apologise for what he had done.",
                "options": ["he offered", "did he offer", "offered he", "he did offer"],
                "correct": 1,
                "hint": "After 'Not once', insert 'did' and invert: 'Not once did he offer...'",
            },
            {
                "question": "Rarely ___ so moved by a piece of music.",
                "options": ["I have been", "have I been", "was I", "I was"],
                "correct": 1,
                "hint": "'Rarely' + present perfect inversion: 'Rarely have I been...'",
            },
            {
                "question": "Which is the correct formal inversion of 'I had barely finished speaking when the applause began'?",
                "options": [
                    "Barely I had finished speaking when the applause began.",
                    "Barely had I finished speaking when the applause began.",
                    "Barely had finished I speaking when the applause began.",
                    "Barely did I finish speaking when the applause began.",
                ],
                "correct": 1,
                "hint": "'Barely had I + past participle + when...' — the auxiliary 'had' moves before the subject.",
            },
            {
                "question": "Only after ___ the results did the team understand the full impact.",
                "options": ["receiving", "to receive", "receive", "received"],
                "correct": 0,
                "hint": "'Only after + gerund (-ing form)' triggers inversion in the main clause.",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────
    # 4. Cleft Sentences
    # ──────────────────────────────────────────────────────────────
    {
        "title": "Cleft Sentences",
        "level": "B2",
        "order_num": 4,
        "explanation": {
            "rule": (
                "A <b>cleft sentence</b> splits a simple sentence into two clauses to emphasise "
                "one element. There are two main types:\n\n"
                "<b>It-cleft:</b> <i>It + be + emphasised element + relative clause</i>\n"
                "• 'John broke the window.' → 'It was <b>John</b> who broke the window.' "
                "(emphasises the person)\n"
                "• 'It was <b>last Tuesday</b> that we met.' (emphasises the time)\n\n"
                "<b>Wh-cleft (pseudo-cleft):</b> <i>What/The thing + clause + be + emphasised element</i>\n"
                "• 'I need more time.' → 'What I need is <b>more time</b>.'\n"
                "• 'What surprised me was <b>his reaction</b>.'\n\n"
                "<b>Other cleft structures:</b>\n"
                "• 'The reason (why) I came is…'\n"
                "• 'The place where I met her was…'\n"
                "• 'All I want is a little peace and quiet.' (restrictive what-cleft with 'all')"
            ),
            "when_to_use": (
                "Cleft sentences are used to place focus and emphasis on a specific piece of "
                "information — often to contrast it with what the listener might assume, or to "
                "correct a misunderstanding.\n\n"
                "<b>It-clefts</b> are more common in spoken English and typically answer an "
                "implicit question about who, what, where, or when.\n\n"
                "<b>Wh-clefts</b> are slightly more formal and are used to introduce a topic "
                "smoothly or to focus on new information. They are very common at the "
                "beginning of formal spoken presentations: 'What we need to consider is…'\n\n"
                "<b>'All'–clefts</b> suggest that something is the only thing needed or done: "
                "'All she did was smile.' (= she only smiled; nothing else)"
            ),
            "common_mistakes": (
                "1. Wrong relative pronoun after it-cleft: use <b>who</b> for people, "
                "<b>which/that</b> for things, and <b>where/when/why</b> for place/time/reason:\n"
                "✗ 'It was John <i>that</i> called.' → ✓ 'It was John <i>who</i> called.'\n\n"
                "2. Wrong verb form after 'what': the main verb after the wh-word must agree "
                "in tense/number with the complement:\n"
                "✗ 'What I want are more options.' → ✓ 'What I want <i>is</i> more options.'\n\n"
                "3. Confusing 'What' with 'That': "
                "✗ 'That I need is help.' → ✓ 'What I need is help.'\n\n"
                "4. Omitting 'it' in it-clefts or confusing the word order: "
                "✗ 'Was John who broke the window.' → ✓ 'It was John who broke the window.'"
            ),
            "examples": [
                "It was the prime minister who announced the new policy.",
                "It was in Paris that they first met, not in London.",
                "What I need most right now is a good night's sleep.",
                "What surprised everyone was the speed of the recovery.",
                "The reason why she resigned was the lack of support from management.",
                "All I'm asking for is a few minutes of your time.",
                "It was only after the meeting that we realised the full implications.",
                "What the company needs is a complete overhaul of its marketing strategy.",
            ],
        },
        "exercises": [
            {
                "question": "Rewrite with an it-cleft to emphasise 'Tom': 'Tom broke the vase.' Choose the correct version.",
                "options": [
                    "It is Tom that broke the vase.",
                    "It was Tom who broke the vase.",
                    "It was Tom which broke the vase.",
                    "It is Tom who broke the vase.",
                ],
                "correct": 1,
                "hint": "It-cleft for a person in the past: 'It was + person + who + past verb'.",
            },
            {
                "question": "___ I need right now is a holiday.",
                "options": ["That", "Which", "What", "It"],
                "correct": 2,
                "hint": "Wh-cleft (pseudo-cleft) begins with 'What' to emphasise what follows: 'What I need is...'",
            },
            {
                "question": "It was ___ that she finally told the truth.",
                "options": [
                    "when under pressure",
                    "under pressure when",
                    "under pressure",
                    "then under pressure",
                ],
                "correct": 2,
                "hint": "It-cleft emphasises the circumstance: 'It was under pressure that she told the truth.'",
            },
            {
                "question": "What ___ is the lack of communication between departments.",
                "options": ["worries me", "worries me is", "worrying me", "is worrying me"],
                "correct": 0,
                "hint": "Wh-cleft structure: 'What + subject + verb + be + emphasised element.' The verb 'worries' fills the clause.",
            },
            {
                "question": "It was ___ that I realised how serious the problem was.",
                "options": ["only then", "then only", "only so", "just then"],
                "correct": 0,
                "hint": "'It was only then that...' is a fixed it-cleft emphasising the time.",
            },
            {
                "question": "Choose the correct it-cleft to emphasise 'London' in: 'We first met in London.'",
                "options": [
                    "It was London where we first met.",
                    "It was in London that we first met.",
                    "It was London that we first met.",
                    "It was London which we first met in.",
                ],
                "correct": 1,
                "hint": "For place, use 'It was in + place + that...'. The preposition stays before the place.",
            },
            {
                "question": "What surprised the committee ___ the speed of the proposal.",
                "options": ["was", "were", "is", "had been"],
                "correct": 0,
                "hint": "Wh-cleft: 'What + clause' takes a singular verb 'was' when the complement is singular.",
            },
            {
                "question": "All ___ is a little help.",
                "options": ["I ask", "I am asking", "what I ask", "I asking"],
                "correct": 0,
                "hint": "'All I ask/need/want is...' is a restrictive cleft meaning 'the only thing I ask is...'",
            },
            {
                "question": "Identify the ERROR: 'It was the manager which made the decision.'",
                "options": [
                    "'which' should be 'who' — use 'who' for people in it-clefts.",
                    "'was' should be 'is'.",
                    "The sentence is correct.",
                    "'It' should be omitted.",
                ],
                "correct": 0,
                "hint": "Use 'who' for people in it-clefts, not 'which'.",
            },
            {
                "question": "Which sentence CORRECTLY emphasises the reason?",
                "options": [
                    "It was because of the rain that the match was cancelled.",
                    "It was the rain which the match was cancelled.",
                    "What the match was cancelled was the rain.",
                    "Because the rain, the match was cancelled.",
                ],
                "correct": 0,
                "hint": "'It was because of... that...' is a correct it-cleft emphasising the reason.",
            },
            {
                "question": "What we ___ is a complete overhaul of the system.",
                "options": ["needs", "needing", "need", "are needing"],
                "correct": 2,
                "hint": "In a wh-cleft, the verb inside the 'what' clause agrees with its subject: 'What we need is...'",
            },
            {
                "question": "It was ___ that the mistake was discovered.",
                "options": ["by accident", "accidentally that", "by an accident", "accidental"],
                "correct": 0,
                "hint": "'It was by accident that...' — it-cleft emphasising how (by accident).",
            },
            {
                "question": "What does 'All she did was smile' mean?",
                "options": [
                    "She smiled and did other things too.",
                    "She smiled but nothing else.",
                    "She did not smile.",
                    "She was told to smile.",
                ],
                "correct": 1,
                "hint": "'All + clause + be + infinitive' means 'the only thing she did was...'",
            },
            {
                "question": "Choose the correct transformation: 'I only need five minutes.' → cleft form",
                "options": [
                    "What I need is only five minutes.",
                    "It is only five minutes what I need.",
                    "All I need are five minutes.",
                    "It was five minutes that I only need.",
                ],
                "correct": 0,
                "hint": "'What I need is only five minutes.' = wh-cleft emphasising the small amount needed.",
            },
            {
                "question": "The reason ___ I was late was the traffic.",
                "options": ["that", "why", "which", "for"],
                "correct": 1,
                "hint": "'The reason why...' is the standard cleft for explaining causes.",
            },
            {
                "question": "It was ___ who first proposed the idea.",
                "options": ["her", "she", "hers", "herself"],
                "correct": 1,
                "hint": "After 'It was', the pronoun is the subject complement — formally 'she', though 'her' is heard informally.",
            },
            {
                "question": "What really ___ me was his complete lack of remorse.",
                "options": ["shocked", "shocking", "was shocked", "did shock"],
                "correct": 0,
                "hint": "Wh-cleft: 'What + subject + past tense verb + be + complement.' 'What really shocked me was...'",
            },
            {
                "question": "It was not ___ but in Vienna that Mozart was born.",
                "options": ["Salzburg", "in Salzburg", "at Salzburg", "from Salzburg"],
                "correct": 1,
                "hint": "Consistent with the following 'in Vienna': 'not in Salzburg but in Vienna'.",
            },
            {
                "question": "Which sentence uses a cleft to emphasise the time?",
                "options": [
                    "What happened then was a surprise.",
                    "It was on Monday that they announced the results.",
                    "The results were announced on Monday.",
                    "They announced the results, on Monday.",
                ],
                "correct": 1,
                "hint": "'It was + time phrase + that...' is an it-cleft focusing on when.",
            },
            {
                "question": "What I ___ most about living abroad is the food.",
                "options": ["miss", "missed", "am missing", "missing"],
                "correct": 0,
                "hint": "Wh-cleft: present tense inside the 'what' clause for a general/current statement: 'What I miss most is...'",
            },
            {
                "question": "Identify the INCORRECT cleft sentence.",
                "options": [
                    "It was the noise that woke me up.",
                    "What I enjoy is reading.",
                    "That I need is more practice.",
                    "It was she who called first.",
                ],
                "correct": 2,
                "hint": "Wh-clefts begin with 'What', not 'That'. 'That I need is...' is not a correct wh-cleft.",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────
    # 5. Advanced Passive – Reporting Verbs
    # ──────────────────────────────────────────────────────────────
    {
        "title": "Advanced Passive – Reporting Verbs",
        "level": "B2",
        "order_num": 5,
        "explanation": {
            "rule": (
                "Reporting verbs (say, believe, think, know, expect, report, claim, allege, "
                "consider, understand, find) can be used in two passive patterns:\n\n"
                "<b>Pattern 1 — Impersonal:</b> "
                "<i>It + passive reporting verb + that-clause</i>\n"
                "'It is said that he owns three mansions.'\n"
                "'It was reported that the economy had grown.'\n\n"
                "<b>Pattern 2 — Personal:</b> "
                "<i>Subject + passive reporting verb + to-infinitive</i>\n"
                "• to-infinitive (same time or future): 'He is said <b>to own</b> three mansions.'\n"
                "• perfect infinitive (earlier time): 'He is believed <b>to have left</b> the country.'\n"
                "• passive infinitive: 'The drug is thought <b>to be effective</b>.'\n\n"
                "The perfect infinitive (<i>to have + past participle</i>) is used when the "
                "reported event happened <b>before</b> the reporting verb."
            ),
            "when_to_use": (
                "These structures are very common in <b>formal and journalistic writing</b> — "
                "news reports, academic papers, and official documents — when the source of "
                "information is unspecified or when writers want to avoid direct attribution.\n\n"
                "They allow the writer to present information as general knowledge or rumour "
                "without committing to its truth:\n"
                "'The company <i>is alleged to have</i> concealed the data.' "
                "(We are not confirming it — just reporting what is alleged.)\n\n"
                "Use the <b>impersonal 'it' pattern</b> when the reported fact is more important "
                "than the subject. Use the <b>personal pattern</b> when the subject of the "
                "reported action is the topic of discussion."
            ),
            "common_mistakes": (
                "1. Using a simple infinitive when the reported event is in the past:\n"
                "✗ 'He is believed to leave last night.' → "
                "✓ 'He is believed <i>to have left</i> last night.'\n\n"
                "2. Using 'It is said' with a to-infinitive:\n"
                "✗ 'It is said him to be guilty.' → "
                "✓ 'It is said that he is guilty.' / 'He is said to be guilty.'\n\n"
                "3. Forgetting that the tense of the reporting verb can shift for past reporting:\n"
                "'The suspect <i>was</i> said to be dangerous.' (past reporting)\n"
                "'The suspect <i>is</i> said to be dangerous.' (current reporting)\n\n"
                "4. Confusing active and passive: "
                "'Scientists believe X.' (active) vs 'X is believed to be…' (passive, "
                "removing the agent 'scientists')."
            ),
            "examples": [
                "It is believed that the temple dates back to the second century.",
                "The CEO is reported to have resigned amid the scandal.",
                "It was claimed that the new treatment had no side effects.",
                "The company is alleged to have dumped waste illegally.",
                "It is expected that unemployment will fall next year.",
                "The missing hiker is thought to be somewhere in the northern mountains.",
                "It was understood that both sides had agreed to the terms.",
                "The drug is considered to be one of the most effective available.",
            ],
        },
        "exercises": [
            {
                "question": "Rewrite: 'People say that he is very wealthy.' → Personal passive pattern",
                "options": [
                    "It is said that he is very wealthy.",
                    "He is said to be very wealthy.",
                    "He is said to being very wealthy.",
                    "He said to be very wealthy.",
                ],
                "correct": 1,
                "hint": "Personal passive: subject + passive reporting verb + to-infinitive: 'He is said to be...'",
            },
            {
                "question": "The suspect ___ to have fled the country before the arrest.",
                "options": ["is believed", "believes", "is believing", "was believing"],
                "correct": 0,
                "hint": "Passive reporting verb in the personal pattern: 'is believed to have + past participle'.",
            },
            {
                "question": "___ that the new policy will come into effect next month.",
                "options": [
                    "It is expected",
                    "There is expected",
                    "It expects",
                    "It has been expected",
                ],
                "correct": 0,
                "hint": "Impersonal pattern: 'It is expected that + clause'.",
            },
            {
                "question": "Identify the ERROR: 'It is said him to be the best player in the league.'",
                "options": [
                    "Change 'It is said him to be' to 'He is said to be'.",
                    "Change 'to be' to 'to have been'.",
                    "The sentence is correct.",
                    "Add 'that' after 'said'.",
                ],
                "correct": 0,
                "hint": "'It is said' must be followed by a that-clause. The personal pattern is 'He is said to be...'",
            },
            {
                "question": "The ancient ruins ___ to date back over 3,000 years.",
                "options": ["are considered", "consider", "are considering", "were considering"],
                "correct": 0,
                "hint": "Passive reporting verb: 'are considered to + infinitive'.",
            },
            {
                "question": "It ___ that the two leaders would meet in Geneva.",
                "options": [
                    "was reported",
                    "has reported",
                    "reported",
                    "is reporting",
                ],
                "correct": 0,
                "hint": "Impersonal passive pattern in the past: 'It was reported that...'",
            },
            {
                "question": "The company is alleged ___ millions in tax.",
                "options": ["to evade", "to have evaded", "that it evaded", "having evaded"],
                "correct": 1,
                "hint": "The evasion happened before the allegation is reported → use perfect infinitive: 'to have evaded'.",
            },
            {
                "question": "What is the correct transformation of 'Scientists believe the drug cures the disease'?",
                "options": [
                    "The drug is believed to cure the disease.",
                    "The drug is believed to have cured the disease.",
                    "It is believed the drug to cure the disease.",
                    "The drug believes to cure the disease.",
                ],
                "correct": 0,
                "hint": "The belief is current and simultaneous → simple infinitive: 'is believed to cure'.",
            },
            {
                "question": "The missing files ___ to have been destroyed deliberately.",
                "options": ["are thought", "think", "are thinking", "thought"],
                "correct": 0,
                "hint": "Passive reporting verb: 'are thought to have been + past participle' (passive perfect infinitive).",
            },
            {
                "question": "It is known ___ the negotiations broke down over financial terms.",
                "options": ["that", "to", "how", "for"],
                "correct": 0,
                "hint": "Impersonal pattern: 'It is known that + clause'.",
            },
            {
                "question": "Which sentence means the same as 'People expect that house prices will rise'?",
                "options": [
                    "House prices are expected to rise.",
                    "House prices are expected to have risen.",
                    "House prices expect to rise.",
                    "It is expected house prices rising.",
                ],
                "correct": 0,
                "hint": "Future event at the time of reporting → simple infinitive: 'are expected to rise'.",
            },
            {
                "question": "The diplomat ___ to have accepted a bribe.",
                "options": ["is alleged", "alleges", "was alleging", "has alleged"],
                "correct": 0,
                "hint": "Passive personal pattern with a past event → 'is alleged to have + past participle'.",
            },
            {
                "question": "When is the perfect infinitive ('to have done') used in this pattern?",
                "options": [
                    "When the reported event happens at the same time as the reporting.",
                    "When the reported event happened before the time of reporting.",
                    "When the reported event will happen in the future.",
                    "When the source of the information is known.",
                ],
                "correct": 1,
                "hint": "Perfect infinitive = earlier time: 'He is believed to have left' (he left before we are speaking now).",
            },
            {
                "question": "The prime minister ___ to be considering her resignation.",
                "options": ["is understood", "understands", "is understanding", "has understood"],
                "correct": 0,
                "hint": "Passive reporting verb: 'is understood to be + -ing form' (ongoing situation).",
            },
            {
                "question": "It ___ that the economy had grown by 2% the previous year.",
                "options": ["was claimed", "claimed", "is claiming", "was claiming"],
                "correct": 0,
                "hint": "Impersonal passive in the past: 'It was claimed that...'",
            },
            {
                "question": "The new treatment ___ to be highly effective with minimal side effects.",
                "options": ["is found", "finds", "is finding", "was found"],
                "correct": 0,
                "hint": "Passive reporting verb for a current/ongoing assessment: 'is found to be...'",
            },
            {
                "question": "Which sentence is MOST natural in a formal news report?",
                "options": [
                    "Everyone says the president is ill.",
                    "The president is said to be ill.",
                    "People are saying the president is ill.",
                    "They say the president is ill.",
                ],
                "correct": 1,
                "hint": "The passive reporting verb pattern removes the unspecified 'people/everyone/they' and sounds formal.",
            },
            {
                "question": "The ruins ___ to have been built during the Roman period.",
                "options": [
                    "are believed",
                    "are believing",
                    "believe",
                    "was believed",
                ],
                "correct": 0,
                "hint": "Passive personal pattern with past event: 'are believed to have been + past participle'.",
            },
            {
                "question": "It is reported ___ the talks have broken down.",
                "options": ["that", "to", "by", "about"],
                "correct": 0,
                "hint": "'It is reported that + clause' — the impersonal passive always uses 'that' before the content clause.",
            },
            {
                "question": "The hacker ___ to have stolen data from millions of accounts.",
                "options": ["is claimed", "claims", "was claiming", "has claimed"],
                "correct": 0,
                "hint": "'Is claimed to have + past participle' = personal passive with a past action.",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────
    # 6. Reported Speech (Advanced)
    # ──────────────────────────────────────────────────────────────
    {
        "title": "Reported Speech (Advanced)",
        "level": "B2",
        "order_num": 6,
        "explanation": {
            "rule": (
                "<b>Tense backshift in reported speech:</b>\n"
                "• present simple → past simple\n"
                "• present continuous → past continuous\n"
                "• present perfect → past perfect\n"
                "• past simple → past perfect (or stays past simple if still relevant)\n"
                "• will → would | can → could | may → might | must → had to\n\n"
                "<b>Time/place expression changes:</b>\n"
                "now → then | today → that day | yesterday → the day before | "
                "tomorrow → the next day / the following day | here → there | "
                "this → that | these → those\n\n"
                "<b>Reporting verbs with structures:</b>\n"
                "• + that-clause: say, tell sb, claim, admit, deny, promise, warn\n"
                "• + to-infinitive: offer, refuse, agree, threaten, promise, remind sb\n"
                "• + -ing form: admit, deny, suggest, recommend, accuse sb of\n"
                "• + sb + to-infinitive: ask, tell, warn, advise, encourage, remind, order"
            ),
            "when_to_use": (
                "Reported (indirect) speech is used to convey what someone said without "
                "quoting their exact words. It is common in academic writing, journalism, "
                "storytelling, and conversation.\n\n"
                "<b>When NOT to backshift:</b> If the statement is still true or current, "
                "the tense can stay the same: 'She said the Earth orbits the Sun.' "
                "(universal truth — no backshift needed)\n\n"
                "<b>Reporting questions:</b> Use statement word order (not question word order) "
                "and do not use 'do/does/did':\n"
                "• 'Where do you live?' → He asked where I <i>lived</i>.\n"
                "• 'Are you coming?' → She asked if/whether I <i>was</i> coming.\n\n"
                "<b>Reporting imperatives:</b> Use 'told/asked/ordered + sb + to-infinitive':\n"
                "'Leave now!' → He told me to leave immediately."
            ),
            "common_mistakes": (
                "1. Not backshifting when required:\n"
                "✗ 'She said she <i>is</i> tired.' → ✓ 'She said she <i>was</i> tired.'\n\n"
                "2. Using question word order in indirect questions:\n"
                "✗ 'He asked where <i>did I live</i>.' → "
                "✓ 'He asked where <i>I lived</i>.'\n\n"
                "3. Using 'say' with a person object (instead of 'tell'):\n"
                "✗ 'She said me to wait.' → ✓ 'She told me to wait.'\n\n"
                "4. Wrong structure after reporting verbs:\n"
                "✗ 'He denied to steal it.' → ✓ 'He denied <i>stealing</i> it.'\n"
                "✗ 'She suggested to go.' → ✓ 'She suggested <i>going</i> / that we <i>go</i>.'"
            ),
            "examples": [
                "'I'm exhausted.' → She said she was exhausted.",
                "'We have already submitted the report.' → They said they had already submitted the report.",
                "'Will you help me?' → She asked if/whether I would help her.",
                "'Don't touch the equipment!' → The technician told us not to touch the equipment.",
                "'I didn't take the money.' → He denied taking the money.",
                "'You should see a doctor.' → She advised me to see a doctor.",
                "'I'll call you tomorrow.' → He promised he would call me the next day.",
                "'Why haven't you finished?' → She asked why I hadn't finished.",
            ],
        },
        "exercises": [
            {
                "question": "Report this: 'I am very tired.' She said ___.",
                "options": [
                    "she is very tired.",
                    "she was very tired.",
                    "she has been very tired.",
                    "she were very tired.",
                ],
                "correct": 1,
                "hint": "Present simple → past simple in reported speech.",
            },
            {
                "question": "Report this: 'We have already finished.' They said ___.",
                "options": [
                    "they have already finished.",
                    "they had already finished.",
                    "they already finished.",
                    "they were already finishing.",
                ],
                "correct": 1,
                "hint": "Present perfect → past perfect in reported speech.",
            },
            {
                "question": "Report this: 'Don't open that door!' He told us ___.",
                "options": [
                    "to not open that door.",
                    "not to open that door.",
                    "not opening that door.",
                    "don't open that door.",
                ],
                "correct": 1,
                "hint": "Reported imperative (negative): 'told us not to + infinitive'.",
            },
            {
                "question": "Report this question: 'Where do you work?' She asked me ___.",
                "options": [
                    "where do I work.",
                    "where I worked.",
                    "where did I work.",
                    "where I work.",
                ],
                "correct": 1,
                "hint": "Indirect question: statement word order (no 'do'), and backshift: 'where I worked'.",
            },
            {
                "question": "Report: 'Are you coming to the party?' He asked me ___.",
                "options": [
                    "am I coming to the party.",
                    "whether I was coming to the party.",
                    "if was I coming to the party.",
                    "that I was coming to the party.",
                ],
                "correct": 1,
                "hint": "Yes/no questions in indirect speech use 'if/whether' + statement word order.",
            },
            {
                "question": "She denied ___  the money from the till.",
                "options": ["to take", "taking", "that she takes", "have taken"],
                "correct": 1,
                "hint": "'Deny' is followed by a gerund (-ing): 'She denied taking...'",
            },
            {
                "question": "He suggested ___ to a specialist.",
                "options": ["to go", "going", "go", "that I go"],
                "correct": 3,
                "hint": "'Suggest' can be followed by 'that + subject + verb (subjunctive)' or a gerund ('going'). Of the options, 'that I go' is correct formal usage.",
            },
            {
                "question": "Identify the error: 'He said me that he would be late.'",
                "options": [
                    "'said me' should be 'told me'",
                    "'would be' should be 'will be'",
                    "The sentence is correct.",
                    "'that' should be omitted",
                ],
                "correct": 0,
                "hint": "'Say' does not take a person object directly. Use 'tell + person + that'.",
            },
            {
                "question": "Report: 'I'll email you tomorrow.' He promised ___.",
                "options": [
                    "to email me tomorrow.",
                    "he would email me the next day.",
                    "he will email me tomorrow.",
                    "emailing me the next day.",
                ],
                "correct": 1,
                "hint": "'will → would' and 'tomorrow → the next day' in reported speech.",
            },
            {
                "question": "She advised me ___  a doctor immediately.",
                "options": ["seeing", "to see", "see", "that I see"],
                "correct": 1,
                "hint": "'Advise + sb + to-infinitive': 'She advised me to see a doctor.'",
            },
            {
                "question": "Report: 'I didn't break the window.' He denied ___.",
                "options": [
                    "to break the window.",
                    "that he didn't break the window.",
                    "breaking the window.",
                    "that he broke the window.",
                ],
                "correct": 2,
                "hint": "'Deny' + gerund (without 'not'): 'He denied breaking the window.'",
            },
            {
                "question": "Report: 'Can you pass the salt?' She asked me ___.",
                "options": [
                    "can I pass the salt.",
                    "to pass the salt.",
                    "if I can pass the salt.",
                    "passing the salt.",
                ],
                "correct": 1,
                "hint": "A request ('Can you...?') is reported with 'asked me to + infinitive'.",
            },
            {
                "question": "Which reported speech sentence is CORRECT?",
                "options": [
                    "He told that the meeting was cancelled.",
                    "He said that the meeting was cancelled.",
                    "He said me the meeting was cancelled.",
                    "He told the meeting was cancelled.",
                ],
                "correct": 1,
                "hint": "'Say + that' (no person object). 'Tell + person + that'. 'Tell that' (without a person) is wrong.",
            },
            {
                "question": "Report: 'The Earth is round.' The teacher said ___. (scientific fact)",
                "options": [
                    "the Earth was round.",
                    "the Earth is round.",
                    "the Earth has been round.",
                    "Both A and B are acceptable.",
                ],
                "correct": 3,
                "hint": "Universal truths can keep the present tense OR backshift. Both are acceptable.",
            },
            {
                "question": "She warned us ___ in that area after dark.",
                "options": ["not walk", "not to walk", "to not walk", "against walking"],
                "correct": 1,
                "hint": "'Warn + sb + not to + infinitive': 'She warned us not to walk...'",
            },
            {
                "question": "Report: 'Why haven't you submitted the report?' The manager asked ___.",
                "options": [
                    "why hadn't I submitted the report.",
                    "why I hadn't submitted the report.",
                    "why didn't I submit the report.",
                    "why I didn't submit the report.",
                ],
                "correct": 1,
                "hint": "Indirect wh-question: statement word order + backshift. 'Why I hadn't submitted...'",
            },
            {
                "question": "He admitted ___ the information without permission.",
                "options": ["to share", "sharing", "share", "that sharing"],
                "correct": 1,
                "hint": "'Admit' + gerund: 'He admitted sharing...'",
            },
            {
                "question": "Report: 'We must leave by 6.' They said ___.",
                "options": [
                    "they must leave by 6.",
                    "they had to leave by 6.",
                    "they should leave by 6.",
                    "they were to leave by 6.",
                ],
                "correct": 1,
                "hint": "'must' → 'had to' in reported speech (past obligation).",
            },
            {
                "question": "She accused him of ___ the truth.",
                "options": ["not tell", "not telling", "to not tell", "not have told"],
                "correct": 1,
                "hint": "'Accuse sb of + gerund': 'She accused him of not telling the truth.'",
            },
            {
                "question": "Report: 'I may be a few minutes late.' He said he ___ a few minutes late.",
                "options": ["may be", "might be", "could be", "would be"],
                "correct": 1,
                "hint": "'may' → 'might' in reported speech.",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────
    # 7. Wish / If only
    # ──────────────────────────────────────────────────────────────
    {
        "title": "Wish / If only",
        "level": "B2",
        "order_num": 7,
        "explanation": {
            "rule": (
                "<b>Wish / If only</b> express wishes, regrets, and complaints about situations "
                "that are contrary to reality. The verb after 'wish/if only' is always in a "
                "past form, even when referring to the present.\n\n"
                "<b>1. Wish + past simple</b> (present/future wish):\n"
                "Express a desire for the present or future to be different. "
                "'I wish I <i>knew</i> the answer.' (I don't know — present regret)\n\n"
                "<b>2. Wish + past perfect</b> (past regret):\n"
                "Express regret about something that did or didn't happen in the past. "
                "'I wish I <i>had studied</i> more.' (I didn't — past regret)\n\n"
                "<b>3. Wish + would</b> (complaint / request for change):\n"
                "Express annoyance about a present habit or situation, or a desire for "
                "someone to do something (cannot use same subject as main clause). "
                "'I wish you <i>would stop</i> interrupting me.'\n\n"
                "<b>'If only'</b> follows the same grammar as 'wish' but is more emphatic and "
                "emotional. It is often used with an exclamation mark."
            ),
            "when_to_use": (
                "<b>Wish + past simple:</b> When you want the present situation to be different "
                "from reality. The tense is past but the meaning is present.\n"
                "Note: 'were' (not 'was') is used in formal English for all persons: "
                "'I wish I <i>were</i> taller.' (formal) / 'I wish I <i>was</i> taller.' (informal)\n\n"
                "<b>Wish + past perfect:</b> When you regret a past decision or event. "
                "You cannot change the past — you are expressing what you wish had been different.\n\n"
                "<b>Wish + would:</b> Only when the subject of 'wish' is different from the subject "
                "of 'would'. You cannot say ✗ 'I wish I would be...' for a change you want for "
                "yourself — instead use: 'I wish I <i>were</i> / 'I wish I <i>could</i>...' "
                "Use 'wish + would' for complaints about other people's behaviour or for "
                "situations outside your control."
            ),
            "common_mistakes": (
                "1. Using present tense after 'wish': "
                "✗ 'I wish I <i>know</i> the answer.' → "
                "✓ 'I wish I <i>knew</i> the answer.'\n\n"
                "2. Using 'would' with the same subject:\n"
                "✗ 'I wish I <i>would be</i> taller.' → "
                "✓ 'I wish I <i>were</i> taller.'\n\n"
                "3. Confusing past simple (present wish) with past perfect (past regret):\n"
                "• 'I wish I <i>had</i> a car.' (I don't have one now)\n"
                "• 'I wish I <i>had had</i> a car.' (I didn't have one in the past — "
                "describing a past period)\n\n"
                "4. Using 'if only' + 'would' for your own behaviour:\n"
                "✗ 'If only I <i>would stop</i> worrying.' → "
                "✓ 'If only I <i>could stop</i> worrying.'"
            ),
            "examples": [
                "I wish I spoke better French. (present wish — I don't speak it well)",
                "If only they hadn't sold the house — prices have tripled since then. (past regret)",
                "I wish you would turn the music down — I'm trying to concentrate. (complaint)",
                "She wishes she were taller. (formal; present wish)",
                "If only I had listened to your advice! (past regret, emphatic)",
                "I wish it would stop raining — we've been indoors all week. (situation beyond control)",
                "He wishes he had taken that job offer two years ago. (past regret)",
                "If only we knew the answer to that question. (present wish, emphatic)",
            ],
        },
        "exercises": [
            {
                "question": "I wish I ___ the answer to this question. (present wish — I don't know it)",
                "options": ["know", "knew", "had known", "would know"],
                "correct": 1,
                "hint": "Wish + past simple = present wish for something that is not true now.",
            },
            {
                "question": "She wishes she ___ taller. (present wish — she's not tall)",
                "options": ["is", "was / were", "has been", "would be"],
                "correct": 1,
                "hint": "Wish + past simple for a present wish. 'Were' is formal; 'was' is also acceptable informally.",
            },
            {
                "question": "I wish I ___ to the meeting. Now I've missed all the important decisions. (past regret)",
                "options": ["went", "had gone", "would go", "have gone"],
                "correct": 1,
                "hint": "Regret about a past event → wish + past perfect.",
            },
            {
                "question": "If only they ___ the house! Prices have tripled since they sold it. (past regret)",
                "options": ["didn't sell", "hadn't sold", "wouldn't sell", "won't have sold"],
                "correct": 1,
                "hint": "Past regret → 'if only + past perfect'.",
            },
            {
                "question": "I wish you ___ interrupting me every time I speak. (complaint about behaviour)",
                "options": ["stop", "stopped", "would stop", "had stopped"],
                "correct": 2,
                "hint": "Complaint about someone else's ongoing behaviour → wish + would.",
            },
            {
                "question": "Identify the ERROR: 'I wish I would be able to speak Spanish.'",
                "options": [
                    "'would be able' should be 'could' — same subject cannot use 'would' with wish.",
                    "'wish' should be 'hope'.",
                    "The sentence is correct.",
                    "'be able' should be 'been able'.",
                ],
                "correct": 0,
                "hint": "You cannot use 'wish + would' when the subject is the same. Use 'wish I could...' instead.",
            },
            {
                "question": "What is the difference between these two sentences?\nA: 'I wish I had a car.'\nB: 'I wish I had had a car.'",
                "options": [
                    "No difference.",
                    "A = I don't have a car now; B = I didn't have a car at a past time.",
                    "A = past regret; B = present wish.",
                    "A is informal; B is formal.",
                ],
                "correct": 1,
                "hint": "Past simple after 'wish' = present wish. Past perfect after 'wish' = past regret.",
            },
            {
                "question": "If only it ___ stop raining! We've been stuck inside for three days. (uncontrollable situation)",
                "options": ["would", "could", "will", "might"],
                "correct": 0,
                "hint": "'If only + would' can express a wish for change in a situation beyond personal control.",
            },
            {
                "question": "He wishes he ___ that job offer two years ago.",
                "options": ["took", "had taken", "would take", "takes"],
                "correct": 1,
                "hint": "Regret about a past decision → wish + past perfect.",
            },
            {
                "question": "Which sentence expresses a PRESENT wish?",
                "options": [
                    "I wish I had studied harder.",
                    "I wish I knew more about computers.",
                    "I wish they had arrived on time.",
                    "I wish you had told me earlier.",
                ],
                "correct": 1,
                "hint": "Wish + past simple = present wish. The others use past perfect (= past regret).",
            },
            {
                "question": "I wish the neighbours ___ their dog bark all night. It's unbearable! (complaint)",
                "options": ["didn't let", "won't let", "wouldn't let", "hadn't let"],
                "correct": 2,
                "hint": "Complaint about an ongoing habit → wish + would/wouldn't.",
            },
            {
                "question": "If only I ___ more carefully — I would have spotted the mistake.",
                "options": ["read", "had read", "would read", "could read"],
                "correct": 1,
                "hint": "Regret about a past action → if only + past perfect.",
            },
            {
                "question": "I wish I ___ play the piano. (I can't — present wish)",
                "options": ["can", "could", "would", "am able to"],
                "correct": 1,
                "hint": "Wish + past form of modal: 'wish I could' for present inability.",
            },
            {
                "question": "She wishes her boss ___ listen to her ideas more often. (complaint/wish about someone else)",
                "options": ["will", "would", "could", "should"],
                "correct": 1,
                "hint": "Wish for a change in someone else's behaviour → wish + would.",
            },
            {
                "question": "If only we ___ about the sale earlier! Everything was already gone. (past regret)",
                "options": ["know", "knew", "had known", "would know"],
                "correct": 2,
                "hint": "Past regret → if only + past perfect.",
            },
            {
                "question": "Choose the CORRECT sentence.",
                "options": [
                    "I wish I would work harder.",
                    "I wish I worked harder.",
                    "I wish I will work harder.",
                    "I wish I have worked harder.",
                ],
                "correct": 1,
                "hint": "Present wish about your own behaviour/situation → wish + past simple. Not 'would' with same subject.",
            },
            {
                "question": "If only I ___ so much time on that project. It turned out to be unnecessary.",
                "options": ["didn't spend", "hadn't spent", "wouldn't spend", "won't spend"],
                "correct": 1,
                "hint": "Past regret about time wasted → if only + past perfect.",
            },
            {
                "question": "Which sentence expresses a PAST regret?",
                "options": [
                    "I wish I were braver.",
                    "I wish I could drive.",
                    "I wish I had saved more money.",
                    "I wish you would be quieter.",
                ],
                "correct": 2,
                "hint": "Wish + past perfect (had + past participle) = regret about the past.",
            },
            {
                "question": "If only he ___ so rude to the interviewer. He didn't get the job. (past regret)",
                "options": ["isn't", "wasn't", "hadn't been", "wouldn't be"],
                "correct": 2,
                "hint": "Past regret about behaviour → if only + past perfect.",
            },
            {
                "question": "I wish the government ___ do more about climate change. (frustration about inaction)",
                "options": ["would", "will", "could", "should"],
                "correct": 0,
                "hint": "Frustration about someone else's inaction/behaviour → wish + would.",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────
    # 8. Relative Clauses (Defining vs Non-Defining)
    # ──────────────────────────────────────────────────────────────
    {
        "title": "Relative Clauses",
        "level": "B2",
        "order_num": 8,
        "explanation": {
            "rule": (
                "<b>Defining relative clause:</b> gives essential information that identifies "
                "which person or thing we mean. No commas. Relative pronouns: who, which, that, "
                "whose, where, when. 'That' can replace 'who/which' in most cases.\n"
                "The relative pronoun can be omitted if it is the object of the relative clause.\n\n"
                "<b>Non-defining relative clause:</b> adds extra (non-essential) information "
                "about a noun already identified. Commas required. Relative pronouns: who, which, "
                "whose, where, when. <b>'That' is NOT used</b> in non-defining clauses.\n\n"
                "<b>Reduced relative clauses</b> (participle phrases):\n"
                "• Active: 'The man <i>running</i> across the street is my neighbour.'\n"
                "• Passive: 'The car <i>stolen</i> last night has been recovered.'\n\n"
                "<b>Prepositions in relative clauses:</b>\n"
                "Formal: 'the company <i>for which</i> she works' | "
                "Informal: 'the company she works <i>for</i>'"
            ),
            "when_to_use": (
                "Use a <b>defining relative clause</b> when the information is essential to "
                "identify the noun. Without it, the sentence would be unclear or have a "
                "completely different meaning. No commas.\n\n"
                "Use a <b>non-defining relative clause</b> when the information is additional — "
                "interesting but not needed for identification. Removing it leaves the sentence "
                "still clear and complete. Commas are mandatory.\n\n"
                "Compare:\n"
                "• 'The students <i>who passed</i> the exam celebrated.' "
                "(only those who passed — defining)\n"
                "• 'The students, <i>who had all worked hard</i>, celebrated.' "
                "(all the students — non-defining, adding a comment)\n\n"
                "<b>Omitting the relative pronoun</b> (contact clause) is only possible in "
                "defining clauses when the pronoun is the <b>object</b>:\n"
                "'The book (that) I'm reading is fascinating.' (object → can omit)\n"
                "'The book that won the prize is here.' (subject → cannot omit)"
            ),
            "common_mistakes": (
                "1. Using 'that' in a non-defining clause:\n"
                "✗ 'My sister, <i>that</i> lives in Paris, is visiting.' → "
                "✓ 'My sister, <i>who</i> lives in Paris, is visiting.'\n\n"
                "2. Missing commas in non-defining clauses:\n"
                "✗ 'My father who is 70 still runs every morning.' → "
                "✓ 'My father<i>, who is 70,</i> still runs every morning.' "
                "(assuming you have only one father)\n\n"
                "3. Omitting a pronoun that is the subject of the relative clause:\n"
                "✗ 'The man lives next door is a doctor.' → "
                "✓ 'The man <i>who</i> lives next door is a doctor.'\n\n"
                "4. Using 'which' for people:\n"
                "✗ 'The woman <i>which</i> called yesterday...' → "
                "✓ 'The woman <i>who</i> called yesterday...'"
            ),
            "examples": [
                "The film that/which won the Oscar was directed by a first-time director. (defining)",
                "My neighbour, who has lived here for thirty years, knows everyone on the street. (non-defining)",
                "The house where I grew up has been demolished. (defining — place)",
                "She handed in her assignment, which she had written in one night. (non-defining)",
                "The scientist whose research changed medicine was awarded the Nobel Prize. (defining)",
                "I remember the year when we won the championship. (defining — time)",
                "The car stolen last night was found abandoned near the motorway. (reduced passive)",
                "The woman running the marathon in first place is only nineteen. (reduced active)",
            ],
        },
        "exercises": [
            {
                "question": "The woman ___ called yesterday left a message.",
                "options": ["which", "who", "that", "Both B and C are correct"],
                "correct": 3,
                "hint": "In a defining relative clause, 'who' and 'that' are both correct for people.",
            },
            {
                "question": "My grandfather, ___ celebrated his 90th birthday last week, is in excellent health.",
                "options": ["that", "who", "which", "what"],
                "correct": 1,
                "hint": "Non-defining clause (commas present) → use 'who' for people. 'That' is NOT used in non-defining clauses.",
            },
            {
                "question": "The report ___ she submitted yesterday contained several errors.",
                "options": ["who", "whom", "which / that / (omit)", "what"],
                "correct": 2,
                "hint": "Defining clause; the relative pronoun ('which', 'that', or zero) is the object → any of these is correct.",
            },
            {
                "question": "This is the town ___ Shakespeare was born.",
                "options": ["that", "which", "where", "when"],
                "correct": 2,
                "hint": "Place relative pronoun in a defining clause: 'where'.",
            },
            {
                "question": "Identify the ERROR: 'My sister, that lives in Rome, is a chef.'",
                "options": [
                    "'that' should be 'who' — 'that' is not used in non-defining clauses.",
                    "The commas should be removed.",
                    "The sentence is correct.",
                    "'that' should be 'which'.",
                ],
                "correct": 0,
                "hint": "'That' cannot be used in non-defining relative clauses.",
            },
            {
                "question": "The novel ___ I've been reading is set in 19th-century Russia.",
                "options": ["who", "whom", "which / that / (nothing)", "what"],
                "correct": 2,
                "hint": "Object defining relative clause: 'which', 'that', or zero pronoun are all correct.",
            },
            {
                "question": "The professor ___ research changed the field was awarded a lifetime achievement prize.",
                "options": ["who", "which", "whose", "that"],
                "correct": 2,
                "hint": "'Whose' shows possession/relationship: 'the professor whose research...'",
            },
            {
                "question": "The 1990s ___ grunge music dominated is often called the alternative decade.",
                "options": ["that", "when", "where", "which"],
                "correct": 1,
                "hint": "Time relative pronoun in a defining clause: 'when'.",
            },
            {
                "question": "She works for a company ___ was founded in 1875.",
                "options": ["who", "whom", "which / that", "whose"],
                "correct": 2,
                "hint": "For organisations/things in a defining clause: 'which' or 'that'.",
            },
            {
                "question": "Which sentence contains a NON-DEFINING relative clause?",
                "options": [
                    "The students who failed have to resit the exam.",
                    "The car that I drive is very old.",
                    "London, which has a population of over 9 million, is the capital of England.",
                    "The book that you recommended was brilliant.",
                ],
                "correct": 2,
                "hint": "Non-defining clauses are separated by commas and add extra (non-essential) information.",
            },
            {
                "question": "Can the relative pronoun be omitted? 'This is the book that I told you about.'",
                "options": [
                    "No — 'that' is the subject and cannot be omitted.",
                    "Yes — 'that' is the object and can be omitted.",
                    "No — 'that' must always be kept in defining clauses.",
                    "Yes — all relative pronouns can always be omitted.",
                ],
                "correct": 1,
                "hint": "'That' is the object of 'told you about' → it can be omitted: 'the book I told you about'.",
            },
            {
                "question": "The manager, ___ decision proved to be correct, received a bonus.",
                "options": ["which", "that", "who", "whose"],
                "correct": 3,
                "hint": "Possession/relationship in a non-defining clause: 'whose decision'.",
            },
            {
                "question": "Which sentence is a REDUCED relative clause?",
                "options": [
                    "The man who is standing by the door is my boss.",
                    "The man standing by the door is my boss.",
                    "The man, who stands by the door, is my boss.",
                    "The man that stands by the door is my boss.",
                ],
                "correct": 1,
                "hint": "Reduced relative clause removes 'who is': 'the man standing by the door'.",
            },
            {
                "question": "This is the reason ___ I decided to leave.",
                "options": ["that / why", "which", "what", "when"],
                "correct": 0,
                "hint": "After 'reason', use 'why' or 'that' (or even omit the pronoun): 'the reason why/that I decided to leave'.",
            },
            {
                "question": "Formal: 'the company ___ she had worked ___ for twenty years was acquired.'",
                "options": [
                    "which / (nothing at the end)",
                    "that / (nothing at the end)",
                    "for which / (nothing at the end)",
                    "which / for",
                ],
                "correct": 2,
                "hint": "Formal English places the preposition before 'which': 'the company for which she had worked'.",
            },
            {
                "question": "The documents ___ on the desk belong to the director.",
                "options": [
                    "which are lying",
                    "lying",
                    "that lying",
                    "Both A and B are correct",
                ],
                "correct": 3,
                "hint": "Both 'which are lying' (full relative clause) and 'lying' (reduced active participle) are correct.",
            },
            {
                "question": "The bridge ___ in the 18th century still carries heavy traffic.",
                "options": [
                    "which was built",
                    "built",
                    "that was built",
                    "All of the above are correct",
                ],
                "correct": 3,
                "hint": "All three are correct: full passive clause ('which/that was built') or reduced passive participle ('built').",
            },
            {
                "question": "She introduced me to her colleague, ___ had just returned from a conference in Tokyo.",
                "options": ["that", "who", "which", "whose"],
                "correct": 1,
                "hint": "Non-defining clause (commas) for a person → 'who'.",
            },
            {
                "question": "Which sentence means ALL students celebrated?",
                "options": [
                    "The students who passed the exam celebrated.",
                    "The students, who had all worked hard, celebrated.",
                    "The students that passed celebrated.",
                    "The students passing celebrated.",
                ],
                "correct": 1,
                "hint": "Non-defining clause (commas) adds information about all students, not just a subset.",
            },
            {
                "question": "The city ___ we visited last summer is famous for its architecture.",
                "options": ["where", "which / that / (nothing)", "when", "whose"],
                "correct": 1,
                "hint": "After 'city' as the object of 'visited': 'the city which/that we visited' or 'the city we visited'. 'Where' would need 'in which we visited' structure.",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────
    # 9. Gerund vs Infinitive (Advanced – Meaning Changes)
    # ──────────────────────────────────────────────────────────────
    {
        "title": "Gerund vs Infinitive – Meaning Changes",
        "level": "B2",
        "order_num": 9,
        "explanation": {
            "rule": (
                "Some verbs change meaning depending on whether they are followed by a "
                "<b>gerund (-ing)</b> or a <b>to-infinitive</b>:\n\n"
                "• <b>remember doing</b> = recall a past action already done\n"
                "  <b>remember to do</b> = not forget to do something (future action)\n\n"
                "• <b>forget doing</b> = have no memory of something done\n"
                "  <b>forget to do</b> = fail to do something through forgetting\n\n"
                "• <b>stop doing</b> = cease an activity\n"
                "  <b>stop to do</b> = pause in order to do something else\n\n"
                "• <b>regret doing</b> = feel sorry about something already done\n"
                "  <b>regret to do</b> = be sorry to do something now (formal, e.g. give bad news)\n\n"
                "• <b>try doing</b> = experiment to see if something works\n"
                "  <b>try to do</b> = make an effort (and possibly fail)\n\n"
                "• <b>go on doing</b> = continue doing the same thing\n"
                "  <b>go on to do</b> = move on and do something new/next\n\n"
                "• <b>mean doing</b> = involve (a consequence)\n"
                "  <b>mean to do</b> = intend to do"
            ),
            "when_to_use": (
                "These distinctions are extremely important for accuracy at B2+. A wrong "
                "choice can completely change the meaning of a sentence.\n\n"
                "Additional rules:\n"
                "• After prepositions, always use the gerund: "
                "'I'm interested <i>in working</i> abroad.'\n"
                "• 'Used to do' = past habit (no longer true). "
                "'Be used to doing' = be accustomed to (current habit). "
                "'Get used to doing' = become accustomed.\n"
                "• Purpose: use to-infinitive: 'I went to the shop <i>to buy</i> milk.'\n"
                "• After 'make' and 'let': bare infinitive (no 'to'): "
                "'She made me <i>stay</i>.' / 'He let me <i>leave</i> early.'\n"
                "• After 'help': both bare infinitive and to-infinitive are correct: "
                "'She helped me (to) understand.'"
            ),
            "common_mistakes": (
                "1. Confusing 'stop doing' and 'stop to do':\n"
                "✗ 'I stopped to smoke.' (meaning: I paused in order to have a cigarette) → "
                "might not be the intended meaning\n"
                "✓ 'I stopped smoking.' (= I quit)\n\n"
                "2. Confusing 'remember doing' and 'remember to do':\n"
                "✗ 'Remember locking the door.' (if you want a reminder) → "
                "✓ 'Remember <i>to lock</i> the door.'\n\n"
                "3. Using infinitive after prepositions:\n"
                "✗ 'She's good at to speak English.' → "
                "✓ 'She's good at <i>speaking</i> English.'\n\n"
                "4. Confusing 'used to do' (past habit) with 'be used to doing' (current habit):\n"
                "✗ 'I am used to wake up early.' → "
                "✓ 'I am used to <i>waking</i> up early.'"
            ),
            "examples": [
                "I remember meeting her at the conference last year. (recall a past event)",
                "Remember to call the doctor tomorrow morning. (don't forget — future action)",
                "She stopped talking when he entered the room. (ceased talking)",
                "He stopped to look at the map. (paused in order to look)",
                "We regret to inform you that your application has been unsuccessful. (formal bad news)",
                "I regret saying those things — I really hurt her feelings. (sorry about past action)",
                "Try taking a paracetamol — it might help the headache. (experiment with a solution)",
                "I tried to open the window, but it was stuck. (made an effort, possibly failed)",
                "After becoming CEO, she went on to transform the entire company. (moved on to a new achievement)",
                "He went on talking for another hour, despite the audience's restlessness. (continued the same activity)",
            ],
        },
        "exercises": [
            {
                "question": "I remember ___ her at the airport five years ago. (I have a memory of it)",
                "options": ["to meet", "meeting", "meet", "to have met"],
                "correct": 1,
                "hint": "'Remember doing' = recall a past event that already happened.",
            },
            {
                "question": "Please remember ___ the lights before you leave. (a future action)",
                "options": ["turning off", "to turn off", "turn off", "having turned off"],
                "correct": 1,
                "hint": "'Remember to do' = don't forget to do something in the future.",
            },
            {
                "question": "She stopped ___ after her doctor's advice. (she quit)",
                "options": ["to smoke", "smoking", "smoke", "having smoked"],
                "correct": 1,
                "hint": "'Stop doing' = cease an activity permanently.",
            },
            {
                "question": "He stopped ___ at the window display. (he paused briefly)",
                "options": ["looking", "to look", "look", "having looked"],
                "correct": 1,
                "hint": "'Stop to do' = pause in order to do something else.",
            },
            {
                "question": "We regret ___ you that the position has been filled. (formal announcement)",
                "options": ["to inform", "informing", "inform", "having informed"],
                "correct": 0,
                "hint": "'Regret to do' = be sorry to do something right now (used in formal bad news).",
            },
            {
                "question": "He regrets ___ so much time on that project. It was wasted effort.",
                "options": ["to spend", "spending", "spend", "to have spent"],
                "correct": 1,
                "hint": "'Regret doing' = feel sorry about a past action.",
            },
            {
                "question": "If the noise is bothering you, try ___ earplugs. (experiment with a solution)",
                "options": ["to wear", "wearing", "wear", "to be wearing"],
                "correct": 1,
                "hint": "'Try doing' = experiment to see if it works.",
            },
            {
                "question": "I tried ___ the jar, but it was too tight. (I made an effort but possibly failed)",
                "options": ["opening", "to open", "open", "having opened"],
                "correct": 1,
                "hint": "'Try to do' = make an effort to achieve something (success not guaranteed).",
            },
            {
                "question": "After the first chapter, the author goes on ___ the historical context. (moves to a new topic)",
                "options": ["describing", "to describe", "describe", "having described"],
                "correct": 1,
                "hint": "'Go on to do' = move on to do something new or next.",
            },
            {
                "question": "Despite the late hour, he went on ___ until midnight. (continued the same activity)",
                "options": ["to work", "working", "work", "having worked"],
                "correct": 1,
                "hint": "'Go on doing' = continue the same activity.",
            },
            {
                "question": "Taking this job ___ moving to another city. (involves as a consequence)",
                "options": ["means to move", "means moving", "means move", "means having moved"],
                "correct": 1,
                "hint": "'Mean doing' = involve as a consequence/result.",
            },
            {
                "question": "I didn't ___ offend anyone — it was a misunderstanding. (intended)",
                "options": [
                    "mean offending",
                    "mean to offend",
                    "mean to offending",
                    "meant offend",
                ],
                "correct": 1,
                "hint": "'Mean to do' = intend to do something.",
            },
            {
                "question": "I forget ___ this song before — it's completely new to me. (no memory)",
                "options": ["hearing", "to hear", "hear", "to have heard"],
                "correct": 0,
                "hint": "'Forget doing' = have no recollection of a past action.",
            },
            {
                "question": "Don't forget ___ your passport — it's on the table. (reminder for the future)",
                "options": ["taking", "to take", "take", "having taken"],
                "correct": 1,
                "hint": "'Forget to do' = fail to do something through forgetting.",
            },
            {
                "question": "She is used to ___ long hours — she's been doing it for years.",
                "options": ["work", "working", "to work", "worked"],
                "correct": 1,
                "hint": "'Be used to' = be accustomed to. It is followed by a gerund (-ing), not a to-infinitive.",
            },
            {
                "question": "I ___ cycle to school every day, but I drive now. (past habit, no longer true)",
                "options": ["am used to", "used to", "got used to", "was used to"],
                "correct": 1,
                "hint": "'Used to + infinitive' = a past habit that is no longer true.",
            },
            {
                "question": "She made her children ___ their vegetables. (caused them to)",
                "options": ["eating", "to eat", "eat", "to be eating"],
                "correct": 2,
                "hint": "'Make + object + bare infinitive' (no 'to').",
            },
            {
                "question": "He's really good at ___ people feel welcome.",
                "options": ["make", "to make", "making", "made"],
                "correct": 2,
                "hint": "After a preposition ('at'), use a gerund: 'good at making'.",
            },
            {
                "question": "The manager let the staff ___ early on Friday.",
                "options": ["to leave", "leaving", "leave", "to be leaving"],
                "correct": 2,
                "hint": "'Let + object + bare infinitive' (no 'to').",
            },
            {
                "question": "Which sentence is CORRECT?",
                "options": [
                    "I'm looking forward to meet you.",
                    "I'm looking forward to meeting you.",
                    "I'm looking forward meet you.",
                    "I'm looking forward to have met you.",
                ],
                "correct": 1,
                "hint": "'Look forward to' = preposition 'to' → must be followed by a gerund (-ing).",
            },
        ],
    },
    # ──────────────────────────────────────────────────────────────
    # 10. Emphasis Structures
    # ──────────────────────────────────────────────────────────────
    {
        "title": "Emphasis Structures",
        "level": "B2",
        "order_num": 10,
        "explanation": {
            "rule": (
                "English has several structures for adding <b>emphasis</b> beyond simple stress:\n\n"
                "<b>1. Auxiliary 'do/does/did' for emphasis</b> (in affirmative sentences):\n"
                "'I <i>do</i> understand your frustration.' / 'She <i>did</i> warn us.'\n\n"
                "<b>2. Fronting</b> — moving a word or phrase to the front of the sentence:\n"
                "'<i>This film</i> I have seen three times.' (direct object fronted)\n"
                "'<i>Never</i> have I felt so betrayed.' (adverb fronted → inversion)\n\n"
                "<b>3. Inversion</b> for emphasis — covered separately in the Inversion topic.\n\n"
                "<b>4. Emphatic pronouns</b> — using reflexive pronouns for emphasis:\n"
                "'The president <i>himself</i> signed the treaty.'\n\n"
                "<b>5. Repetition and intensifiers</b>:\n"
                "'It was an absolutely stunning performance.'\n"
                "'I was <i>dead</i> tired.' / 'She is <i>utterly</i> wrong.'\n\n"
                "<b>6. 'The + comparative, the + comparative'</b>:\n"
                "'<i>The harder</i> you work, <i>the better</i> the results.'"
            ),
            "when_to_use": (
                "Use emphatic 'do/does/did' to:\n"
                "• Stress sincerity or surprise: 'I <i>did</i> lock the door!' (I'm sure I did)\n"
                "• Contradict an assumption: 'She <i>does</i> care about the environment.' "
                "(despite what you think)\n"
                "• Add polite insistence: 'Do <i>come</i> in!'\n\n"
                "Use <b>fronting</b> for:\n"
                "• Highlighting known information at the start of a clause for contrast or focus\n"
                "• Creating rhetorical effect in speeches and formal writing\n\n"
                "Use <b>emphatic pronouns</b> to stress that a specific person does something "
                "personally or without help: 'She wrote the whole report <i>herself</i>.'\n\n"
                "Use <b>'the...the...'</b> structure to express a proportional relationship "
                "between two things: 'The sooner we start, the sooner we'll finish.'"
            ),
            "common_mistakes": (
                "1. Using 'do' in the wrong tense:\n"
                "✗ 'I did told you.' → ✓ 'I <i>did</i> tell you.' "
                "(after 'did', use bare infinitive)\n\n"
                "2. Using the emphatic reflexive where it's not needed:\n"
                "✗ 'I hurt myself.' (reflexive — not emphatic) vs "
                "✓ 'I <i>myself</i> was surprised.' (emphatic position: after subject)\n\n"
                "3. Confusing 'myself' as reflexive vs emphatic:\n"
                "• 'I cut <i>myself</i>.' (reflexive — object of cut)\n"
                "• 'I <i>myself</i> don't agree.' (emphatic — stresses 'I')\n\n"
                "4. 'The more + adjective/adverb' errors:\n"
                "✗ 'More you practice, more you improve.' → "
                "✓ 'The more you practise, the more you improve.'"
            ),
            "examples": [
                "I do think you should reconsider that decision.",
                "She did warn us about the risks — we simply didn't listen.",
                "This book I have read at least four times. (fronting — direct object)",
                "The president himself attended the ceremony. (emphatic pronoun)",
                "Do take a seat — you must be exhausted after the journey.",
                "The harder you study, the better your results will be.",
                "It was absolutely freezing — I've never been so cold in my life.",
                "That I agree with completely. (fronting — prepositional object)",
            ],
        },
        "exercises": [
            {
                "question": "She ___ warn us about the dangers, but we ignored her. (emphatic — stressing she really did)",
                "options": ["does", "did", "was", "has"],
                "correct": 1,
                "hint": "Emphatic auxiliary in the past: 'did + bare infinitive'.",
            },
            {
                "question": "I ___ understand how you feel, even if I don't show it.",
                "options": ["am", "does", "do", "did"],
                "correct": 2,
                "hint": "Emphatic 'do' in the present with first person: 'I do understand...'",
            },
            {
                "question": "Identify the ERROR: 'I did told you about the meeting.'",
                "options": [
                    "'did told' should be 'did tell' — after 'did' use bare infinitive.",
                    "'did' should be 'have'.",
                    "The sentence is correct.",
                    "'did' should be 'does'.",
                ],
                "correct": 0,
                "hint": "Emphatic 'did' is always followed by the bare infinitive, not the past tense.",
            },
            {
                "question": "The president ___ signed the document. (he did it personally, no one else)",
                "options": ["himself", "itself", "herself", "yourself"],
                "correct": 0,
                "hint": "Emphatic reflexive pronoun after the subject agrees with 'the president' (male).",
            },
            {
                "question": "___ harder you study, ___ easier the exam will be.",
                "options": ["The / the", "More / more", "A / a", "How / how"],
                "correct": 0,
                "hint": "'The + comparative, the + comparative' expresses a proportional relationship.",
            },
            {
                "question": "Do ___ — you look absolutely exhausted! (polite insistence)",
                "options": ["to sit down", "sitting down", "sit down", "sat down"],
                "correct": 2,
                "hint": "Emphatic imperative 'Do + bare infinitive': 'Do sit down!'",
            },
            {
                "question": "This restaurant ___ I visit every single week. (fronting — direct object)",
                "options": [
                    "is where I visit every single week.",
                    "itself I visit every single week.",
                    "(object fronted) — 'This restaurant I visit every single week.' is correct.",
                    "do I visit every single week.",
                ],
                "correct": 2,
                "hint": "Fronting the direct object: 'This restaurant I visit...' — no inversion needed for a direct object.",
            },
            {
                "question": "She ___ the entire report without any help. (emphasis that she did it alone)",
                "options": [
                    "wrote herself",
                    "herself wrote",
                    "wrote by herself / wrote herself",
                    "itself wrote",
                ],
                "correct": 2,
                "hint": "Emphatic reflexive can follow the verb ('wrote herself') or sit after an adverbial ('by herself').",
            },
            {
                "question": "He ___ care about the project — he stayed until midnight to finish it.",
                "options": ["does", "is", "has", "would"],
                "correct": 0,
                "hint": "Emphatic 'does' in the present: 'He does care about...' — contradicting an assumption.",
            },
            {
                "question": "___ sooner we leave, ___ more time we'll have to explore.",
                "options": ["The / the", "A / a", "More / more", "So / as"],
                "correct": 0,
                "hint": "'The sooner...the more...' — 'the + comparative' structure.",
            },
            {
                "question": "Which sentence uses emphatic 'do' CORRECTLY?",
                "options": [
                    "I do said it was a bad idea.",
                    "I do say it was a bad idea.",
                    "I did said it was a bad idea.",
                    "I does say it was a bad idea.",
                ],
                "correct": 1,
                "hint": "'Do + bare infinitive' — present emphatic: 'I do say' is correct.",
            },
            {
                "question": "What does 'She wrote the whole thesis herself' emphasise?",
                "options": [
                    "She was injured while writing.",
                    "Nobody else helped her — she did it alone.",
                    "She wrote it for herself, not for others.",
                    "She found the writing easy.",
                ],
                "correct": 1,
                "hint": "Emphatic reflexive 'herself' after the object stresses that she did it personally and without help.",
            },
            {
                "question": "The more time you ___ on preparation, the fewer problems you'll encounter.",
                "options": ["spend", "spending", "spent", "to spend"],
                "correct": 0,
                "hint": "'The more + clause (present simple)' — no change to the verb form needed here.",
            },
            {
                "question": "That film ___ seen many times, yet it still moves me. (fronting for emphasis)",
                "options": [
                    "I have",
                    "have I",
                    "I've",
                    "Both A and C ('That film I have seen' / 'That film I've seen')",
                ],
                "correct": 3,
                "hint": "Direct object fronting: 'That film I have seen many times.' Normal word order after the fronted element.",
            },
            {
                "question": "He ___ thank me for the gift, which I found rather rude.",
                "options": [
                    "didn't even",
                    "did even not",
                    "did not even",
                    "Both A and C are correct",
                ],
                "correct": 3,
                "hint": "'Didn't even' and 'did not even' are both correct negative emphatic forms.",
            },
            {
                "question": "The CEO ___ admitted the company had made mistakes.",
                "options": ["herself / himself", "itself", "themselves", "yourself"],
                "correct": 0,
                "hint": "Emphatic pronoun agreeing with 'the CEO' (gender unspecified → 'themselves' is increasingly used, but 'herself/himself' are traditional).",
            },
            {
                "question": "Which sentence uses an INTENSIFIER for emphasis?",
                "options": [
                    "It was very a cold day.",
                    "It was an absolutely freezing day.",
                    "It was a very much cold day.",
                    "It was cold absolutely.",
                ],
                "correct": 1,
                "hint": "'Absolutely' is used with extreme adjectives like 'freezing' (not gradable ones like 'cold').",
            },
            {
                "question": "___ longer you wait, ___ worse the situation will become.",
                "options": ["The / the", "More / more", "Much / much", "Very / very"],
                "correct": 0,
                "hint": "'The + comparative' structure for proportional emphasis.",
            },
            {
                "question": "I ___ like spicy food — I order it every time! (contradicting an assumption)",
                "options": ["did", "does", "do", "am"],
                "correct": 2,
                "hint": "Emphatic 'do' (present, first person): 'I do like...'",
            },
            {
                "question": "His honesty ___ impress the panel — they offered him the position immediately.",
                "options": ["did", "does", "was", "had"],
                "correct": 0,
                "hint": "Emphatic 'did' in the past: 'did + bare infinitive (impress)'.",
            },
        ],
    },
]
