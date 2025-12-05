#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
天平称重问题解决方案
有n个球，其中有一个球较轻（次品），求至少需要称重多少次才能找到这个次品
"""

import math
import sys

def min_weighings(n):
    """
    计算找到较轻球所需的最少称重次数
    
    参数:
        n (int): 球的总数
        
    返回:
        int: 最少需要的称重次数
        
    数学原理:
        每次天平称重有3种可能结果：左边重、右边重、平衡
        k次称重最多可以区分3^k种情况
        需要找到最小的k使得3^k >= n
        即 k = ceil(log₃(n))
    """
    if n <= 1:
        return 0
    if n <= 3:
        return 1
    
    # 使用换底公式计算log₃(n) = log(n) / log(3)
    log3_n = math.log(n) / math.log(3)
    return math.ceil(log3_n)

def find_light_ball_strategy(n):
    """
    描述找到较轻球的具体策略
    
    参数:
        n (int): 球的总数
        
    返回:
        str: 策略描述
    """
    if n <= 1:
        return "不需要称重，只有一个球"
    
    weighings = min_weighings(n)
    strategy = f"对于{n}个球，最少需要{weighings}次称重。\n\n策略说明：\n"
    
    if n <= 3:
        strategy += "第1次：将球分成三组（可能有一组为空），比较其中两组。\n"
        strategy += "- 如果平衡，次品在未称重的组中\n"
        strategy += "- 如果不平衡，较轻的一组包含次品"
    else:
        strategy += f"每次称重都将球分成尽可能相等的三组。\n"
        strategy += f"第1次：将{n}个球分成三组，比较其中两组。\n"
        strategy += "- 根据结果确定次品在哪一组中\n"
        strategy += "- 对包含次品的组重复此过程\n"
        strategy += f"由于3^{weighings} = {3**weighings} >= {n}，{weighings}次称重足够找到次品"
    
    return strategy

def test_cases():
    """测试用例"""
    test_values = [1, 2, 3, 4, 8, 9, 10, 27, 28, 80, 81, 82]
    
    print("天平称重问题测试用例：")
    print("=" * 50)
    print(f"{'球数':<6} {'最少称重次数':<12} {'验证(3^k)':<10}")
    print("-" * 50)
    
    for n in test_values:
        k = min_weighings(n)
        power_3k = 3 ** k
        print(f"{n:<6} {k:<12} {power_3k:<10}")

def interactive_mode():
    """交互模式"""
    print("天平称重问题求解器")
    print("=" * 30)
    
    while True:
        try:
            n = input("请输入球的数量（输入q退出）: ").strip()
            if n.lower() == 'q':
                break
            
            n = int(n)
            if n <= 0:
                print("球的数量必须大于0！")
                continue
            
            weighings = min_weighings(n)
            strategy = find_light_ball_strategy(n)
            
            print(f"\n结果：")
            print(f"球的数量：{n}")
            print(f"最少称重次数：{weighings}")
            print(f"验证：3^{weighings} = {3**weighings} >= {n}")
            print("\n" + strategy)
            print("=" * 50)
            
        except ValueError:
            print("请输入有效的数字！")
        except KeyboardInterrupt:
            print("\n程序退出")
            break

def main():
    """主函数"""
    if len(sys.argv) > 1:
        try:
            n = int(sys.argv[1])
            if n <= 0:
                print("球的数量必须大于0！")
                return
            
            weighings = min_weighings(n)
            strategy = find_light_ball_strategy(n)
            
            print(f"球的数量：{n}")
            print(f"最少称重次数：{weighings}")
            print(f"验证：3^{weighings} = {3**weighings} >= {n}")
            print("\n" + strategy)
            
        except ValueError:
            print("请输入有效的数字！")
    else:
        # 显示测试用例
        test_cases()
        print("\n")
        # 进入交互模式
        interactive_mode()

if __name__ == "__main__":
    main()
