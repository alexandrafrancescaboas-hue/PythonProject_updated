import random
from otree.api import *

# Question Pools
# Pool A (4 open questions with high mental load, we pick 1 question randomly)
# Pool B (6 scenario questions with lower cognitive load, we pick 2 randomly)
# Pool B Alternative (2 alternative scenarios included in the random pick; if one alternative is picked, the other cannot be picked)

POOL_B_NORMAL = [
    "You apply for a loan, and the loan is automatically rejected.<br><br><strong>What information would you want to challenge or accept this decision?</strong>",
    "You are a student and have just submitted your thesis. The university checks your work with an automated tool for plagiarism and AI usage. The tool determines that most of your text is AI-generated. You may therefore be expelled and unable to complete your studies.<br><br><strong>What information would you want to challenge or accept this decision?</strong>",
    "The office where you work catches fire. Like many of your colleagues, you suffer minor burns and have trouble breathing. In the hospital, your injuries are classified as non-life-threatening by an automated triage system. You must wait several hours for treatment.<br><br><strong>What information would you want to challenge or accept this decision?</strong>",
    "You have been sentenced to prison and are at the end of your sentence. Since you meet all requirements for early release, you apply for it. The automated system reviewing your application determines you are highly likely to reoffend and should not be released early.<br><br><strong>What information would you want to challenge or accept this decision?</strong>",
    "You use a wheelchair and apply online for a new job. Instead of a cover letter and CV, your prospective employer asks for a video presentation. The video is automatically evaluated to see if you are a suitable candidate. You meet all the requirements and completed additional training last year that makes you highly suitable. After submitting the video, you receive a rejection within minutes. Seeing your wheelchair in the video, you wonder if it influenced the decision.<br><br><strong>What information would you want to challenge or accept this decision?</strong>",
    "You are at the airport with your family, ready for a long-awaited vacation. During security, you are pulled aside. You are suspected of terrorism because an automated facial recognition system misinterpreted your nervousness as aggression. It takes hours to clarify. You and your family miss your flight and can only travel the next day. Costs for the missed and new flight and hotel are not reimbursed.<br><br><strong>What information would you want to challenge or accept this decision?</strong>"
]

POOL_B_ALTERNATIVES = [
    "You have severe hip pain. After consulting a doctor, surgery with a hip replacement is recommended. However, your health insurance's ADM system decides your situation is not urgent enough.<br><br><strong>What information would you want to challenge or accept this decision?</strong>",
    "Your mother has severe hip pain. After consulting a doctor, surgery with a hip replacement is recommended. However, your health insurance's ADM system decides her situation is not urgent enough.<br><br><strong>What information would you want to give your mother to explain this decision?</strong>"
]

POOL_A = [
    "<strong>What counts as an explanation for you?</strong>",
    "Give an example from your past where you were dissatisfied with an explanation (from a teacher, doctor, bank employee, etc.).<br><br><strong>Which aspects were missing for the explanation to be satisfactory?</strong>",
    "Laws often refer to explanations that make ADM-system decisions understandable.<br><br><strong>Are the information you want in each scenario an explanation for you?</strong>",
    "<strong>Which information do you think does not qualify as an explanation?</strong>"
]


class C(BaseConstants):
    NAME_IN_URL = 'survey_en'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1  # Using separate Page classes instead of repeating a page


# --------------------
# Subsession
# --------------------
class Subsession(BaseSubsession):
    pass


# --------------------
# Group
# --------------------
class Group(BaseGroup):
    pass


