x=int(input("Enter the time you want to study="))
sec=x*60

print(f"Total seconds {sec}")
import time
import winsound
import threading
answer=None
def take_inp():
    global answer
    answer=input("Still studying?(type yes)")

while(sec>0):
    print(f"{sec//60:02}:{sec%60:02}")
    time.sleep(1)
    sec-=1
    if(0<x<=10):
        if(sec%300==0 and sec!=x*60 and sec!=0):
            winsound.Beep(1000,500)
            answer=None
            t=threading.Thread(target=take_inp)
            t.start()
            time.sleep(7)
            t.join(timeout=0)
            
        
            if(answer is None):
                winsound.Beep(500,300)
                winsound.Beep(400,300)
                winsound.Beep(300,500)
                print("Padhle beta warna regret karegi!")
            else:
                winsound.Beep(1200,300)
                winsound.Beep(1200,300)
                print("OHOHOHO! Keep going!")
        if(sec==0):
            winsound.Beep(1200, 500)
            winsound.Beep(1400, 500)
            print("Wow… you actually studied? Miracles happen")
            
    elif(10<x<=30):
        if(sec%600==0 and sec!=x*60 and sec!=0):
            winsound.Beep(1000,500)
            answer=None
            t=threading.Thread(target=take_inp)
            t.start()
            time.sleep(7)
            t.join(timeout=0)
            if(answer is None):
                winsound.Beep(500,300)
                winsound.Beep(400,300)
                winsound.Beep(300,500)
                print("Padhle beta or kitna procrastinate kroge?!")
            else:
                winsound.Beep(1200,300)
                winsound.Beep(1200,300)
                print("Ohohohoho! Keep going")
        if(sec==0):
            winsound.Beep(1200, 500)
            winsound.Beep(1400, 500)
            print("Wow… you actually studied? Miracles happen")
    else:
        if(sec%1800==0 and sec!=x*60 and sec!=0):
            winsound.Beep(1000,500)
            answer=None
            t=threading.Thread(target=take_inp)
            t.start()
            time.sleep(7)
            t.join(timeout=0)
            if(answer is None):
                winsound.Beep(500,300)
                winsound.Beep(400,300)
                winsound.Beep(300,500)
                print("Padhle beta warna regret karegi!")
            else:
                winsound.Beep(1200,300)
                winsound.Beep(1200,300)
                print("Good job, bas kuch hardwork aur!")
        if(sec==0):
            winsound.Beep(1200, 500)
            winsound.Beep(1400, 500)
            print("Wow… you actually studied? Miracles happen")
    
