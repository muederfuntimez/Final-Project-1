from PyQt6.QtWidgets import *
from gui1 import *
import csv

class Logic(QMainWindow, Ui_Gradegui):
    def __init__(self):
        """
        Initializes the GUI as set up in gui1.py, then connects to all the functions based on input received
        """
        super().__init__()
        self.setupUi(self)

        self.num_attempts.valueChanged.connect(self.attempts_appear)

        self.score_enter.clicked.connect(lambda : self.submission())


    def attempts_appear(self, value):
        """
        Function to make attempts appear based on what number num_attempts is.

        :param value: value of num_attempts.
        """

        if value == 1:

            self.score_2_label.setEnabled(False)
            self.score_2_input.setEnabled(False)
            self.score_3_label.setEnabled(False)
            self.score_3_input.setEnabled(False)
            self.score_4_label.setEnabled(False)
            self.score_4_input.setEnabled(False)

        elif value == 2:

            self.score_2_label.setEnabled(True)
            self.score_2_input.setEnabled(True)
            self.score_3_label.setEnabled(False)
            self.score_3_input.setEnabled(False)
            self.score_4_label.setEnabled(False)
            self.score_4_input.setEnabled(False)

        elif value == 3:

            self.score_2_label.setEnabled(True)
            self.score_2_input.setEnabled(True)
            self.score_3_label.setEnabled(True)
            self.score_3_input.setEnabled(True)
            self.score_4_label.setEnabled(False)
            self.score_4_input.setEnabled(False)

        elif value == 4:

            self.score_2_label.setEnabled(True)
            self.score_2_input.setEnabled(True)
            self.score_3_label.setEnabled(True)
            self.score_3_input.setEnabled(True)
            self.score_4_label.setEnabled(True)
            self.score_4_input.setEnabled(True)

    def submission(self):
        """
        Function to make submission based on input received,
        Within the try function, all of the input is scanned, if the
        input is not to the code's liking, it will raise an error message,
        the except handles any of the errors that occur due to a valueError
        that isn't raised by non-ideal but harmless code.
        """
        score1 = 0
        score2 = 0
        score3 = 0
        score4 = 0

        student_name = str(self.student_name_input.toPlainText())
        if student_name.strip() == "":
            student_name = "ANONYMOUS"

        try:
            if self.num_attempts.value() == 1:
                final_score = int(self.score_1_input.toPlainText())
                if final_score < 0 or final_score > 100:
                    raise ValueError

            elif self.num_attempts.value() == 2:

                score1 = int(self.score_1_input.toPlainText())
                score2 = int(self.score_2_input.toPlainText())
                final_score = (score1 + score2)/2
                if score1 < 0 or score1 > 100 or score2 < 0 or score2 > 100:
                    raise ValueError

            elif self.num_attempts.value() == 3:
                score1 = int(self.score_1_input.toPlainText())
                score2 = int(self.score_2_input.toPlainText())
                score3 = int(self.score_3_input.toPlainText())
                final_score = (score1 + score2 + score3)/3
                if score1 < 0 or score1 > 100 or score2 < 0 or score2 > 100 or score3 < 0 or score3 > 100:
                    raise ValueError

            elif self.num_attempts.value() == 4:
                score1 = int(self.score_1_input.toPlainText())
                score2 = int(self.score_2_input.toPlainText())
                score3 = int(self.score_3_input.toPlainText())
                score4 = int(self.score_4_input.toPlainText())
                final_score = (score1 + score2 + score3 + score4)/4
                if score1 < 0 or score1 > 100 or score2 < 0 or score2 > 100 or score3 < 0 or score3 > 100 or score4 < 0 or score4 > 100:
                    raise ValueError

            output_file = "data.csv"

            with open(output_file, "a", newline='') as csvfile:
                """
                Sends all of the data from the code into the data.csv file, if there is none created,
                it will make one.
                """
                content = csv.writer(csvfile)

                content.writerow([student_name, score1, score2, score3, score4, final_score])

            """
            Prompts Success Message
            """
            self.label.setFont(QtGui.QFont("Times New Roman", 9))
            self.label.setText("Information successfully submitted!")
            self.label.setStyleSheet("color: green")



        except ValueError:
            """
            Prompts Error Message
            """
            self.label.setFont(QtGui.QFont("Times New Roman", 9))
            self.label.setText("Please Enter a valid number (0-100)")
            self.label.setStyleSheet("color: red")







