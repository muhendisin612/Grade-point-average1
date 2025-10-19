#GPA colculation program

#enter the number of lessons from the user
numberoflessons=int(input("How many course grades will you see?"))
sum=0

#take notes
for i in range(1,numberoflessons+1):
 note=float(input(f"{i},ders notunu gir:"))
 sum+=note
 #calculate the average
average=sum/numberoflessons

#status check
if average>= 50:
    print(f"\naverage:{average:.2f} you passed")
else:
  print(f"\naverage:{average:.2f} you stayed")

    
