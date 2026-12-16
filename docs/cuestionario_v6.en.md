# The State of Citizen Science Worldwide — Questionnaire v6

English translation of `cuestionario_v6.md`. The Spanish version is the source; answers are stored with their Spanish text. Draft of v6, 16/12/2026. Implemented in the prototype (`index.html`). It builds on v5 (`historico/cuestionario_v5.md`) and incorporates Maite's review of 13–14/12/2026: see “What changes from v5”, at the end.

**What it is:** an annual portrait of the sector: who does citizen science, where it is a profession and where it is done for the love of science, how much people are paid, who decides in projects, what tools are used, how much science there is in it and what holds it back.
**Audience:** any adult who does **or has done** citizen science, in any role.
**Structure:** a common core for everyone and **one block for each role a person has**: the main one (question 2) and the others (question 3). See “The flow”.
**Length:** 37–42 questions with a single role (≈ 11 min); between 5 and 7 more for each additional role.
**Anonymous:** no name, email or IP address. Every question can be skipped and the sensitive ones have “Prefer not to say”.

## The headlines we want to be able to publish

| # | Headline | Questions |
|---|---|---|
| T1 | **Who does citizen science.** | rol, anios, pais, temas, horas, perfil |
| T2 | **How much science there is in citizen science.** How people keep up with research, whether they know the method, who gets authorship and whether academia trusts the data. | fases, publica; seinforma, metodo, retorno, confia, credito |
| T3 | **A love of science and a wish to change things.** What drives people and which impact matters to them. | motivos, motivo3, impacto, logrado |
| T4 | **Governance.** Who decides in projects, who cares about deciding, and whether people prefer top-down or bottom-up projects. | decide, influir, prefiere; propio, trato, origen |
| T5 | **Technology and AI: help or barrier.** | stack, ia, iaopina, tecno; technology block |
| T6 | **Ethics: how much it matters and how much it holds things back.** | etica, eticafreno, abiertos, consiente, codigoetico |
| T7 | **How much and how people are paid for doing citizen science.** Among those who are paid: how much, in what kinds of organisation and whether they think it is fair; among those who are not, whether they think they should be paid; and what funds the projects. | pago, organizacion, sueldo, justo, deberia, apoyo; coordination block |
| T8 | **What holds the sector back and what its mood is.** | situacion, frena, porque, futuro, feliz, cambiar |

Almost all the headlines are read **by country and by role**, and they are always worded as “among those who responded…”. The survey describes those who respond, not the whole sector: it cannot estimate what share of people are paid in each country, or the size of the sector (Pateman et al. 2021; de Pedraza et al. 2010).

**Comparison between countries:** only the 10 countries with the most responses (like the Nature salary survey, Woolston 2021) and, in any case, never with fewer than 30 responses.

## The flow

Three questions at the start decide the route. The situation is the first question: from there on, each person sees the whole survey in a single tense. Everything else is common.

```
1. What is your situation right now?       → present or past, and “what holds you back” or “why you left”
2. What is your main role?                 → decides the first BLOCK of section 5; the other roles (question 3) add their own
4. Are you paid for what you do?           → decides the MONEY questions of section 7
```

**By role (question 2)**

| Main role | Block seen in section 5 |
|---|---|
| I coordinate projects | 5B “Inside your project”: how it began, funding, size, open data |
| I do research | 5C “Doing research with the public”: trust in the data, publications, career |
| I take part as a volunteer | 5A “Your experience”: how you take part, how you are treated, method, how you keep up with research |
| Technology and development | 5D “What you build” |
| Education and outreach | 5E “Teaching with citizen science” |
| Public administration or funding | 5F “From public administration or funding” |
| I'd rather describe it | None: goes from section 4 to section 6 |

**By whether they are paid (question 4)**, whatever the role

| Answer | What they see in section 7 |
|---|---|
| 1 It's my main job | Type of organisation → total salary (if they don't want to give the band: more or less than the median?) → is it fair? |
| 2 It's part of my job | Percentage of their job (section 1) · Type of organisation → total salary → is it fair? |
| 3 Sometimes: grants, short contracts or commissions | Percentage of their job (section 1) · Type of organisation → how much they receive a year for citizen science → is it fair? |
| 4 In my free time · 5 I spend my own money (transport, household resources, equipment, materials…) | Household income → should you be paid? |
| Prefer not to say | No money questions |

The two questions are independent. Examples:

- **Coordinates and it is their main job:** block 5B + organisation, salary and “is it fair?”.
- **Coordinates, but as a volunteer** (for example, in an association): block 5B + household income.
- **Does research and it is part of their job:** block 5C + organisation, total salary and “is it fair?”.
- **Volunteer who has already stopped:** block 5A in the past tense + household income + “why did you leave?”.

