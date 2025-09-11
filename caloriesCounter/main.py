from dataclasses import dataclass

import numpy as np
import matplotlib.pyplot as plt

Calorie_Goal_Limit = 3000
Protein_Goal = 180
Fat_Goal = 80
Carbs_Goal = 300

today = [   ]


@dataclass
class Food:
    name: str
    calories: int
    protein: int
    Fat: int
    Carbs: int



done = False

while not done:
     print("""
        (1) add new food
        (2)Visualise progress
        (Q)Quit
    """)
     choice = input("choose an option: ")

     if choice == "1":
          print("Adding a new food")
          name = input("Name: ")
          calories = int(input("Calories: "))
          protein = int(input("Protein: "))
          Fat = int(input("Fat: "))
          Carbs = int(input("Carbs: ")) 
          Food_item = Food(name, calories, protein, Fat,Carbs)
          print("Successfully added")
          today.append(Food_item)
     elif choice =="2":
          calorie_sum = sum(f.calories for f in today)
          protein_sum = sum(f.protein for f in today)
          Fat_sum = sum(f.Fat for f in today)
          Carbs_sum = sum(f.Carbs for f in today)

          fig, axs = plt.subplots(2,2)
          axs[0,0].pie([protein_sum,Carbs_sum,Fat_sum], labels=["proteins","Carbs","Fats"],autopct="%1.1f%%" )
          axs[0,0].set_title("Macronutrients distribution")
          axs[0,1].bar([0,1,2],[protein_sum,Fat_sum,Carbs_sum], width =0.4)
          axs[0,1].bar([0.5,1.5,2.5],[Protein_Goal,Fat_Goal,Carbs_Goal], width =0.4)
          axs[0,1].set_title("Macronutrients progress")
          axs[1,0].pie([calorie_sum, Calorie_Goal_Limit-calorie_sum], labels=["calories consumed","Calories remaining"],autopct ="%1.1f%%")
          axs[1,0].set_title("calorie Goal progress")
          axs[1,1].plot(list(range(len(today))), np.cumsum([food.calories for food in today]),label ="calories eaten")
          axs[1,1].plot(list(range(len(today))),[Calorie_Goal_Limit] * len(today), label ="calorie goal limit")
          axs[1,1].legend()
          axs[1,1].set_title("calorie goal over time")

          fig.tight_layout()
          plt.show()

     elif choice == "Q":
          done = True
     else:
          print("Invalid choice")
        