class Player(BasePlayer):

    prolific_pid = models.StringField(blank=True)
    prolific_study_id = models.StringField(blank=True)
    prolific_session_id = models.StringField(blank=True)

    # Here is where the answers and the randomly picked 3 questions get stored
    question_1 = models.LongStringField()
    question_2 = models.LongStringField()
    question_3 = models.LongStringField()

    answer_1 = models.LongStringField()
    answer_2 = models.LongStringField()
    answer_3 = models.LongStringField()

    # Page 2: consent given or rejected
    Welcome_and_Consent = models.IntegerField(
        choices=[
            [1, 'Yes'],
            [0, 'No']
        ],
        widget=widgets.RadioSelect,
    )

    # Page 3: understanding questions
    understanding_q1 = models.IntegerField(
        choices=[
            [1, "A human making decisions"],
            [2, "A computer program generating automated decisions"],
            [3, "An algorithm only making predictions"],
            [4, "A database storing decisions"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q2 = models.IntegerField(
        choices=[
            [1, "Weather predictions"],
            [2, "Loan decisions and grading"],
            [3, "Automatically creating websites"],
            [4, "Cooking recipes"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q3 = models.IntegerField(
        choices=[
            [1, "To make decisions that were already made in the past"],
            [2, "To delete new data"],
            [3, "To replace humans"],
            [4, "To encrypt data"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q4 = models.IntegerField(
        choices=[
            [1, "A loan is automatically granted regardless of profile"],
            [2, "A loan is only granted if someone with a similar profile succeeded before"],
            [3, "An ADM system decides randomly"],
            [4, "ADM systems do not learn patterns from the past"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q5 = models.IntegerField(
        choices=[
            [1, "Too little data and models are complex"],
            [2, "Humans interfere with the system"],
            [3, "Trained only once"],
            [4, "Works only at night"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q6 = models.IntegerField(
        choices=[
            [1, "Data stored incorrectly"],
            [2, "Mathematical models are complex"],
            [3, "ADM systems encrypt decisions"],
            [4, "Works only on paper"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q7 = models.IntegerField(
        choices=[
            [1, "Exact function of the database"],
            [2, "Information making decisions understandable"],
            [3, "Other participants’ personal data"],
            [4, "Nothing, as ADM systems remain secret"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q8 = models.IntegerField(
        choices=[
            [1, "To program ADM systems"],
            [2, "To determine what information is needed to accept or challenge decisions"],
            [3, "To analyze mathematical models"],
            [4, "To complete the study without answering questions"]
        ],
        widget=widgets.RadioSelect,
    )

    # Page 7: Additional comments
    additional_comments_text = models.LongStringField(
        blank=True,
        label="Do you have any further thoughts, experiences, or aspects about this topic that you would like to share?"
    )

    ai_tools_used = models.IntegerField(
        choices=[
            [1, 'Yes'],
            [0, 'No']
        ],
        widget=widgets.RadioSelect,
        label="Have you used AI tools like ChatGPT, Google Gemini, Microsoft Copilot, etc.?"
    )
    serious_answers = models.IntegerField(
        choices=[
            [1, 'I answered the survey seriously.'],
            [0, 'I just clicked through, please delete my data.']
        ],
        widget=widgets.RadioSelect,
        label="Please indicate if you participated seriously so we can use your responses for analysis, or if you just clicked through."
    )

    ai_reflects_own_thoughts = models.IntegerField(
        choices=[
            [1, 'Yes'],
            [0, 'No']
        ],
        widget=widgets.RadioSelect,
        label="If you used AI tools: do the generated texts reflect your own thoughts?"
    )

    ai_reflects_own_thoughts_2 = models.StringField(
        choices=['ChatGPT', 'Google Gemini', 'Microsoft Copilot', 'Other'],
        label="If you used AI tools: which AI tools did you use?"
    )

    ai_reflects_own_thoughts_3 = models.StringField(
        choices=['In one of three questions', 'In two of three questions', 'For all questions'],
        label="If you used AI tools: how often did you use them to answer questions?"
    )

    # Page 8: General demographics & AI familiarity/trust
    age_group = models.StringField(
        choices=['18–24', '25–34', '35–44', '45–54', '55–64', '65–74', '74+', 'Prefer not to say'],
        label="Which age group do you belong to?"
    )

    gender = models.StringField(
        choices=['Female', 'Male', 'Non-binary', 'Another identity', 'Prefer not to say'],
        label="How do you describe your gender?"
    )

    current_student = models.IntegerField(
        choices=[
            [1, 'Yes'],
            [0, 'No']
        ],
        widget=widgets.RadioSelect,
        label="Are you currently enrolled at a university?"
    )

    if_student = models.StringField(
        choices=['Bachelor program', 'Master program', 'Doctoral program', 'Other', 'Prefer not to say'],
        label="If enrolled, which program are you currently in?"
    )

    current_vocational_training = models.IntegerField(
        choices=[
            [1, 'Yes'],
            [0, 'No']
        ],
        widget=widgets.RadioSelect,
        label="Are you currently in vocational training?"
    )

    education = models.StringField(
        choices=[
            'Student',
            'Secondary school diploma',
            'High school diploma',
            'Vocational training',
            'Technical diploma',
            'Upper secondary school diploma (Abitur)',
            'Bachelor degree',
            'Master degree',
            'Doctorate',
            'Other',
            'Prefer not to say'
        ],
        label="What is your highest educational qualification?"
    )

    employment = models.StringField(
        choices=[
            'In vocational training',
            'Student',
            'Full-time employed',
            'Part-time employed',
            'Self-employed',
            'Unemployed',
            'Retired',
            'Other',
            'Prefer not to say'
        ],
        label="What is your current employment status?"
    )

    trust_in_adm = models.IntegerField(
        label="How much do you trust that ADM systems contribute positively to decision support?",
        choices=[
            [1, "Very low"],
            [2, "Low"],
            [3, "Neutral"],
            [4, "High"],
            [5, "Very high"]
        ],
        widget=widgets.RadioSelectHorizontal,
    )

    familiarity_with_adm = models.IntegerField(
        label="How familiar are you with ADM systems?",
        choices=[
            [1, "Very low"],
            [2, "Low"],
            [3, "Neutral"],
            [4, "High"],
            [5, "Very high"]
        ],
        widget=widgets.RadioSelectHorizontal,
    )

    usage_ADM = models.IntegerField(
        choices=[
            [1, 'Yes'],
            [0, 'No']
        ],
        widget=widgets.RadioSelect,
        label="Have ADM systems (if known) ever been used to make decisions affecting you?"
    )

    if_usage_ADM = models.StringField(
        choices=[
            'Directly (self)',
            'Indirectly (through others)',
            'Prefer not to say'
        ],
        label="If affected, was it directly (self) or indirectly (through others)?"
    )

    self_usage_ADM = models.IntegerField(
        choices=[
            [1, 'Yes'],
            [0, 'No']
        ],
        widget=widgets.RadioSelect,
        label="Have you ever used ADM systems yourself for decision support?"
    )

    future_ADM = models.IntegerField(
        choices=[
            [1, 'Yes'],
            [0, 'No']
        ],
        widget=widgets.RadioSelect,
        label="Would you like more ADM systems to be used in decision support in the future?"
    )


# Randomly picked questions from all pools & storage
def creating_session(subsession):
    for p in subsession.get_players():

        # --------- Pool A: pick 1 question ---------
        question_a = random.choice(POOL_A)

        # --------- Pool B: pick 2 questions ---------
        pool_b_selected = []

        # Decide whether to pick an alternative question
        include_alt = random.choice([True, False])

        if include_alt:
            # pick ONE alternative question
            alt_question = random.choice(POOL_B_ALTERNATIVES)
            pool_b_selected.append(alt_question)

            # pick ONE normal question (total = 2)
            normal_question = random.choice(POOL_B_NORMAL)
            pool_b_selected.append(normal_question)
        else:
            # pick 2 normal questions
            pool_b_selected = random.sample(POOL_B_NORMAL, 2)

        # --------- Store questions in order ---------
        # Page 6 = Pool A, Page 4 & 5 = Pool B
        p.question_1 = pool_b_selected[0]
        p.question_2 = pool_b_selected[1]
        p.question_3 = question_a
        p.participant.vars['questions'] = pool_b_selected + [question_a]


# --------------------
# Pages
# --------------------
class Welcome(Page):  # page1
    form_model = 'player'
    form_fields = ['Welcome_and_Consent']

    def error_message(self, values):
        if not values['Welcome_and_Consent']:
            return 'Thank you for your interest. Please close your browser now. If you decide to participate later, you can reopen the link.'


class Welcome_and_Consent(Page):  # page2
    pass


class UnderstandingQ(Page):
    form_model = 'player'
    form_fields = [
        'understanding_q1',
        'understanding_q2',
        'understanding_q3',
        'understanding_q4',
        'understanding_q5',
        'understanding_q6',
        'understanding_q7',
        'understanding_q8'
    ]


class Instructions(Page):  # page3
    pass


class Question1(Page):  # page4
    form_model = 'player'
    form_fields = ['answer_1']
    template_name = 'survey/Question.html'

    def vars_for_template(self):
        return dict(
            question_number=1,
            question_text=self.participant.vars['questions'][0],
            answer_field='answer_1'
        )

    def error_message(self, values):
        if len(values['answer_1']) < 10:
            return "Please use more than 10 characters for your answer."


class Question2(Page):  # page5
    form_model = 'player'
    form_fields = ['answer_2']
    template_name = 'survey/Question.html'

    def vars_for_template(self):
        return dict(
            question_number=2,
            question_text=self.participant.vars['questions'][1],
            answer_field='answer_2'
        )

    def error_message(self, values):
        if len(values['answer_2']) < 10:
            return "Please use more than 10 characters for your answer."


class Question3(Page):  # page6
    form_model = 'player'
    form_fields = ['answer_3']
    template_name = 'survey/Question.html'

    def vars_for_template(self):
        return dict(
            question_number=3,
            question_text=self.participant.vars['questions'][2],
            answer_field='answer_3'
        )

    def error_message(self, values):
        if len(values['answer_3']) < 10:
            return "Please use more than 10 characters for your answer."


class Additional_Comments(Page):  # page7
    form_model = 'player'
    form_fields = [
        'ai_tools_used',
        'ai_reflects_own_thoughts',
        'ai_reflects_own_thoughts_2',
        'ai_reflects_own_thoughts_3',
        'additional_comments_text',
        'serious_answers',
    ]


class Demographics(Page):  # page8
    form_model = 'player'
    form_fields = [
        'age_group',
        'gender',
        'current_student',
        'if_student',
        'current_vocational_training',
        'education',
        'employment',
        'trust_in_adm',
        'familiarity_with_adm',
        'usage_ADM',
        'if_usage_ADM',
        'self_usage_ADM',
        'future_ADM',
    ]


class Thank_You(Page):  # page9
    pass


class Finish(Page):  # page10
    def vars_for_template(self):
        return dict(
            prolific_url="https://app.prolific.com/submissions/complete?cc=#ABCD1234"
        )


page_sequence = [
    Welcome,
    Welcome_and_Consent,
    UnderstandingQ,
    Instructions,
    Question1,
    Question2,
    Question3,
    Additional_Comments,
    Demographics,
    Thank_You,
    Finish
]