This cross-tabulation gives the headline on professionalisation: **what share of those who coordinate, do research or develop are paid for it, and what share spend their own money, in each country.**

**By situation (question 1)**

| Answer | Effect |
|---|---|
| I take part regularly · now and then | Questions in the present tense; at the end, “What holds you back or would make you leave citizen science?” |
| I took part just once · I'm taking a break · I've stopped | Questions in the past tense (“when you took part”); at the end, “Why did you leave citizen science?” |

## General rules

- **One question per screen**, in 8 sections each with an intro screen, plus the results section. At the end of each section, except the last, the section summary (“[Section]: your answers and everyone else's”) compares the answers with everyone else's and adds a fun fact. In the block by role, the comparison is with people in the same role.
- **Block by role.** People see the block for their main role (question 2) and then the block for each of the other roles they ticked (question 3). Anyone who only chooses “I'd rather describe it” sees no block. In the blocks for secondary roles, people are asked to think of “the project in which you have this role”.
- **Control group.** 15% of people, at random, do not see the section summaries and still receive the final portrait.
- **Present and past.** Question 1 (*situacion*) sets the tense for the whole survey; nobody sees the two mixed.
  - **Experience questions** (role, topics, phases, hours, who decides, pay, tools, block by role…): in the present tense for those who take part; in the past tense for those who took part once, are taking a break or have stopped, referring to “when you took part” or “before the break”.
  - **Opinion questions** (which impact matters most, what kind of project they prefer, what AI will do, which ethical aspects matter, institutional support): always in the present tense, for everyone.
  - **Who you are today** (age, education, employment status): always in the present tense.
  - Those who are taking a break or have stopped see *porque* instead of *frena*, and answer for their most recent situation: if they used to be paid and at the end did it in their free time, the latter counts.
  - **In the results:** the sector headlines are calculated with those who take part now; those who stopped are analysed separately. Their answers are recollections, and the report says so.
- **Why a block appears.** The blocks by role are the only conditional sections, so their intro screen says which answer makes them appear, using the text of the option chosen: “You are seeing this section because you chose “I coordinate projects” as your main role.” or “You are seeing this section because you ticked “I do research” among your other roles.” “Work and money” does not carry it: it always appears and only its questions change.
- **“Your project”.** The sections that ask about a specific project (Governance and the volunteering, coordination and research blocks) say so on their intro screen: “Think of your main project: the one that takes most of your time now.” or, in the past tense, “Think of the last project you took part in. If there were several, the one that took most of your time.”
- **Order of the options.** Long lists with no natural order, in random order for each person; demographic ones, in alphabetical order; scales, in their own order.
- **“I'd rather describe it in my own words”** replaces every “Other” and opens a text field. Those texts are never published.
- **Buttons and scrolling.** “Back”, “OK” and “Skip question” sit just below the question, not at the foot of the screen. If the content does not fit, they stay fixed at the bottom and a “More below” arrow appears to show that there are more options. On short screens, everything is shown more compactly to avoid scrolling.

---

## 0. Before you start

Information and consent screen, with the full information in an expandable panel and two mandatory checkboxes: “I am 18 or over” and “I have read the information and agree to take part”.

- **Who is responsible for the survey:** Fundación Ibercivis. Contact: info@ibercivis.es [name of the contact person missing].
- **Why:** to understand the state of citizen science worldwide: who does it, under what conditions, what helps it and what holds it back.
- **What we collect:** your answers. We do not ask for your name or email, and we do not store your IP address. Some answers taken together (country, role, age, salary band) could point to one person, so we treat them as personal data and protect them. Remember that you can skip these questions.
- **Who has access:** the Ibercivis research team.
- **Open data:** the results and the anonymised data will be published openly 2 months after the survey closes (CC BY 4.0 licence). No identifiable individual response, and none of the text you write, is ever published.
- **Retention:** the raw data are deleted 12 months after the survey closes.
- **Your rights:** you can leave or withdraw your consent at any time, without affecting what has already been processed. When you finish the survey you will receive a code with which you can ask for your response to be deleted, until the anonymised data are published. With that code you can exercise your rights of access, rectification, erasure, restriction and portability by writing to ethics@ibercivis.es. You can also lodge a complaint with the competent data protection authority.
- **Legal and ethical basis:** consent (Art. 6(1)(a) GDPR), for research purposes. Approved by [ethics committee, reference].

# Common core

## 1. About you

*Intro:* “We start with the basics: whether you take part now, what you do, since when and from where.”

| # | id | Question | Help | Type | Options |
|---|---|---|---|---|---|
| 1 | situacion | What is your situation in citizen science right now? | Think of the last year. If you are not taking part now, we will ask about when you did. | Single | I take part regularly · I take part now and then · I took part just once · I'm taking a break and plan to return · I've stopped | “I took part just once”, “break” and “I've stopped” trigger the past tense. Allows continuity to be compared with population studies (West et al. 2021; Pateman et al. 2021) |
| 2 | rol | What is your main role in citizen science? *(past: What was…?)* | If you have several, choose the one that takes most of your time *(past: took)*. We will ask about the others next. | Single | I coordinate projects · I do research · I take part as a volunteer · Technology and development · Education and outreach · Public administration or funding · I'd rather describe it *(in the past tense: I coordinated, I did research, I took part…)* |
| 3 | otrosroles | Do you have other roles in citizen science? *(past: Did you have…?)* | Besides your main one. For each role you tick you will see about 5 more questions on it. | Multiple | The same roles minus the main one · I'd rather describe it · None, just the main one (exclusive) |
| 4 | pago | Are you paid for what you do in citizen science? *(past: Were you paid for what you did…?)* | This applies to any role. If you are paid for your work and also take part in other projects on your own, choose one of the first two. | Single | 1 Yes, it's my main job · 2 Yes, it's part of my job · 3 Sometimes: through grants, short contracts or commissions · 4 No, I do it in my free time · 5 No, and I also spend my own money · Prefer not to say *(in the past tense: it was, I did it, I spent)* |
| 4b | porcentaje | What share of your working time do you spend on citizen science? *(past: did you spend)* | Roughly, in a normal year. | Slider 5–100%, in steps of 5, no initial value | **New.** Only if the answer to *pago* is 2 (“part of my job”) or 3 (“sometimes”). Allows the total salary to be read alongside the real weight of citizen science in that job |
| 5 | anios | How long have you been doing citizen science? *(past: How long did you do…?)* | Even if there were breaks. | Single | Less than 1 year · 1 to 3 years · 3 to 5 years · 5 to 10 years · 10 to 20 years · 20 to 30 years · More than 30 years |
| 6 | pais | Where do you take part from? *(past: did you take part)* | Pick your country on the map or search for it. It lets us compare you with your country and show the salary bands in your currency. | Map + search box | List of countries |

## 2. Your activity

*Intro:* “What you work on, in which part of the research, and how much time you give it.”

| # | id | Question | Help | Type | Options |
|---|---|---|---|---|---|
| 7 | temas | What topics are your projects about? *(past: were)* | Choose as many as you like. If one is missing, type it and press Enter. | Multiple + search box | The 14 PPSR Core areas from v4 |
| 8 | fases | Which phases of projects do you take part in? *(past: did you take part in)* | In any of your projects. | Multiple | Identifying or refining the research question · Designing the method · Collecting data · Analysing the data · Interpreting the results · Communicating the results · None of these (exclusive) |
| 9 | horas | How much time do you spend on citizen science? *(past: did you spend)* | On average, adding up all your projects. | Single | A few times a year · A few hours a month · A few hours a week · About half-time · Full-time or more |
| 10 | publica | Have you ever been an author of a peer-reviewed scientific publication that came out of a citizen science project? | As an author, not in the acknowledgements. | Single | Yes, one · Yes, several · No, but I appear in the acknowledgements or under a group name (e.g. “Volunteers of X”) · No · I don't know |

## 3. Why you do it

*Intro:* “A love of science? A wish to change things? What drives you.”

| # | id | Question | Help | Type | Options | Logic |
|---|---|---|---|---|---|---|
| 11 | motivos | What motivates you to do citizen science? *(past: motivated)* | Choose all that apply. | Multiple | List of 17 (below) · I'd rather describe it | |
| 12 | motivo3 | Of those you ticked, which matter most? | Choose up to three, in order. The first is the one that really keeps you going *(past: kept you going)*. | Tap to rank (max. 3) | Those ticked in *motivos* | Only if 2 or more were ticked. Replaces “keeping just one”: the first is the main motivation |
| 13 | impacto | Which impact of citizen science matters most to you? | Pick them in order, from most to least. You can stop whenever you like. If you make a mistake, tap one again to remove it or press “Start again”. | Tap to rank | **Scientific:** creating new knowledge · **Educational:** people learning and understanding · **Social:** improving the life of a community · **Political:** influencing laws and public decisions · **Environmental:** protecting nature | **New.** Random initial order |
| 14 | logrado | What impact has your project really had? *(past: did your project really have)* | In the project you take part in most. Choose all that apply. | Multiple | Scientific · Educational · Social · Political · Environmental (with the same descriptions) · None yet (exclusive) · I don't know (exclusive) | **New.** Same list as *impacto*, to compare what people seek with what is achieved |

**New question types**

- **Tap to rank.** Each tap puts the next number (1, 2, 3…) on the option. Tapping an option that already has a number removes it and the later ones move up one place. The “Start again” link clears all the numbers. The order is saved as far as the person got, and the question counts as answered from the first one. With the keyboard: Tab and Enter. It is used in four places, always with the same gesture: *motivo3* (up to 3), *impacto* (5), *etica* (up to 3) and *dificil* (up to 3). People are never asked to rank fully a list of more than five options.
- **This or that.** Two large cards, each with a simple drawing and a sentence; the person taps one. Below, a link for those who do not want to choose. It is used in *prefiere*.
- The barriers (*frena*, *porque*) keep their checkboxes: there are 17 options and this way they can be compared with other studies.

**Motivations (17)**, one per dimension of Maite's item bank. It is an inventory, not a scale.

Contributing to science (M01–M09) · I'm interested in the topic (M10–M13) · Curiosity and discovering things (M14–M17) · Learning new things (M18–M26) · Helping other people and society (M27–M34) · Protecting nature and the environment (M35–M41) · Meeting people and feeling part of a community (M42–M50) · Having fun (M51–M54) · Switching off and feeling good (M55–M57, M69–M71) · Being outdoors (M58–M59) · Challenging myself (M61–M68) · Seeing my statistics, challenges or competing (M79–M80) · Having my contribution recognised (M74–M77) · Growing in my profession or studies (M81–M83) · Sharing what I know and teaching (M84–M87) · Influencing public decisions or giving my community a voice (M88–M89) · Improving my neighbourhood, my health or my surroundings (M41, M96)

## 4. Governance

*Intro:* “Some projects are born inside an institution and others outside. Who decides in yours, and how much does it matter to you?”

| # | id | Question | Help | Type | Options |
|---|---|---|---|---|---|
| 15 | prefiere | What kind of project do you prefer? | Choose one of the two cards. | This or that | **Top-down:** it starts inside an institution (a university, a research centre, a public body…) and people join in. · **Bottom-up:** it starts outside institutions: in a community, an association or a group of people who organise themselves. What sets them apart is where the project starts, not whether there is scientific knowledge: a bottom-up project may already have experts in it. · Below, a link “I don't mind, it depends on the project” |
| 16 | decide | In your project, can everyone who is part of it have a say in the important decisions? *(past: could… was)* | In the project you take part in most. Decisions such as what is researched, how it is done or what is done with the results. | Single | Yes, through established mechanisms: assemblies, votes, an open committee… · Yes, but informally · People are consulted, but a small group decides · No, a small group decides · I don't know |
| 17 | influir | How much does it matter to you to be able to influence the direction of the project? *(past: did it matter)* | | Single | A lot · Quite a lot · A little · Not at all, I'd rather others decide |

It does not set “scientific team” against “participants”, because one person can be both: it asks whether governance is shared. Crossing *decide* × *influir* shows how many people want a voice and do not have one, and how many are comfortable not deciding.

## 5. Block by your role

Each person sees the block for their main role and then the block for each of their other roles. Every question has a past-tense version for those who took part once, are taking a break or have stopped.

### 5A. I take part as a volunteer — “Your experience as a volunteer”

| id | Question | Help | Type | Options |
|---|---|---|---|---|
| modo | How do you like to take part? | All three are optional. | Three on one screen | Where: From home, on a computer or phone · Outdoors or in the field · Both. With whom: On my own · In a group · Both. At what pace: In one-off activities (bioblitzes, events…) · On an ongoing basis · Both |
| propio | Do you feel the project is yours? | In the project you take part in most. | Single | Yes, I feel it is my own · Partly · No, I feel I am helping with someone else's project |
| trato | How do you feel the project's organising team treats you? | | Single | As a colleague · As a collaborator · As free labour · I have no contact with the team |
| retorno | Do you know what has happened to the data or work you contributed? | | Single | Yes, I have seen concrete results · Somewhat, I have been told in passing · No, I have never been told · Not applicable to me |
| metodo | Could you explain how the reliability of your project's data is checked? | | Single | Yes, in detail · In broad terms · Not really · No, and I would like to know · No, and I don't need to |
| seinforma | How often do you keep up with research? *(past: did you keep up)* | Choose a frequency for each type of source. All are optional. | Five on one screen | For each source: Never · A few times a year · Every month · Every week. Sources: Articles in scientific journals · Articles in popular science magazines · Popular science books · Popular science podcasts · Popular science documentaries |

*seinforma* replaces *lee* (“Do you read scientific articles?”). The scientific journals row keeps the v5 data point and is the one used in the comparison and in the portrait. The option “I try, but they are paywalled, too technical or not in my language” is lost.

### 5B. I coordinate projects — “Inside your project”

| id | Question | Help | Type | Options |
|---|---|---|---|---|
| origen | How did your project begin? | The project you spend most time on. | Single | Top-down: it began inside an institution (university, research centre, public body…) · Bottom-up: it began outside institutions, in a community, an association or a group of people · An institution and a community or association started it together |
| financia | Where does the project's money come from? | Choose all that apply. | Multiple | National or regional public funds · European or international funds · Foundations or donations · Business or sponsorship · My institution's own budget · Fees or contributions from participants · It has no funding (exclusive) |
| horizonte | Until when is the funding secured? | | Single | Less than 1 year · 1 to 3 years · More than 3 years · It is stable and does not depend on calls for proposals · There is no funding · I don't know |
| tamano | How many people take part in the project? | Roughly. | Single | Fewer than 50 · 50 to 500 · 500 to 5,000 · More than 5,000 · I don't know |
| abiertos | Are the project's data open? | | Single | Yes, anyone can download them · Only in part or on request · No, they belong to the project only · I don't know |
| consiente | Does your project ask participants for consent? | For example, a text they accept before starting. | Single | Yes, informed consent · Only the platform's terms of use · It asks for nothing · I don't know | **New.** A factual question on ethics: according to Rasmussen and Cooper (2019), only 5% of projects have anything equivalent to informed consent |
| codigoetico | Does your project have a code of ethics? *(past: Did your project have)* | | Single | Yes · In preparation · No · I don't know | **New in v6.** Proposed by Maite; the options are ours |

### 5C. I do research — “Doing research with the public”

| id | Question | Help | Type | Options |
|---|---|---|---|---|
| confia | Do you trust the data contributed by the public? | To use them in your research. | Single | Yes, like any other data that can be validated · Not in general, only for some uses · No |
| credito | When you publish results, how are participants credited? | Choose all that apply. | Multiple | As co-authors · Under a group name (e.g. “Volunteers of X”) · In the acknowledgements · I use CRediT or similar criteria · They are not mentioned (exclusive) · I have not published yet (exclusive) |
| carrera | How does citizen science count in your academic career? | | Single | It helps me · It neither helps nor harms · It takes time away from what does count · It harms me · I don't have an academic career |
| abiertos | Are your project's data open? | | Single | Same as in 5B |
| dificil | What is hardest about doing research with citizen science? | Choose up to three, in order. | Tap to rank (max. 3) | Getting funding · Keeping people involved · Getting data of the quality needed · Getting reviewers and colleagues to trust it · Ethical and legal management · Giving the community the time it requires · Doing it when it does not count for my career |

### 5D. Technology and development — “What you build”

| id | Question | Help | Type | Options |
|---|---|---|---|---|
| construyes | What do you build for citizen science? | Choose all that apply. | Multiple | Mobile apps · Web platforms · Sensors or hardware · Data analysis or AI models · Data infrastructure · I'd rather describe it |
| licencia | Is what you build open source? | | Single | Yes, all of it · Part of it · No · It's not up to me |
| estandar | Do you use data standards? | For example, PPSR Core or Darwin Core. | Single | Yes · No, but I know of them · I don't know of them |
| codiseno | Are users involved in the design? | | Single | Yes, from the start · We consult them during development · They only test the result · No |
| mantiene | When the funding ends, who maintains the tool? | | Single | The institution · The community or volunteers · Me, on my own · Nobody: it is abandoned · It hasn't happened yet |

### 5E. Education and outreach — “Teaching with citizen science”

| id | Question | Help | Type | Options |
|---|---|---|---|---|
| donde | Where do you use citizen science? | Choose all that apply. | Multiple | Primary education · Secondary education · University · Museum or science centre · Associations or community · Media or social networks · I'd rather describe it |
| curriculo | Is it part of the official curriculum or an extra activity you bring into your classes? | | Single | It is in the curriculum · It is an extra activity in my classes · Both · Not applicable |
| materiales | Do you find suitable projects and materials for your students or audiences? | | Single | Yes, easily · With effort · Hardly ever · I create them myself |
| aprende | Do you check what people learn? | | Single | Yes, systematically · Sometimes · No |
| publicofalta | Which audience is hardest for you to reach? | Optional. | Open text | Max. 200 characters |

### 5F. Public administration or funding — “From public administration or funding”

| id | Question | Help | Type | Options |
|---|---|---|---|---|
| nivel | At what level do you work? | | Single | Local · Regional · National · International · Foundation or private funder |
| usadatos | Does your organisation use citizen science data to make decisions? | | Single | Yes, regularly · Occasionally · No, but we are looking into it · No |
| frenadatos | What holds back their use? | Choose as many as you like. | Multiple | Doubts about quality · They are not official data · Format or access · Legal barriers · Lack of awareness · Lack of staff or time · Nothing (exclusive) |
| convocatoria | Does your organisation have dedicated funding for citizen science? | | Single | Yes, a dedicated funding line · It is covered by general calls · No |
| estrategia | Is there a citizen science strategy or plan at your level? | | Single | Yes, approved · In preparation · No · I don't know |

# Common core (continued)

## 6. Technology, ethics and data

*Intro:* “The tools you use, artificial intelligence and the rules of the game: do they help or hold things back?”

| # | id | Question | Help | Type | Options |
|---|---|---|---|---|---|
| – | stack | What tools do you use? *(past: did you use)* | Tick the ones you use often. If one is missing, type it and press Enter. | Multiple + search box | Same as v4: platforms, data and analysis, sensors and hardware, communication · None (exclusive) |
| – | ia | Do you use artificial intelligence in your citizen science activity? *(past: Did you use)* | For example, assistants like ChatGPT, automatic species recognition or automatic analysis of images and data. | Single | No, never · Occasionally · Every week · Daily · I don't know |
| – | iaopina | What do you think AI will do to citizen science? | | Single | It will help participants · It will make part of people's work unnecessary · Both · It will change little · I don't know |
| – | tecno | In your own case, is technology a help or a barrier to taking part? *(past: was)* | Apps, platforms, sensors, internet connection… | Single (5-point scale) | A great help · More help than barrier · Neither · More barrier than help · A barrier |
| – | etica | Which of these aspects matter most to you in your projects? | Choose up to three, in order of importance. | Tap to rank (max. 3) | The privacy of personal data · Who owns the data and who can use them · That the data are open · That participants' authorship is recognised · The consent of participants · Animal welfare and the impact on nature · Commercial use of research data and results · Link “None in particular” |
| – | eticafreno | Has an ethical or legal issue ever held you back? | For example, data protection, permits or an ethics committee. | Multiple | Yes, I stopped taking part or contributing data · Yes, it delayed or complicated a project · Yes, it prevented a project from going ahead · No, never (exclusive) · I don't know (exclusive) |

## 7. Work and money

*Intro:* “A profession? A vocation? We want to know how much this work pays in each country. In bands, in your currency, and your individual answer is never published.”

| id | Question | Help | Type | Options | Logic |
|---|---|---|---|---|---|
| organizacion | What kind of organisation do you work for? | The one that pays you for your work in citizen science. | Single | Public administration · Research centre · Company · Museum or science centre · NGO or association · Self-employed · University · I'd rather describe it | Only if they are paid (question 4 = 1, 2 or 3) |
| sueldo | Options 1 and 2: What is your approximate gross annual salary? Option 3: How much do you receive a year for citizen science? | Remember: it is anonymous and your answer is never published. 1 and 2: your total salary, even if not all of it comes from citizen science. | Bands by country | 7 bands · I don't know · Prefer not to say | Only if they are paid (question 4 = 1, 2 or 3) |
| sueldo2 | And roughly? More or less than [country median]? | Just an idea, no figures. | Single | Less · About that · More · Prefer not to say | **New.** Only if they choose “Prefer not to say” in *sueldo*. Recovers some of those who decline the band, who tend to be the lowest earners (Jabkowski and Piekut 2023) |
| ingresos | What is your household's approximate annual income? | Remember: it is anonymous and your answer is never published. Gross, adding up everyone who lives with you. It helps us find out who can afford, or wants, to take part without pay. | Bands by country | 7 bands · I don't know · Prefer not to say | Only if they are not paid (question 4 = 4 or 5) |
| justo | Do you think what you are paid is fair? | For the work you do and the country you live in. | Single | Yes, completely · More or less · Not really · Not fair at all · Prefer not to say | Only if they are paid (question 4 = 1, 2 or 3) |
| deberia | Do you think you should be paid for what you do in citizen science? *(past: should have been paid)* | | Single | Yes · Only expenses · No, it would lose its meaning · I don't know | **New.** Only if they are not paid (question 4 = 4 or 5). It is the counterpart of *justo* for those who are not paid |
| apoyo | Do the institutions in your country support citizen science? | Government, universities, funders. | Single | Yes, with a strategy and funding · Somewhat, now and then · Little or not at all · I don't know | |

What is seen here depends on question 4 (“Are you paid for what you do in citizen science?”). Nobody sees two questions asking for figures. The salary and income questions have an expandable box below them with a “?”: “This question is voluntary. Why do we ask it?”. It explains what the data are for (how much this work pays in each country; who can afford or wants to take part even without pay), that only results for large groups are published, and that it can be skipped with “Skip question” or “Prefer not to say” with no consequences. **Bands:** defined once in international dollars (PPP): less than 10,000 · 10,000–20,000 · 20,000–35,000 · 35,000–50,000 · 50,000–75,000 · 75,000–100,000 · more than 100,000. They are converted into the country's currency with its purchasing power parity factor and rounded; the person can switch to USD. The band index is stored. The portrait compares salary only with the person's own country and only with 30 responses or more.

## 8. To finish

*Intro:* “What holds you back, how you see things and a few details about you.”

| id | Question | Help | Type | Options | Logic |
|---|---|---|---|---|---|
| frena | What holds you back or would make you leave citizen science? | Choose as many as you like. | Multiple | List of barriers (17, below) · The project or the funding coming to an end · I'd rather describe it · Nothing, I don't plan to leave (exclusive) | Only if they take part |
| porque | Why did you leave citizen science? *(break: Why did you take a break from citizen science?)* | Choose as many as you like. | Multiple | List of barriers (17) · The project ended and I didn't find another · I'd rather describe it | Only in past mode |
| futuro | Will you still be doing citizen science in 5 years? *(past: Will you be doing…?)* | Your best guess. | Single | Definitely yes · Probably yes · I don't know · Probably not · Definitely not | |
| feliz | How happy are you with citizen science? *(past: were you)* | With your experience overall. | Slider 0–10, no initial value | “Not happy at all” → “Very happy” | |
| cambiar | If you could change just one thing about citizen science, what would it be? | Optional. One sentence is enough. | Open text | Max. 500 characters | Not published |
| perfil | A few more details about you | All are optional. | Five on one screen | Age: 18–24 · 25–34 · 35–44 · 45–54 · 55–64 · 65 or over · Prefer not to say. Gender: Man · Woman · Non-binary · I'd rather describe it · Prefer not to say. Employment status: Unemployed · Student · Retired · Working full-time · Working part-time · I'd rather describe it · Prefer not to say. Where you live: Large city · Medium-sized or small town · Village or rural area · Prefer not to say. Level of education: Primary or less · Secondary · Vocational or technical training · Bachelor's degree · Master's degree · Doctorate · Prefer not to say | |
| canal | How did you hear about this survey? | It helps us see who we are not reaching. | Single | An association or NGO · A citizen science network or association · A project I take part in · Social media · A mailing list or newsletter · News from a university · News in the media · Someone passed it on to me · I'd rather describe it | |

**Barriers (17).** *frena* in the present tense and *porque* in the past, to compare what holds back those who carry on with what made those who stopped leave. In brackets, Maite's item bank.

Lack of time (A01, A10) · Changes in my life: work, studies, family or moving home (A02–A06, A09) · Health or physical demands (A07, A33) · Tiredness or burnout (A08) · Loss of interest (A11, A12, A17) · Repetitive or boring tasks (A13–A15) · It is not what I expected (A16) · Not being sure I am doing it right (A19–A24) · Problems with the technology or the apps (A26, A27, A29) · It costs me money, equipment or travel (A28, A30, A31) · Not knowing what my data are for or what results there are (A34–A39) · My contribution not being recognised (A40, A41) · Not feeling part of the group (A42–A45) · Poor organisation or lack of support (A46–A50) · Not being able to give my opinion or decide (A50, A57) · Ethical doubts or doubts about how the data are used (A51–A53) · Language (A55)

There are no questions about ethnicity or disability.

## 9. Results

It appears on the welcome screen as the ninth section. On submitting, each person sees:

- **What sets you apart:** four sentences with their least common answers (“18% read scientific articles every month. Like you.”).
- **“Did you like it? Share this survey”:** buttons to copy the link or send it by WhatsApp, LinkedIn, X, Bluesky or email. It shares the survey, not the result.
- **Card to share their result,** as a square or landscape image. It never includes salary, income, age, gender or whether they are paid.
- **Their results, section by section:** an index to jump to each section and the comparisons with everyone else. Their own block is compared with people in the same role, and salary only with their country.
- **PDF download**, which includes the response code.
- **Response code** to request deletion (from ethics@ibercivis.es), and a button to delete the answers from the device.

## Shared footer

A bar with links to the eight pages that accompany the survey (why, privacy, open data, methodology, FAQ, spread the word, legal notice and results) is always visible: on the welcome screen, on every question and on the pages themselves. Their texts are in `paginas_v6.md`.

---

## Count

| Part | Questions |
|---|---|
| Common core, always | 31: situacion, rol, otrosroles, pago, anios, pais, temas, fases, horas, publica, motivos, impacto, logrado, prefiere, decide, influir, stack, ia, iaopina, tecno, etica, eticafreno, sueldo or ingresos, apoyo, frena or porque, futuro, feliz, cambiar, perfil, canal |
| Core, depending on answers | porcentaje, motivo3, organizacion, justo, deberia, sueldo2 |
| Block by role | 7 coordination · 6 volunteering · 5 the others · 0 “I'd rather describe it” |
| Usual total | 37–39 volunteers · 37–42 professionals · between 5 and 7 more for each additional role |

That is about 11 minutes. Decision taken: no cuts. The pilot will measure the real time and how many people drop out midway.

## What you need to know about this draft

- **The new questions are our own wording**: governance, blocks by role, science, technology and ethics. 51 articles were analysed; those on motivations, drop-out and demographics do not cover these topics, and those on governance and ethics support asking about them, but not this particular wording. Governance does link to Maite's item bank (A57, C12–C13) and to Pelacho et al. (2025).
- **The small blocks will yield few responses.** Public administration and technology are minority roles: their blocks will serve as description, not for comparing countries.
- **Detail is lost on motivations and drop-out**, which is what Maite and Fermín were asking for. They should be told.
- `historico/cambios_v5.md` describes the previous proposal; its sections on consent, pages, open data and timetable still apply.

## What changes from v5

It incorporates Maite's suggestions and comments in the working document (13–14/12/2026).

**Applied as proposed:** the wording of *pais*, *fases*, *impacto*, the Governance intro, *propio*, *trato*, *origen*, *dificil*, *curriculo*, *materiales*, *tecno*, *etica* and the consent (responsible body, access, rights). In *tamano*, “Voluntariado y participantes” (“Volunteers and participants”) is removed from the help.

**Applied with changes of our own**

| Proposal | What was done |
|---|---|
| Replace *lee* with *seinforma* (frequency by type of source) | Done, with buttons instead of a slider. The access-barrier option is lost |
| *confia* with two options | Three: “No” is added, so as not to lose the negative answer |
| “I use CRediT or similar criteria” in *credito* | Added; the question becomes multiple choice, because it does not exclude the others |
| “Does your project have a code of ethics?” | Added to the coordination block, with our own options |
| Intros without an either/or (“¿Amor a la ciencia? ¿Ganas de cambiar las cosas?” (“A love of science? A wish to change things?”), “¿Profesión? ¿Vocación?” (“A profession? A vocation?”)) | Done, and in headline T3 too |
| “Señala” or “Elige” (“Pick” or “Choose”) instead of “Toca” (“Tap”) | Done in all the help texts, not only in the three that were marked |
| New options in *canal* | “An association or NGO” and “A citizen science network or association”, without naming organisations; plus the two news options |
| Response code in the PDF | Done: the portrait PDF includes it |
| Not using the verb “encajar” (“to fit in”) | Done throughout the prototype and the pages: “tus respuestas y las del resto” (“your answers and everyone else's”) in the section summaries and “tu perfil respecto al resto” (“your profile compared with the rest”) on the welcome screen, the final screen and the dissemination texts |

**Not applied**

| Proposal | Why |
|---|---|
| Remove “until the anonymised data are published” from the right to deletion | After publication the response can no longer be located; Privacy and the FAQ say so too |
| “Participé alguna vez” (“I took part at some point”) instead of “una sola vez” (“just once”) | It overlaps with “Lo he dejado” (“I've stopped”); “una sola vez” is kept everywhere |
| Deletion of “Household income” from the flow for those who are not paid | It looks accidental; the question is kept. **Confirm with Maite** |
| Remove “Foundation or private funder” from *nivel* | The role includes funding; it is kept and the block is renamed “From public administration or funding” |

## Pending

- **Dissemination:** besides associations and platforms, the media (in a comparable survey, 43% of responses came from a press article; Baltes and Diehl 2016) and personalised messages. Translate into more than 4 languages if possible.
- Contact person, ethics committee and server for the consent text. Confirm the ethics@ibercivis.es mailbox.
- Fun facts for the new sections and verification of the rest.
- World Bank table for the bands.
- Translations (at least EN, ES, FR, PT; preferably more) and cultural adaptation of “voluntario/a” (“volunteer”).
- Pilot v6 with 10–15 people from 3 or 4 countries, with at least one per role.
