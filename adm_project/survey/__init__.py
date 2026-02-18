import random
from otree.api import *


# Question Pools- Pool A (4 open questions with high mental load so we pick 1 question randomly out of this stack)
#               - Pool B (6 Scenario questions with less cognitive load so we pick 2 randomly out of this stack)
#               - Pool B Alternative (2 alternative Scenario which counts in the random pick of Pool in, and if an alternative of Pool B is indeed randomly picked the other alternative can not being picked anymore)

POOL_B_NORMAL = [
    "Sie beantragen einen Kredit, und der Kredit wird automatisch abgelehnt.<br><br><strong> Welche Informationen wünschen Sie sich, um diese Entscheidung anfechten oder akzeptieren zu können?</strong>",
    "Sie sind ein Student und haben gerade Ihre Abschlussarbeit abgegeben. Die Universität überprüft Ihre Arbeit mit einem automatischen Tool auf Plagiate und darauf, ob Sie Ihre Arbeit mit KI geschrieben haben. Das Tool bestimmt, dass der Großteil Ihres Textes KI-generiert ist. Ihnen droht daher, dass Sie der Universität verwiesen werden und Ihr Studium nicht abschließen können.<br><br><strong> Welche Informationen wünschen Sie sich, um diese Entscheidung anfechten oder akzeptieren zu können?</strong>",
    "Das Büro, in dem Sie arbeiten, brennt ab. Ähnlich wie viele Ihrer Kolleg:innen erleiden Sie dabei leichte Verbrennungen und haben Probleme, Luft zu holen. Im Krankenhaus werden Ihre Verletzungen von einem automatischen Triage-System als nicht lebensgefährlich eingestuft. Sie müssen daher einige Stunden auf eine Behandlung warten.<br><br><strong> Welche Informationen wünschen Sie sich, um diese Entscheidung anfechten oder akzeptieren zu können?</strong>",
    "Sie wurden zu einer Gefängnisstrafe verurteilt und sind am Ende Ihrer Haftstrafe. Da Sie alle Auflagen für eine frühere Entlassung erfüllen, beantragen Sie diese. Das automatische System, das Ihren Antrag prüft, bestimmt allerdings, dass Sie mit sehr hoher Wahrscheinlichkeit erneut eine Straftat begehen und daher nicht frühzeitig entlassen werden sollten.<br><br><strong> Welche Informationen wünschen Sie sich, um diese Entscheidung anfechten oder akzeptieren zu können?</strong>",
    "Sie benutzen einen Rollstuhl und bewerben sich online für einen neuen Job. Statt einem Anschreiben und einem Lebenslauf möchte Ihr Wunscharbeitgeber, dass Sie sich per Video vorstellen. Das Video wird dann automatisch darauf ausgewertet, ob Sie ein passender Kandidat für die Stelle sind. Sie erfüllen alle Anforderungen des Arbeitgebers und haben im letzten Jahr eine Fortbildung gemacht, die Sie für diese Stelle besonders geeignet macht. Nachdem Sie das Video abgeschickt haben, erhalten Sie innerhalb von Minuten eine Ablehnung. Da Ihr Rollstuhl im Video zu sehen war, fragen Sie sich, ob dieser etwas mit dieser Entscheidung zu tun haben könnte.<br><br><strong> Welche Informationen wünschen Sie sich, um diese Entscheidung anfechten oder akzeptieren zu können?</strong>",
    "Sie stehen mit Ihrer Familie am Flughafen, bereit in den lang ersehnten Familienurlaub zu starten. Während der Kontrolle werden Sie jedoch herausgezogen. Sie stehen unter Terrorismusverdacht, da ein automatisches Gesichtserkennungssystem ihre Aufregung als Aggression falsch erkannt hat. Bis der Sachverhalt geklärt ist, vergehen Stunden. Sie und Ihre Familie verpassen den Flug und können die Reise erst am nächsten Tag antreten. Die Kosten für den neuen und den versäumten Flug sowie die Übernachtung im Hotel werden Ihnen nicht erstattet.<br><br><strong> Welche Informationen wünschen Sie sich, um diese Entscheidung anfechten oder akzeptieren zu können?</strong>"
]

