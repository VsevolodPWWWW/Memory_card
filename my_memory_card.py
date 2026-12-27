#подключаем библиотеки
from random import shuffle, randint
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QHBoxLayout, QVBoxLayout, QLabel, QMessageBox, QRadioButton, QGroupBox , QButtonGroup

#Вау_это_коммнетарий

#создание приложения и главного окна
app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Memory card')
queston = QLabel('В каком году канал получил "золотую кнопку" от YouTube?')
ans = QLabel('Правильно/Неправильно')
ons = QLabel('Правильный ответ')
button = QPushButton('Ответить')

#группа вариантов ответов
RadioGroupBox = QGroupBox("Варианты ответов")
#группа правильного ответа
AnsGroupBox = QGroupBox('Результат')

AnsGroupBox.hide()
#создаём кнопки и лэйауты
btn_ans1 =  QRadioButton('2005')
btn_ans2 =  QRadioButton('2010')
btn_ans3 =  QRadioButton('2015')
btn_ans4 =  QRadioButton('2020')
layout_main = QVBoxLayout()
layout1 = QHBoxLayout()
layout2 = QVBoxLayout()
layout3 = QVBoxLayout()
layout4 = QVBoxLayout()
answers = [btn_ans1, btn_ans2, btn_ans3, btn_ans4]


RadioGroup = QButtonGroup() 

RadioGroup.addButton(btn_ans1)

RadioGroup.addButton(btn_ans2)

RadioGroup.addButton(btn_ans3)

RadioGroup.addButton(btn_ans4)

class Question():
    def __init__(self,question,right_answer,wrong1,wrong2,wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

spisok_voprosov = []
spisok_voprosov.append(Question('Вопрос1','правильный1','неправильный1','неправильный2','неправильный3'))
spisok_voprosov.append(Question('Вопрос2','правильный2','неправильный4','неправильный5','неправильный6'))
spisok_voprosov.append(Question('Вопрос3','правильный3','неправильный7','неправильный8','неправильный9'))


def show_result():
    RadioGroupBox.hide()
    AnsGroupBox.show()
    button.setText('Следующий вопрос')

def show_question():
    RadioGroupBox.show()
    AnsGroupBox.hide()
    RadioGroup.setExclusive(False)
    btn_ans1.setChecked(False)
    btn_ans2.setChecked(False)
    btn_ans3.setChecked(False)
    btn_ans4.setChecked(False)
    RadioGroup.setExclusive(True)
    button.setText('Ответить')

    


def  start_test():
    if button.text() == "Ответить":
        check_answer()
    else:
        next_question()


        



def ask(q: Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    queston.setText(q.question)
    ons.setText(q.right_answer)
    show_question()


def show_correct(res):
    ans.setText(res)
    show_result()








def check_answer():
    if answers[0].isChecked():
        show_correct('Правильно')
        

    
    else:
        show_correct('Неправильно')
        

def next_question():

    ''' задает случайный вопрос из списка '''

   

    

    cur_question = randint(0, len(spisok_voprosov) - 1)  #
            

    q = spisok_voprosov[cur_question] 

    ask(q) # спросили


        
        
 








#к лэйаутам добавляем виджеты
layout_main.addWidget(queston)
layout_main.addWidget(RadioGroupBox)
layout_main.addWidget(AnsGroupBox)

#к лэйаутам добавляем виджеты и лэйауты
layout4.addWidget(ans)
layout4.addWidget(ons)
layout2.addWidget(btn_ans1)
layout2.addWidget(btn_ans2)
layout3.addWidget(btn_ans3)
layout3.addWidget(btn_ans4)
layout1.addLayout(layout2)
layout1.addLayout(layout3)
#привязываем лэйауты к группам
RadioGroupBox.setLayout(layout1)
AnsGroupBox.setLayout(layout4)
#добавили нужное на главное окно
layout_main.addLayout(layout1)
layout_main.addLayout(layout2)
layout_main.addLayout(layout3)
layout_main.addWidget(button)

button.clicked.connect(start_test)


next_question()




main_win.setLayout(layout_main)
main_win.show()
app.exec_()
