import numpy as np
r = np.array([ 
    [5000, 6500, 7000], 
    [4500, 5500, 6000], 
    [8000, 8500, 9000], 
    [3000, 4000, 4500] 
])

#d) Calculate the difference in revenue between the first and second shows for each screen. 
print(r[::,0:1:]-r[::,1:2:])
#e) Identify all revenue values greater than ₹6000 and display their corresponding screen and show positions. 
for row, col in np.argwhere(r > 6000):
    print(f"Screen {row}, Show {col}")
#f) Identify the screens whose revenue increased by more than ₹1000 between the first and third shows. 
#g) Determine the screen with the highest total revenue and display its revenue records across all shows. 
