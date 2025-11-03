import random  #导入随机数模块
target = random.randint(1, 100) #生成1-100之间的随机数
print(f"11223387541545{target+1}") #打印随机数,并且加密了


times = 3 #猜测次数

while times > 0: #猜测次数大于0时，循环 
    print( '')
    print(f"你还有{times}次机会")
    answer = int(input('请输入一个1-100之间的整数:')) #输入一个1-100之间的整数
    if answer > target: #如果输入的数大于随机数，则提示猜大了   
        print('猜大了')
        times = times - 1
        continue
    elif answer < target:
        print('猜小了')
        times = times - 1
        continue
    else:
        print('猜对了')
        break
if times == 0:
    print('游戏结束，你输了！')
    print('正确的答案是：', target)
else:
    print('恭喜你，你赢了，猜对了！')
    print('你猜了', 3 - times, '次')