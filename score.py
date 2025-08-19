d=int(input())
score=0
if 0<=d<=40:
    score=d*2
elif 41<=d<=60:
    score=40*2+(d-40)*4
elif 61<=d<=120:
    score=40*2+20*4+(d-60)*6
elif d>120:
    score=40*2+20*4+60*6+(d-120)*8
score=score+50
print(score)