POOL_B_ALTERNATIVES = [
    "Sie haben starke Schmerzen in Ihrer Hüfte. Nach Rücksprache mit einem Arzt wird Ihnen eine Operation empfohlen, bei der Sie ein künstliches Hüftgelenk erhalten sollen. Das ADM-System Ihrer Krankenkasse entscheidet jedoch, dass Ihre Situation noch nicht dringend genug ist.<br><br><strong>Welche Informationen wünschen Sie sich, um diese Entscheidung anfechten oder akzeptieren zu können?</strong>",

    "Ihre Mutter hat starke Schmerzen in der Hüfte. Nach Rücksprache mit einem Arzt wird ihr eine Operation empfohlen, bei der sie ein künstliches Hüftgelenk erhalten sollen. Das ADM-System Ihrer Krankenkasse entscheidet jedoch, dass ihre Situation noch nicht dringend genug ist.<br><br><strong>Welche Informationen wünschen Sie sich, um Ihrer Mutter diese Entscheidung zu erklären?</strong>"
]

POOL_A = [
    "<strong>Was ist für Sie eine Erklärung?</strong>",
    "Geben Sie ein Beispiel aus Ihrer Vergangenheit, bei der Sie mit einer Erklärung (eines Lehrers, einer Ärztin, einer Bankangestellten o. Ä.) unzufrieden waren.<br><br><strong> Welche Aspekte haben aus Ihrer Sicht gefehlt, damit die Erklärung zufriedenstellend gewesen wäre?</strong>",
    "In Gesetzen wird oft von Erklärungen gesprochen, die die Entscheidungen von ADM-Systemen nachvollziehbar machen sollen.<br><br><strong> Sind die Informationen, die Sie in den einzelnen Szenarien erhalten wollen, für Sie eine Erklärung?</strong>",
    "<strong>Welche der Informationen passen für Sie nicht unter den Begriff einer Erklärung?</strong>"
]


class C(BaseConstants):
    NAME_IN_URL = 'survey'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1  # we use separate Page classes instead of repeating a page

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

#Here is where the answers and the randomly picked 3 questions get stored
    question_1 = models.LongStringField()
    question_2 = models.LongStringField()
    question_3 = models.LongStringField()

    answer_1 = models.LongStringField()
    answer_2 = models.LongStringField()
    answer_3 = models.LongStringField()

    #Page 2: where an consent is either given or rejcted
    Welcome_and_Consent = models.IntegerField(
        choices=[
            [1, 'Ja'],
            [0, 'Nein']
        ],
        widget=widgets.RadioSelect,
    )

