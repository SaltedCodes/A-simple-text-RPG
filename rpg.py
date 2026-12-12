life=0
att=0
defi=0
goal=0
kill=0
win=1
totalround=0
bonus=0
point=0
print("你是一名勇者，每关你将会遇到不同的敌人，同时，你也会获得一定的点数，请合理分配自己的点数，最终击败魔王吧！")
print("提示1：伤害=（攻击-防御），生命值归零，你就会死，敌人也一样！")
print("提示2：如果20回合没有决出胜负，将会进行“斩杀”双方受到等量恰等于双方血量低的那一方的伤害")
print("提示3：如果你在10回合内击败敌人，你将会获得额外0.5点数奖励，如果在5回合内击败敌人，你将会获得额外1点数奖励，努力把通关所用回合数降到最低吧！")
for level in range(1,11):
    if win==0:
        break
    if level == 1:
        print("你遇到了史莱姆！")
        lifee=10
        atte=1
        defe=1
        point+=4
    elif level == 2:
        print("你遇到了普通哥布林！")
        lifee=15
        atte=3
        defe=2
        point+=4
    elif level == 3:
        print("你遇到了森林狼！")
        lifee=20
        atte=5
        defe=3
        point+=4
    elif level == 4:
        print("你遇到了猪人战士！")
        lifee=70
        atte=3
        defe=5
        point+=4
    elif level == 5:
        print("你遇到了健壮哥布林")
        lifee=50
        atte=5
        defe=7
        point+=4
    elif level == 6:
        print("你遇到了刺客！")
        lifee=30
        atte=12
        defe=6
        point+=4
    elif level == 7:
        print("你遇到了钢铁守卫！")
        lifee=20
        atte=5
        defe=22
        point+=4
    elif level == 8:
        print("你遇到了吸血鬼！")
        lifee=60
        atte=10
        defe=2
        point+=4
    elif level == 9:
        print("你遇到了苍黑巨龙！")
        lifee=120
        atte=10
        defe=8
        point+=4
    elif level == 10:
        print("你遇到了终极魔王！")
        lifee=200
        atte=13
        defe=7
        point+=4
    print("敌方属性为",lifee,atte,defe)
    if bonus==1:
        print("你拥有额外奖励0.5个点数！（到达整数后到账）")
    if bonus==2:
        point+=1
        bonus=0
        print("奖励点数到账！")  
    while point>0:
        print("=====================")
        print("当前可用点数为",point)
        print("提示，1点=10生命/1攻击/1防御")
        print("你当前的数值（生命，攻击，防御）",life,att,defi)
        sel=int(input("选择加点数值（1/2/3(生命/攻击/防御)按4直接开始战斗并保留当前点数）"))
        if sel==1:
             use=int(input("输入加点数（整数且不大于可用点数）"))
             if use <= point and use >0:
                 life+=use*10
                 point-=use
             else:
                 print("无效的数值！（或者你的点数不够）")            
        elif sel==2:
             use=int(input("输入加点数（整数且不大于可用点数）"))
             if use <= point and use >0:
                 att+=use
                 point-=use
             else:
                 print("无效的数值！（你的点数不够）")
        elif sel==3:
             use=int(input("输入加点数（整数且不大于可用点数）"))
             if use <= point and use >0:
                 defi+=use
                 point-=use
             else:
                 print("无效的数值！（或者你的点数不够）")
        elif sel==4:
                print("你选择了不加点数，当前点数将会保留到下一关")
                break
        else:
            print("请输入有效选项！")
    print("=====================")
    none=input("战斗即将开始，输入任意字符确认")
    print("=====================")
    roundd=0    
    if life==0:
        print("GG！你没有加生命值！")
        win=0
        break
    else:
        while 1==1:
            roundd+=1
            if roundd==21:
                none=input("=====超过20回合，即将进行斩杀，输入任意字符确认=====")
                kill+=1
                if life>lifee:
                    life-=lifee
                    lifee=0
                    print("=====斩杀！=====")
                    print("对方死亡")
                    print("你目前血量",life)
                    win=1
                    break
                if life<=lifee:                    
                    print("=====斩杀！=====")
                    print("斩杀致死，你输了！")
                    win=0
                    if life==lifee:
                        goal+=1
                    break
            totalround+=1
            print("=====第",roundd,"回合=====")
            if att-defe >=0:
                hurt=att-defe
            else:
                hurt=0
            lifee-=hurt
            print("你造成了",hurt,"伤害！敌方目前血量",lifee)
            if lifee<=0:
                print("你赢了！")
                if roundd<=10 and roundd>5:
                    print("10回合额外点数奖励+0.5")
                    bonus+=1
                elif roundd<=5:
                    print("5回合额外点数奖励+1")
                    point+=1
                win=1
                break
            if atte-defi >=0:
                hurte=atte-defi
            else:
                hurte=0
            life-=hurte
            print("敌方造成了",hurte,"伤害！你目前血量",life)
            if life<=0:
                print("血量归零，你输了！")
                win=0
                break
    print("===============")        
    if win == 0:
        break
    if win == 1:
        goal+=1
if win==0:
    print("你失败了！再接再厉吧！")
    print("在本次冒险中，你一共击败了",goal,"名对手，触发了",kill,"次斩杀,总共经历了",totalround,"回合")
if win==1:
    print("恭喜你完成所有关卡，击败了魔王！你是英雄！")
    print("在本次冒险中，你一共击败了",goal,"名对手,触发了",kill,"次斩杀,总共经历了",totalround,"回合")
     

    
    

    
    
        
