// E5.5 one part, many uses (dual use): short, neutral, no technical details about weapons
module.exports = async (H, U) => {
  const { D, X, G, md, W, src, opener } = H;
  const { AMB, key, cards, steps } = U;
  let s;
  D.section('E5.5 One part, many uses', 'E5.5');

  s = opener(
    'E5.5',
    'One part, many uses',
    ['A camera does not know who bought it. Many robot parts can serve civil and military purposes. Know the rules, and think about your own limits.'],
    'About 20 minutes',
    `TRANSITION (1 min)
In the middle there is an ordinary camera module. It is used on farms, in cars, in hospitals, by rescue teams, in space and by armies. The part is the same every time.
AIM: students know the word "dual use", know that there are rules, know two serious positions of the public debate, and think about their own. The aim is not to convince them of an opinion.
FOR THE TEACHER: keep your own opinion back, or say clearly that it is your own. In the class there may be people with family members in the armed forces, people who want to work in this industry, and people who never would. All of them deserve respect.
This topic is not legal advice.`,
  );
  await D.fit(s, G + 'E5_slide34_topic5_opener.gif', 7.2, 0.75, 5.7, 5.9, 'Animation: one camera module in the middle is connected in turn with farm, car, hospital, rescue, space and army');

  s = D.slide(
    'Title only',
    'What does “dual use” mean?',
    null,
    `THE WORD (3 min)
The European Union defines dual-use items in Regulation (EU) 2021/821, Article 2(1): items, including software and technology, which can be used for both civil and military purposes. The slide says it in our own words.
Three examples that surprise students: a drawing sent by email, a program in a shared folder, a talk with a person abroad about technical details. All of them can count as sending "technology" abroad.
Ask: "Which part of the weeding robot could be used somewhere else?" The satellite receiver, the camera, the motor drivers, the battery. Most parts have many uses.
Not every camera is on a control list. The lists name exact technical properties. An ordinary school robot usually has nothing on them, but the check is a duty of the sender.`,
  );
  D.card(s, 0.6, 1.35, 12.13, 1.2, { fill: X.DK });
  D.txt(s, '**Dual use:** goods, software and technical knowledge that can serve both civil and military purposes.', { x: 0.9, y: 1.35, w: 11.5, h: 1.2, fontSize: 23, color: X.W, valign: 'middle' });
  await cards(
    s,
    [
      ['A part', 'A camera, a satellite receiver, a motor, a battery', md.MdCameraAlt, X.S],
      ['A program', 'Software that finds a way or recognises a thing', md.MdCode, X.T],
      ['Knowledge', 'A drawing, a manual, an explanation to another person', md.MdMenuBook, AMB],
    ],
    0.6,
    2.8,
    3.9,
    2.3,
    0.215,
    0.2,
    3,
    { f1: 21, f2: 18 },
  );
  key(s, 'Sending a **file** to another country can be an export too. Ask before you send it.', 5.4, 0.95, 21);
  src(s, 'After Regulation (EU) 2021/821, Article 2(1), in our own words.', 0.6, 6.5);

  s = D.slide(
    'Title only',
    'What do the rules say?',
    null,
    `RULES (4 min)
An overview for engineers, not legal advice. State: December 2026.
1. EXPORT, European Union: Regulation (EU) 2021/821. Article 3(1): items on the list in Annex I need a permission before they leave the Union. Article 4: some items that are not on the list need one too, for example if the authority tells the exporter so. The list was updated on 8 September 2025. Türkiye, the United States and many other countries have their own rules.
2. ARTIFICIAL INTELLIGENCE, European Union: the AI Act, Regulation (EU) 2024/1689, Article 2(3), does not apply to systems that are used only for military, defence or national security purposes. A civil product with the same program stays under the Act (E3.4).
3. WAR: international humanitarian law is the part of the law that protects people in a war. Additional Protocol I of 1977, Article 36: a state that studies or buys a new weapon must check whether the law forbids its use.
Ask: "Who in a company with eight people looks at the export list?" A good question for the first week in a new job. Universities often have an office for it.`,
  );
  D.table(
    s,
    [
      ['Question', 'Where is it written?', 'In a few words'],
      ['**May it leave the country?**', 'EU Regulation 2021/821, Articles 3 and 4. List of goods updated on 8 September 2025', 'Goods on the list need a permission. In some cases other goods too'],
      ['**Do the AI rules apply?**', 'EU AI Act, Regulation 2024/1689, Article 2(3)', 'Not for systems used only for military, defence or national security'],
      ['**What is allowed in a war?**', 'Additional Protocol I to the Geneva Conventions, 1977, Article 36', 'States must check every new weapon against the law'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.1, 4.7, 4.33], fs: 18, rowH: [0.5, 1.1, 0.95, 0.95] },
  );
  key(s, 'These are examples from the EU and from international law. **Your country has its own rules: look them up.**', 5.25, 0.95, 19);
  src(s, `${H.cites('eu2021-821', 'eucom2025', 'eu2024-1689', 'icrc_art36')}. An overview, not legal advice.`, 0.6, 6.45);

  s = D.slide(
    'Title only',
    'Weapons that choose by themselves: two serious positions',
    null,
    `TWO POSITIONS (4 min)
The question: may a weapon select and attack a target without a further decision of a person?
LEFT: the International Committee of the Red Cross (ICRC), working paper of 28 August 2026. It asks states for new binding rules: a ban on systems "designed or used to target humans directly", and strict limits for the others, for example only targets that are military by their nature.
RIGHT: the United States, answer to the Secretary-General of the United Nations, 2024: "IHL already provides the applicable framework of prohibitions and regulations on the use of LAWS in armed conflict." IHL is international humanitarian law, LAWS are lethal autonomous weapons systems. The paper says that states should explain in detail how the existing rules apply.
Both sides say that humanitarian law applies to these systems. They disagree on whether new rules are needed.
A WAY TO DISCUSS: divide the class by chance, not by opinion. Each half explains one position for two minutes so that its supporters would agree. Then change sides. No vote. Last question: "Which argument of the other side was the strongest?"
The slide shows two of many positions, without a judgement.`,
  );
  {
    const col = (x, t, sub, L, c) => {
      D.card(s, x, 1.35, 5.95, 3.95);
      D.txt(s, t, { x: x + 0.28, y: 1.5, w: 5.4, h: 0.42, fontSize: 21, bold: true, color: c });
      D.txt(s, sub, { x: x + 0.28, y: 1.95, w: 5.4, h: 0.35, fontSize: 15.5, color: X.G });
      D.txt(s, L, { x: x + 0.28, y: 2.5, w: 5.45, h: 2.7, fontSize: 18.5, paraSpaceAfter: 12 });
    };
    col(0.6, 'New binding rules are needed', 'International Committee of the Red Cross, August 2026', ['Machines should not be used to attack people directly: this should be **forbidden**.', 'Other systems need strict limits, for example only targets that are military by their nature.'], X.S);
    col(6.78, 'The existing law is enough', 'United States of America, 2024', ['Humanitarian law **already** contains the prohibitions and rules that apply to these systems.', 'States should explain in detail how the existing rules apply.'], X.T);
  }
  key(s, 'Both say that humanitarian law applies to these systems. They disagree about **new rules**.', 5.5, 0.85, 19);
  src(s, `${D.cite('icrc2026laws')}; ${D.cite('usa2024laws')}. In our own words. Two of many positions.`, 0.6, 6.5);

  s = D.slide(
    'Title only',
    'Where do the talks stand at the end of 2026?',
    null,
    `STATE OF THE TALKS (2 min)
State: 27 December 2026. Look it up again before you teach.
29 OCTOBER 2026: the First Committee of the United Nations General Assembly voted on draft resolution A/C.1/81/L.37. 163 states for it, 5 against (Belarus, North Korea, Israel, Russia, United States), 9 abstained. It asks for a comprehensive and inclusive approach of many states.
16 TO 21 NOVEMBER 2026: conference in Geneva on the Convention on Certain Conventional Weapons. The states agreed to "elaborate" an instrument within two years. Whether it will be binding is open: the UN High Representative for Disarmament said so, and the Red Cross regretted that there is no order to negotiate.
2028: the next date.
Reading exercise: compare the words "elaborate" and "negotiate". In such texts every word was discussed.`,
  );
  {
    const L = [
      ['29 October 2026', 'New York', 'A committee of the United Nations asks for rules that many states work out together. **163** states vote for it, **5** against, **9** do not take a side.', X.S],
      ['16 to 21 November 2026', 'Geneva', 'The states of a weapons convention agree to **work out a text** within two years.', X.T],
      ['2028', 'Open', 'Will it bind the states or only advise them? **Not decided.**', AMB],
    ];
    D.line(s, 0.9, 1.78, 12.4, 1.78, { w: 4, color: X.G });
    L.forEach((r, i) => {
      const x = 0.6 + i * 4.11;
      D.dot(s, x + 0.25, 1.55, 0.46, r[3], '');
      D.card(s, x, 2.25, 3.91, 3.1);
      D.txt(s, r[0], { x: x + 0.25, y: 2.4, w: 3.45, h: 0.42, fontSize: 20, bold: true, color: r[3] });
      D.txt(s, r[1], { x: x + 0.25, y: 2.83, w: 3.45, h: 0.35, fontSize: 16, color: X.G });
      D.txt(s, r[2], { x: x + 0.25, y: 3.3, w: 3.45, h: 1.95, fontSize: 18 });
    });
  }
  key(s, 'This changes from year to year. **State: December 2026.**', 5.6, 0.75, 19);
  src(s, `${D.cite('un2026laws')} (vote); ${D.cite('aa2026laws')} and ${D.cite('aljazeera2026')} (conference).`, 0.6, 6.5);

  s = D.slide(
    'Title only',
    'The precise question: which decision does the machine make?',
    null,
    `YOUR CONTRIBUTION AS AN ENGINEER (3 min)
The word "autonomous" is used differently by everybody. You know from A1.1 and C6.1 that a robot has many decisions, and that each of them can belong to a person or to the machine.
The example on the slide is a delivery robot, on purpose. The same table works for every machine, also in a public debate: which decision, who makes it, who can stop it, and how much time does this person have?
A person who has two seconds and trusts the screen does not really decide. E2.1 has a study about people who trust a robot too much.
TASK (1 min): choose a machine from the news and fill in one row.
If the discussion about the last two slides became heated, come back to this question. It is a question of fact.`,
  );
  D.table(
    s,
    [
      ['Decision of a delivery robot', 'Who decides?', 'Who can stop it?', 'How much time is there?'],
      ['To which address?', 'a person', 'the same person', 'minutes'],
      ['Which street?', 'the robot', 'a person in the office', 'seconds to minutes'],
      ['Cross the road now?', 'the robot asks, a person says yes', 'both', 'seconds'],
      ['Stop for a child?', 'the robot', { t: 'not needed: stopping is safe', fill: 'D3EDE0' }, 'parts of a second'],
    ],
    { x: 0.6, y: 1.35, w: 12.13, colW: [3.5, 3.4, 3.03, 2.2], fs: 18, rowH: [0.5, 0.68, 0.68, 0.76, 0.76] },
  );
  key(s, 'Do not ask “Is it autonomous?” Ask: **which decision, who makes it, who can stop it, and in how much time?**', 5.25, 1.1, 20);

  s = D.slide(
    'Title only',
    'What can you decide yourself?',
    null,
    `YOUR OWN DECISION (3 min)
People decide differently, and for good reasons. Some want to work on defence: a country must be able to protect itself, and robots can keep people out of danger. Others do not: they do not want to build anything that can be used to kill, or they want to put their time into other problems. The course does not tell you which side is right.
ASK: in a serious company this is a normal question in an interview.
WRITE DOWN YOUR LIMIT: it is easier to keep a limit that was written on a quiet day.
KNOW WHAT YOU PUBLISH: open source can be used by everybody. Licences that forbid certain uses exist, but many people do not call them open source.
CHANGE YOUR MIND: allowed, in both directions.
SILENT EXERCISE (1 min, the rest at home): one sentence for yourself. It is not collected.
Other fields have the same question: watching people with cameras, advertising for children, gambling.`,
  );
  await cards(
    s,
    [
      ['Ask', 'What is it for? Who is the customer? Can the purpose change later?', md.MdQuestionAnswer, X.S],
      ['Write down your limit', '“I work on ..., I do not work on ...” One sentence is enough.', md.MdEdit, X.T],
      ['Know what you publish', 'Everybody can use open source, for everything.', md.MdPublic, X.S],
      ['Speak early', 'A doubt is easier to discuss before the project starts.', md.MdRecordVoiceOver, X.A],
      ['Look for others', 'Colleagues, an ethics committee, a professional society.', md.MdGroups, X.OK],
      ['Change your mind', 'You may. In both directions.', md.MdSyncAlt, X.G],
    ],
    0.6,
    1.35,
    3.9,
    2.0,
    0.215,
    0.2,
    3,
    { f1: 18.5, f2: 17 },
  );
  key(s, 'One quiet minute: **write your own sentence.** It is for you. It will not be collected.', 5.8, 0.8, 19);
};