#Page3
    understanding_q1 = models.IntegerField(
        choices=[
            [1, "Ein Mensch, der Entscheidungen trifft"],
            [2, "Ein Computerprogramm, das automatisch Entscheidungen generiert"],
            [3, "Ein Algorithmus, der nur Vorhersagen trifft"],
            [4, "Eine Datenbank, die Entscheidungen speichert"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q2 = models.IntegerField(
        choices=[
            [1, "Wettervorhersagen"],
            [2, "Kreditentscheidungen und Notenvergabe"],
            [3, "Webseiten automatisch erstellen"],
            [4, "Rezepte kochen"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q3 = models.IntegerField(
        choices=[
            [1, "Um Entscheidungen zu treffen, die bereits in der Vergangenheit getroffen wurden"],
            [2, "Um neue Daten zu löschen"],
            [3, "Um Menschen zu ersetzen"],
            [4, "Um Daten zu verschlüsseln"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q4 = models.IntegerField(
        choices=[
            [1, "Ein Kredit wird automatisch vergeben, egal wie das Profil aussieht"],
            [2, "Ein Kredit wird nur vergeben, wenn jemand mit ähnlichem Profil in der Vergangenheit erfolgreich war"],
            [3, "Ein ADM-System entscheidet zufällig"],
            [4, "ADM-Systeme lernen keine Muster aus der Vergangenheit"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q5 = models.IntegerField(
        choices=[
            [1, "Sie haben zu wenig Daten und die Modelle sind komplex"],
            [2, "Menschen stören die Systeme"],
            [3, "Sie werden nur einmal trainiert"],
            [4, "Sie arbeiten nur nachts"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q6 = models.IntegerField(
        choices=[
            [1, "Die Daten werden falsch gespeichert"],
            [2, "Die mathematischen Modelle sind komplex"],
            [3, "ADM-Systeme verschlüsseln Entscheidungen"],
            [4, "Sie arbeiten nur auf Papier"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q7 = models.IntegerField(
        choices=[
            [1, "Die genaue Funktionsweise der Datenbank"],
            [2, "Informationen, die Entscheidungen nachvollziehbar machen"],
            [3, "Die persönlichen Daten anderer Teilnehmer:innen"],
            [4, "Nichts, da ADM-Systeme geheim bleiben"]
        ],
        widget=widgets.RadioSelect,
    )

    understanding_q8 = models.IntegerField(
        choices=[
            [1, "Um ADM-Systeme zu programmieren"],
            [2,
             "Um zu bestimmen, welche Informationen sie benötigen, um Entscheidungen akzeptieren oder anfechten zu können"],
            [3, "Um mathematische Modelle zu analysieren"],
            [4, "Um die Studie abzuschließen ohne Fragen zu beantworten"]
        ],
        widget=widgets.RadioSelect,
    )

    #Page7.Additional Comments where we collect additional data about potential AI-usage or other thoughts on the survey itself
    additional_comments_text = models.LongStringField(
        blank=True,
        label="Gibt es noch weitere Gedanken, Erfahrungen oder Aspekte zu diesem Thema, die Sie gerne mit uns teilen möchten?"
    )

    ai_tools_used = models.IntegerField(
        choices=[
            [1, 'Ja'],
            [0, 'Nein']
        ],
        widget=widgets.RadioSelect,
        label="Haben Sie KI-Tools wie z.B. ChatGPT, Google Gemini, Microsoft Copilot etc. benutzt?"
    )
    serious_answers = models.IntegerField(
        choices=[
            [1, 'Ich habe ernsthaft an der Umfrage teilgenommen.'],
            [0, 'Ich habe nur durchgeklickt, bitte löschen Sie meine Daten.']
        ],
        widget=widgets.RadioSelect,
        label="Es wäre sehr hilfreich, wenn Sie uns an dieser Stelle mitteilen könnten, ob Sie die Teilnahme ernsthaft durchgeführt haben, sodass wir Ihre Antworten für unsere wissenschaftliche Auswertung verwenden können, oder ob Sie nur durchgeklickt haben, um sich die Umfrage anzusehen."
    )

    ai_reflects_own_thoughts = models.IntegerField(
        choices=[
            [1, 'Ja'],
            [0, 'Nein']
        ],
        widget=widgets.RadioSelect,
        label="Falls Sie KI-Tools verwendet haben: Spiegeln die generierten Texte Ihre eigenen Gedanken wider?"
    )

    ai_reflects_own_thoughts_2 = models.StringField(
        choices=['ChatGPT', 'Google Gemini', 'Microsoft Copilot', 'Andere'],
        label="Falls Sie KI-Tools verwendet haben: Welche KI-Tools haben Sie verwendet?"
    )

    ai_reflects_own_thoughts_3 = models.StringField(
        choices=['In Einer von drei Fragen', 'In Zwei von drei Fragen', 'Für alle Fragen'],
        label="Falls Sie KI-Tools verwendet haben: Wie häufig haben Sie die KI-Tools zur Beantwortung der Fragen verwendet?"
    )


#Page 8: General Demographics and collecting addtional data on trust, familiarity in/with AI etc.
    age_group = models.StringField(
        choices=['18–24', '25–34', '35–44', '45–54', '55-64', '65-74', '74+' 'Keine Angabe'],
        label= "Welcher Altersgruppe gehören Sie an?"
    )

    gender = models.StringField(
        choices=['Weiblich', 'Männlich', 'Nicht-binär', 'Eine andere Identität', 'Keine Angabe'],
        label="Wie beschreiben Sie Ihr Geschlecht?"
    )

    current_student = models.IntegerField(
        choices=[
            [1, 'Ja'],
            [0, 'Nein']
        ],
        widget=widgets.RadioSelect,
        label="Sind Sie derzeit als Student an einer Universität eingeschrieben?"
    )

    if_student = models.StringField(
        choices=['Bachelorprogramm', 'Masterprogramm', 'Doktorprogramm', 'Andere', 'Keine Angabe'],
        label="Falls Sie an einer Universität eingeschrieben sind, in welchen Studiengang sind Sie momentan eingeschrieben?"
    )

    current_vocational_training = models.IntegerField(
        choices=[
            [1, 'Ja'],
            [0, 'Nein']
        ],
        widget=widgets.RadioSelect,
        label="Befinden Sie sich derzeit in einer Ausbildung?"
    )

    education = models.StringField(
        choices=[
        'Schüler',
        'Hauptschulabschluss',
        'Realschulabschluss',
        'Ausbildung',
        'Fachabitur',
        'Obere Hochschulreife (Abitur)',
        'Bachelorabschluss',
        'Masterabschluss',
        'Doktorgrad',
        'Anderes',
        'Keine Angabe'
        ],
        label="Was ist Ihr höchster Bildungsabschluss?"
    )

    employment = models.StringField(
        choices=[
        'In der Berufsausbildung',
        'Student:in',
        'Vollzeit beschäftigt',
        'Teilzeit beschäftigt',
        'Selbstständig',
        'Arbeitslos',
        'Im Ruhestand',
        'Andere',
        'Keine Angabe'
        ],
        label="Was ist Ihr derzeitiger Beschäftigungsstatus?"
    )

    trust_in_adm = models.IntegerField(
        label="Wie hoch ist Ihr Vertrauen,dass ADM-Systeme positiv zu der Entscheidungsunterstützung beitragen?",
        choices=[
            [1, "Sehr gering"],
            [2, "Gering"],
            [3, "Neutral"],
            [4, "Hoch"],
            [5, "Sehr hoch"]
        ],
        widget=widgets.RadioSelectHorizontal,
    )

    familiarity_with_adm = models.IntegerField(
        label="Wie hoch ist Ihre Vertrautheit mit ADM-Systemen?",
        choices=[
            [1, "Sehr gering"],
            [2, "Gering"],
            [3, "Neutral"],
            [4, "Hoch"],
            [5, "Sehr hoch"]
        ],
        widget=widgets.RadioSelectHorizontal,
    )

    usage_ADM = models.IntegerField(
        choices=[
            [1, 'Ja'],
            [0, 'Nein']
        ],
        widget=widgets.RadioSelect,
        label="Wurden ADM-Systeme (falls Ihnen bekannt) bereits schon einmal zur Entscheidungsfindung genutzt, von der Sie betroffen waren?"
    )

    if_usage_ADM = models.StringField(
        choices=[
        'Direkt (Selbst)',
        'Indirekt (über Dritte)',
        'Keine Angabe'
        ],
        label="Falls Sie bereits schon einmal davon betroffen waren, waren die direkt (Selber) oder indirekt (über Dritte) betroffen?"
    )

    self_usage_ADM = models.IntegerField(
        choices=[
            [1, 'Ja'],
            [0, 'Nein']
        ],
        widget=widgets.RadioSelect,
        label="Haben Sie ADM-Systeme bereits schon einmal selber benutzt zur Entscheidungsunterstützung?"
    )

    future_ADM = models.IntegerField(
        choices=[
            [1, 'Ja'],
            [0, 'Nein']
        ],
        widget=widgets.RadioSelect,
        label="Würden Sie sich in der Zukunft wünschen, dass mehr ADM-Systeme bei der Entscheidungsunterstützung eingesetzt werden?"
    )

# Randomly picked questions from all pool mentioned earlier & storage of them
def creating_session(subsession):
    for p in subsession.get_players():

        # --------- Pool A: pick 1 question ---------
        question_a = random.choice(POOL_A)

        # --------- Pool B: pick 2 questions ---------
        pool_b_selected = []

        # Decide if we pick an alternative question (optional)
        include_alt = random.choice([True, False])

        if include_alt:
            # pick ONE alternative question randomly
            alt_question = random.choice(POOL_B_ALTERNATIVES)
            pool_b_selected.append(alt_question)

            # pick ONE normal question (so total = 2)
            normal_question = random.choice(POOL_B_NORMAL)
            pool_b_selected.append(normal_question)
        else:
            # pick 2 normal questions (no alternatives)
            pool_b_selected = random.sample(POOL_B_NORMAL, 2)

        # --------- Store questions in order ---------
        # Page6 = Pool A, Page4 & Page5 = Pool B
        p.question_1 = pool_b_selected[0]
        p.question_2 = pool_b_selected[1]
        p.question_3 = question_a
        p.participant.vars['questions'] = pool_b_selected +[question_a]


# Session creation
#def creating_session(subsession):
#    for p in subsession.get_players():
#        p.prolific_pid = p.participant.vars.get('PROLIFIC_PID')
#        p.prolific_study_id = p.participant.vars.get('STUDY_ID')
#        p.prolific_session_id = p.participant.vars.get('SESSION_ID')

########################
class Welcome(Page):     #page1
    form_model = 'player'
    form_fields = ['Welcome_and_Consent']

    def error_message(self, values):
        if not values['Welcome_and_Consent']:
            return 'Herzlichen Dank für Ihr Interesse. Bitte schließen Sie einfach jetzt das Browserfenster. Falls Sie sich doch noch entschließen, an der Studie teilzunehmen, können Sie den Link erneut aufrufen.'

class Welcome_and_Consent(Page):       #page2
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

    def vars_for_template(self):
        return dict()

class Instructions(Page):     #page3
    pass

class Question1(Page):   #page4
    form_model = 'player'
    form_fields = ['answer_1']
    template_name = 'survey/Question.html'

    def vars_for_template(self):
        return dict(
            question_number=1,
            question_text=self.participant.vars['questions'][0],
            answer_field='answer_1'  # Pass the field name as string
        )

#    def vars_for_template(self):
#        return dict(
#            question_number=1,
#            question_text=self.player.question_1,
#            answer_field='answer_1'
#        )

    def error_message(self, values):
        if len(values['answer_1']) < 10:
            return "Bitte nutzen Sie mehr als 10 Zeichen, um Ihre Antwort zu schreiben."


class Question2(Page):     #page5
    form_model = 'player'
    form_fields = ['answer_2']
    template_name = 'survey/Question.html'

    def vars_for_template(self):
        return dict(
            question_number=2,
            question_text=self.participant.vars['questions'][1],
            answer_field='answer_2'
        )



#    def vars_for_template(self):
#        return dict(
#            question_number=2,
#            question_text=self.player.question_2,
 #           answer_field='answer_2'
 #       )

    def error_message(self, values):
        if len(values['answer_2']) < 10:
            return "Bitte nutzen Sie mehr als 10 Zeichen, um Ihre Antwort zu schreiben."

class Question3(Page):       #page6
    form_model = 'player'
    form_fields = ['answer_3']
    template_name = 'survey/Question.html'

    def vars_for_template(self):
        return dict(
            question_number=3,
            question_text=self.participant.vars['questions'][2],
            answer_field='answer_3'
        )


#    def vars_for_template(self):
#        return dict(
#            question_number=3,
#            question_text=self.player.question_3,
#            answer_field='answer_3'
#        )

    def error_message(self, values):
        if len(values['answer_3']) < 10:
            return "Bitte nutzen Sie mehr als 10 Zeichen, um Ihre Antwort zu schreiben."

class Additional_Comments(Page):     #page7
    form_model = 'player'
    form_fields = [
        'ai_tools_used',             # the main question (Yes/No)
        'ai_reflects_own_thoughts', # follow-up if True
        'ai_reflects_own_thoughts_2',
        'ai_reflects_own_thoughts_3',
        'additional_comments_text',
        'serious_answers',
    ]


class Demographics(Page):  #page8
    form_model = 'player'
    form_fields = ['age_group',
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


class Thank_You(Page) :  #page9
    pass

class Finish(Page):    #page10
    pass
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
