#create a memory card application
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication,QWidget,QHBoxLayout,QVBoxLayout,QGroupBox,QRadioButton,QPushButton,QLabel,QButtonGroup)
from random import randint,shuffle

class Question():
    def __init__(self,question,right_answer,wrong1,wrong2,wrong3):
        self.question = question
        self.right_answer= right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

questions_list = []
questions_list.append(Question('Which planet is known as the Red Planet?','Mars','Earth','Jupiter','Venus'))
questions_list.append(Question('How many days are there in a week?','7','6','5','4'))
questions_list.append(Question('Who is the most powerful character in Demon slayer?','Tanjiro','Nezuko','Zenitsu','Inosuke'))


app = QApplication([])

window = QWidget()
window.setWindowTitle('Memory Card')

btn_OK = QPushButton('Answer')
lb_Question = QLabel('Who is the  isnt the strongest demon slayer character')

RadioGroupBox = QGroupBox('Answer options')
rb_1 = QRadioButton('Giyu')
rb_2 = QRadioButton('Tanjiro')
rb_3 = QRadioButton('Muzan')
rb_4 = QRadioButton('Zenitsu')

RadioGroup = QButtonGroup()
RadioGroup.addButton(rb_1)
RadioGroup.addButton(rb_2)
RadioGroup.addButton(rb_3)
RadioGroup.addButton(rb_4)

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()
layout_ans2.addWidget(rb_1)
layout_ans2.addWidget(rb_2)
layout_ans3.addWidget(rb_3)
layout_ans3.addWidget(rb_4)


layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)

RadioGroupBox.setLayout(layout_ans1)

AnsGroupBox = QGroupBox('Test result')
lb_Result = QLabel('You are correct')
lb_Correct = QLabel('Muzan isnt the strongest demon slayer character')

layout_res = QVBoxLayout()
layout_res.addWidget(lb_Result,alignment=(Qt.AlignLeft | Qt.AlignTop))
layout_res.addWidget(lb_Correct, alignment=Qt.AlignHCenter, stretch=2)
AnsGroupBox.setLayout(layout_res)

layout_line1 = QHBoxLayout()
layout_line2 = QHBoxLayout()
layout_line3 = QHBoxLayout()

layout_line1.addWidget(lb_Question,alignment=(Qt.AlignHCenter | Qt.AlignVCenter))
layout_line2.addWidget(RadioGroupBox)
layout_line2.addWidget(AnsGroupBox)
AnsGroupBox.hide()

layout_line1.addWidget(lb_Question,  alignment = (Qt.AlignHCenter  | Qt.AlignVCenter))
layout_line2.addWidget(RadioGroupBox)
layout_line2.addWidget(AnsGroupBox)
AnsGroupBox.hide()

layout_line3.addStretch(1)
layout_line3.addWidget(btn_OK, stretch=2)
layout_line3.addStretch(1)

layout_card = QVBoxLayout()

layout_card.addLayout(layout_line1,stretch=2)
layout_card.addLayout(layout_line2,stretch=8)
layout_card.addStretch(1)
layout_card.addLayout(layout_line3, stretch=1)
layout_card.addStretch(1)
layout_card.setSpacing(5)

def show_result():
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_OK.setText('Next Question')

def show_question():
    RadioGroupBox.show()
    AnsGroupBox.hide()
    btn_OK.setText('Answer')
    RadioGroup.setExclusive(False)
    rb_1.setChecked(False)
    rb_2.setChecked(False)
    rb_3.setChecked(True)
    rb_4.setChecked(False)
    RadioGroup.setExclusive(True)

answers = [rb_1,rb_2,rb_3,rb_4]

def ask(q: Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    lb_Question.setText(q.question)
    lb_Correct.setText(q.right_answer)
    show_question()

def show_correct(res):
    lb_Result.setText(res)
    show_result()

def check_answers():
    if answers[0].isChecked():
        show_correct('Corect!')
        window.score +=1
        print("Stastics\n-Total questions:", window.total,'\n-Right answers:', window.score)
        print('Rating: ',(window.score/window.total*100),'%')
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            show_correct('Incorrect!')
            print('Rating: ',(window.score/window.total*100),'%')

def next_question():
    window.total += 1
    print("Stastistics\n-Total questions:", window.total,'\n-Right answers:', window.score)
    cur_question = randint(0,len(questions_list) - 1)
    q = questions_list[cur_question]
    ask(q)
    
def click_OK():
    if btn_OK.text() == 'Answer':
        check_answers()
    else:
        next_question()

window = QWidget()
window.setLayout(layout_card)
window.setWindowTitle('Memory Card')
window.score = 0
window.total = 0 

btn_OK.clicked.connect(click_OK)
next_question()
window.resize(400,300)
window.show()
app.exec()