# 就一行核心代码 其他都是废话

def reverse_string(s):
    return s[::-1]

def main():
    print("=== 文字反转器 ===")
    print("输入什么我就反着输出什么")
    
    while True:
        user_input = input("\n输入文字 (q退出): ")
        
        if user_input.lower() == 'q':
            print("再见")
            break
        
        if len(user_input) == 0:
            print("输入点东西吧")
            continue
        
        reversed_text = reverse_string(user_input)
        print(f"原版: {user_input}")
        print(f"反转: {reversed_text}")

if __name__ == "__main__":
    main()
