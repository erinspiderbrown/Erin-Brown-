"""Hemant fence-jump video, MANUAL style (editor/manual.py): footage and captions only"""
import json
S=lambda t,src,**k: dict(t=t,src=f'src/{src}.mp4',**k)
shots=[
 S(0.0,'jumpb'), S(4.4,'reelA',ss=.2), S(8.25,'run',ss=3.05), S(10.0,'app',ss=.1), S(11.95,'fin',ss=.1), S(14.2,'win',ss=.1),
 dict(t=17.4,src='br/lab1.mp4',ss=6.2,full=True,trans='dots'),
 S(21.05,'reelA',ss=10.1), S(23.95,'long',ss=3.9), S(26.6,'long',ss=9.6), S(30.1,'reelB',ss=2.2), S(32.3,'reelA',ss=3.9),
 dict(t=37.0,src='br/lab2.mp4',ss=1,full=True,trans='dots'),
 S(39.4,'jump',ss=1.35), S(42.95,'night',ss=1.7), S(49.4,'sprint',ss=5), S(53.9,'wide',ss=.2), S(56.05,'app',ss=1), S(58.3,'long',ss=8.0),
]
json.dump(dict(auto_trans=False,face='work/aroll.mov',words='work/words_final.json',duration=63.36,shots=shots,output='out/fence_jump.mp4'),open('plan.json','w'),indent=1)
